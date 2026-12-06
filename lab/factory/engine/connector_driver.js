/* Trusted functions.exec driver for connector_host.py. No Node dependency.
 * Load this file only after verifying its blob at the selected trusted main.
 * All payloads remain inside tool orchestration; return only sanitized status.
 */
'use strict';

const CONNECTOR_REPOSITORY = 'bombadil-labs/research-lab';
const CONNECTOR_RPC_MAX = 32000000;
const CONNECTOR_CHUNK_BYTES = 6000; // at most 8,000 base64 characters
const CONNECTOR_TOOL_PREFIX = 'mcp__codex_apps__github_';
const CONNECTOR_TOOLS = new Set(['get_profile', 'fetch', 'fetch_file', 'create_tree',
  'create_commit', 'update_ref', 'create_file', 'update_file'].map(x => CONNECTOR_TOOL_PREFIX + x));
const CONNECTOR_WRITE_BRANCHES = new Set(['research/project-coordination',
  'research/factory-work', 'research/new-project-review']);

class ConnectorDriverError extends Error {}
function connectorAssert(condition, reason) {
  if (!condition) throw new ConnectorDriverError(reason);
}
function connectorQuote(value) {
  return "'" + String(value).replace(/'/g, "'\"'\"'") + "'";
}
function connectorAbsolute(value) {
  connectorAssert(typeof value === 'string' && value.startsWith('/') &&
    value.replace(/\/+$/, '').length>0 &&
    !/[\0\r\n\\]/.test(value) && !value.split('/').some(x=>x==='..'||x==='.'), 'Invalid local runtime path');
  return value.replace(/\/+$/, '');
}

function connectorSafeAPIPath(value, queryAllowed) {
  connectorAssert(typeof value==='string' && value.length>0 &&
    !/[\0\r\n\\#]/.test(value) && (queryAllowed || !value.includes('?')), 'Unsafe repository path');
  let decoded;
  try { decoded=decodeURIComponent(value.split('?',1)[0]); }
  catch (_) { throw new ConnectorDriverError('Invalid repository path encoding'); }
  connectorAssert(!/[\0\r\n\\#]/.test(decoded) &&
    !decoded.split('/').some(part=>part===''||part==='.'||part==='..'), 'Unsafe repository path');
}
function connectorUTF8(text) {
  const bytes = [];
  for (const character of text) {
    const c = character.codePointAt(0);
    if (c < 0x80) bytes.push(c);
    else if (c < 0x800) bytes.push(0xc0 | c >>> 6, 0x80 | c & 63);
    else if (c < 0x10000) bytes.push(0xe0 | c >>> 12, 0x80 | c >>> 6 & 63, 0x80 | c & 63);
    else bytes.push(0xf0 | c >>> 18, 0x80 | c >>> 12 & 63, 0x80 | c >>> 6 & 63, 0x80 | c & 63);
  }
  return Uint8Array.from(bytes);
}
function connectorText(bytes) {
  const characters = [];
  for (let i = 0; i < bytes.length;) {
    const first = bytes[i++];
    if (first < 0x80) { characters.push(String.fromCharCode(first)); continue; }
    let count, value, minimum;
    if (first >= 0xc2 && first <= 0xdf) { count = 1; value = first & 31; minimum = 0x80; }
    else if (first >= 0xe0 && first <= 0xef) { count = 2; value = first & 15; minimum = 0x800; }
    else if (first >= 0xf0 && first <= 0xf4) { count = 3; value = first & 7; minimum = 0x10000; }
    else throw new ConnectorDriverError('Invalid UTF-8 request bytes');
    connectorAssert(i + count <= bytes.length, 'Truncated UTF-8 request bytes');
    for (let j = 0; j < count; j++) {
      const next = bytes[i++];
      connectorAssert((next & 0xc0) === 0x80, 'Invalid UTF-8 continuation');
      value = value << 6 | next & 63;
    }
    connectorAssert(value >= minimum && value <= 0x10ffff &&
      !(value >= 0xd800 && value <= 0xdfff), 'Noncanonical UTF-8 request');
    characters.push(String.fromCodePoint(value));
  }
  return characters.join('');
}
function connectorBase64(bytes) {
  const alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
  const output = [];
  for (let i = 0; i < bytes.length; i += 3) {
    const n = bytes[i] << 16 | (bytes[i + 1] || 0) << 8 | (bytes[i + 2] || 0);
    output.push(alphabet[n >>> 18], alphabet[n >>> 12 & 63],
      i + 1 < bytes.length ? alphabet[n >>> 6 & 63] : '=',
      i + 2 < bytes.length ? alphabet[n & 63] : '=');
  }
  return output.join('');
}
function connectorUnbase64(value) {
  connectorAssert(typeof value === 'string' && value.length % 4 === 0 &&
    /^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$/.test(value),
    'Invalid base64 transport chunk');
  const alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
  const output = [];
  for (let i = 0; i < value.length; i += 4) {
    const n = alphabet.indexOf(value[i]) << 18 | alphabet.indexOf(value[i + 1]) << 12 |
      (value[i + 2] === '=' ? 0 : alphabet.indexOf(value[i + 2])) << 6 |
      (value[i + 3] === '=' ? 0 : alphabet.indexOf(value[i + 3]));
    output.push(n >>> 16 & 255);
    if (value[i + 2] !== '=') output.push(n >>> 8 & 255);
    if (value[i + 3] !== '=') output.push(n & 255);
  }
  return Uint8Array.from(output);
}
function connectorSHA256(bytes) {
  const k = [0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
    0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
    0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
    0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
    0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
    0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
    0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
    0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
  const h = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
  const length = Math.ceil((bytes.length + 9) / 64) * 64;
  const data = new Uint8Array(length); data.set(bytes); data[bytes.length] = 128;
  const bitsLow = bytes.length * 8 >>> 0, bitsHigh = Math.floor(bytes.length / 0x20000000);
  for (let i = 0; i < 4; i++) {
    data[length - 1 - i] = bitsLow >>> (i * 8) & 255;
    data[length - 5 - i] = bitsHigh >>> (i * 8) & 255;
  }
  const r = (x,n) => x >>> n | x << (32 - n), w = new Int32Array(64);
  for (let offset = 0; offset < length; offset += 64) {
    for (let i = 0; i < 16; i++) {
      const p = offset + 4*i; w[i] = data[p]<<24 | data[p+1]<<16 | data[p+2]<<8 | data[p+3];
    }
    for (let i = 16; i < 64; i++) {
      const a = w[i-15], b = w[i-2];
      w[i] = ((r(a,7)^r(a,18)^a>>>3) + w[i-16] + (r(b,17)^r(b,19)^b>>>10) + w[i-7])|0;
    }
    let [a,b,c,d,e,f,g,z] = h;
    for (let i = 0; i < 64; i++) {
      const one = (z + (r(e,6)^r(e,11)^r(e,25)) + ((e&f)^(~e&g)) + k[i] + w[i])|0;
      const two = ((r(a,2)^r(a,13)^r(a,22)) + ((a&b)^(a&c)^(b&c)))|0;
      z=g;g=f;f=e;e=(d+one)|0;d=c;c=b;b=a;a=(one+two)|0;
    }
    [a,b,c,d,e,f,g,z].forEach((value,i) => { h[i] = (h[i] + value)|0; });
  }
  return h.map(x => (x>>>0).toString(16).padStart(8,'0')).join('');
}

function validateConnectorTool(request) {
  connectorAssert(request && request.schema === 'lab-connector-rpc-v1' &&
    Number.isInteger(request.id) && request.id > 0 && CONNECTOR_TOOLS.has(request.tool) &&
    request.arguments && typeof request.arguments === 'object' && !Array.isArray(request.arguments),
    'Invalid or unsupported connector request');
  const args = request.arguments, operation = request.tool.slice(CONNECTOR_TOOL_PREFIX.length);
  const sha = value => typeof value === 'string' && /^[0-9a-f]{40}$/.test(value);
  if (operation === 'get_profile') {
    connectorAssert(Object.keys(args).length === 0, 'Unexpected profile arguments');
  } else if (operation === 'fetch') {
    const base = 'https://api.github.com/repos/' + CONNECTOR_REPOSITORY;
    connectorAssert(typeof args.url === 'string' && Object.keys(args).length === 1 &&
      (args.url === base || args.url.startsWith(base + '/')) && !/[\r\n\0]/.test(args.url),
      'Read outside the authorized repository');
    const tail = args.url.slice(base.length + 1);
    if (args.url!==base) connectorSafeAPIPath(tail,true);
    connectorAssert(args.url === base || /^(contents\/|git\/(ref\/heads\/|trees\/|commits\/|blobs\/)|compare\/)/.test(tail),
      'Unsupported repository read');
  } else if (operation === 'fetch_file') {
    connectorAssert(args.repository_full_name===CONNECTOR_REPOSITORY &&
      typeof args.ref==='string' && args.ref.length>0 && ['utf-8','base64'].includes(args.encoding) &&
      Object.keys(args).every(key=>['repository_full_name','path','ref','encoding'].includes(key)),
      'Full exact file read is required');
    connectorSafeAPIPath(args.path,false);
  } else {
    connectorAssert(args.repository_full_name === CONNECTOR_REPOSITORY, 'Write outside the authorized repository');
    if (operation === 'create_tree') connectorAssert(sha(args.base_tree_sha) && Array.isArray(args.tree_elements), 'Invalid tree arguments');
    if (operation === 'create_commit') connectorAssert(sha(args.parent_sha) && sha(args.tree_sha) &&
      typeof args.message === 'string' && !args.additional_parent_shas, 'Invalid commit arguments');
    if (operation === 'update_ref') connectorAssert(args.branch_name === 'research/project-coordination' &&
      args.force === false && sha(args.expected_sha) && sha(args.sha), 'Ref update lacks exact nonforced CAS');
    if (operation === 'create_file' || operation === 'update_file') {
      connectorSafeAPIPath(args.path,false);
      connectorAssert(CONNECTOR_WRITE_BRANCHES.has(args.branch) && typeof args.path === 'string' &&
        /^(lab\/factory\/|lab\/projects\/|lab\/reviews\/)/.test(args.path) &&
        !args.path.split('/').includes('..') && args.path !== 'lab/factory/POOL.json' &&
        typeof args.content === 'string' && typeof args.message === 'string', 'Invalid contents write');
      connectorAssert(operation === 'create_file' ? !Object.prototype.hasOwnProperty.call(args,'sha') : sha(args.sha),
        'Contents precondition mismatch');
    }
  }
  return !['get_profile','fetch','fetch_file'].includes(operation);
}

const CONNECTOR_READ_CHUNK = `import base64,json,os,stat,sys
from pathlib import Path
p=Path(sys.argv[1]); offset=int(sys.argv[2]); size=int(sys.argv[3]); expected=int(sys.argv[4])
m=p.lstat()
assert stat.S_ISREG(m.st_mode) and m.st_uid==os.getuid() and stat.S_IMODE(m.st_mode)&0o077==0
assert m.st_size==expected and 0<=offset<=expected and 0<size<=6000
with p.open('rb') as f:
 f.seek(offset); raw=f.read(size)
print(json.dumps({'offset':offset,'data':base64.b64encode(raw).decode(),'bytes':len(raw)}))`;
const CONNECTOR_WRITE_CHUNK = `import base64,json,os,stat,sys
from pathlib import Path
p=Path(sys.argv[1]); offset=int(sys.argv[2]); raw=base64.b64decode(sys.argv[3],validate=True)
assert 0<=offset<32000000 and 0<len(raw)<=6000
if not p.exists():
 assert offset==0
 fd=os.open(p,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600); os.close(fd)
m=p.lstat()
assert stat.S_ISREG(m.st_mode) and m.st_uid==os.getuid() and stat.S_IMODE(m.st_mode)&0o077==0
with p.open('r+b') as f:
 f.seek(0,2); length=f.tell()
 if length==offset:
  f.write(raw); f.flush(); os.fsync(f.fileno())
 else:
  assert length>=offset+len(raw)
  f.seek(offset); assert f.read(len(raw))==raw
print(json.dumps({'next_offset':offset+len(raw)}))`;
const CONNECTOR_PUBLISH_RESPONSE = `import hashlib,json,os,stat,sys
from pathlib import Path
tmp=Path(sys.argv[1]); target=Path(sys.argv[2]); size=int(sys.argv[3]); digest=sys.argv[4]; rid=int(sys.argv[5])
p=target if os.path.lexists(target) else tmp
m=p.lstat()
assert stat.S_ISREG(m.st_mode) and m.st_uid==os.getuid() and stat.S_IMODE(m.st_mode)&0o077==0 and m.st_size==size
raw=p.read_bytes(); assert hashlib.sha256(raw).hexdigest()==digest
assert json.loads(raw)['id']==rid
if p==tmp: os.replace(tmp,target)
print(json.dumps({'published':True,'id':rid,'bytes':size,'sha256':digest}))`;
const CONNECTOR_PREPARE_LARGE_RESPONSE = `import hashlib,json,os,stat,sys
from pathlib import Path
tmp=Path(sys.argv[1]); target=Path(sys.argv[2]); size=int(sys.argv[3]); digest=sys.argv[4]
d=tmp.parent.lstat(); assert stat.S_ISDIR(d.st_mode) and d.st_uid==os.getuid() and stat.S_IMODE(d.st_mode)==0o700
p=target if os.path.lexists(target) else tmp
if os.path.lexists(p):
 m=p.lstat(); assert stat.S_ISREG(m.st_mode) and m.st_uid==os.getuid()
 same=m.st_size==size and hashlib.sha256(p.read_bytes()).hexdigest()==digest
 if same:
  os.chmod(p,0o600); print(json.dumps({'reuse':True,'published':p==target}))
 else:
  assert p==tmp,'Published response differs from saved actual result'
  p.unlink(); print(json.dumps({'reuse':False,'published':False}))
else: print(json.dumps({'reuse':False,'published':False}))`;
const CONNECTOR_CREATE_NOTICE_SPOOL = `import json,os,stat,sys
from pathlib import Path
p=Path(sys.argv[1]); parent=p.parent.lstat()
assert stat.S_ISDIR(parent.st_mode) and parent.st_uid==os.getuid() and stat.S_IMODE(parent.st_mode)&0o077==0
fd=os.open(p,os.O_CREAT|os.O_EXCL|os.O_WRONLY|getattr(os,'O_NOFOLLOW',0),0o600)
m=os.fstat(fd); os.close(fd)
print(json.dumps({'device':m.st_dev,'inode':m.st_ino,'bytes':m.st_size}))`;
const CONNECTOR_CHECK_ARCHIVE_CACHE = `import json,os,stat,sys
from pathlib import Path
p=Path(sys.argv[1]); m=p.lstat()
assert p.is_absolute() and p.resolve()==p and stat.S_ISDIR(m.st_mode)
assert m.st_uid==os.getuid() and stat.S_IMODE(m.st_mode)==0o700
print(json.dumps({'device':m.st_dev,'inode':m.st_ino}))`;
const CONNECTOR_START_WITH_SPOOL = `import os,stat,sys
from pathlib import Path
p=sys.argv[1]; device=int(sys.argv[2]); inode=int(sys.argv[3]); cache=sys.argv[4]; args=sys.argv[7:]
if cache:
 c=Path(cache); m=c.lstat()
 assert c.is_absolute() and c.resolve()==c and stat.S_ISDIR(m.st_mode)
 assert m.st_uid==os.getuid() and stat.S_IMODE(m.st_mode)==0o700
 assert m.st_dev==int(sys.argv[5]) and m.st_ino==int(sys.argv[6])
 os.environ['LAB_ARCHIVE_CACHE_DIR']=cache
else: os.environ.pop('LAB_ARCHIVE_CACHE_DIR',None)
fd=os.open(p,os.O_WRONLY|getattr(os,'O_NOFOLLOW',0)); m=os.fstat(fd)
assert stat.S_ISREG(m.st_mode) and m.st_uid==os.getuid() and stat.S_IMODE(m.st_mode)==0o600
assert m.st_dev==device and m.st_ino==inode and m.st_size==0
os.dup2(fd,1); os.close(fd)
os.execv(sys.executable,[sys.executable,'-I','-B',*args])`;
const CONNECTOR_READ_NOTICES = `# connector_read_notices_v1
import base64,json,os,stat,sys
p=sys.argv[1]; device=int(sys.argv[2]); inode=int(sys.argv[3]); offset=int(sys.argv[4])
fd=os.open(p,os.O_RDONLY|getattr(os,'O_NOFOLLOW',0)); m=os.fstat(fd)
assert stat.S_ISREG(m.st_mode) and m.st_uid==os.getuid() and stat.S_IMODE(m.st_mode)==0o600
assert m.st_dev==device and m.st_ino==inode and offset<=m.st_size<8000000
with os.fdopen(fd,'rb') as f:
 f.seek(offset); raw=f.read(6000)
print(json.dumps({'offset':offset,'bytes':len(raw),'data':base64.b64encode(raw).decode()}))`;

async function connectorPython(ctx, state, script, args, maxTokens=10000) {
  const cmd = [state.python, '-I', '-B', '-c', script, ...args].map(connectorQuote).join(' ');
  const result = await ctx.tools.exec_command({cmd, yield_time_ms:1000, max_output_tokens:maxTokens});
  connectorAssert(result.exit_code === 0 && !result.session_id, 'Local RPC transfer did not complete');
  try { return JSON.parse(result.output); } catch (_) { throw new ConnectorDriverError('Invalid local RPC transfer result'); }
}
function connectorPersist(ctx, state) { ctx.store(state.key, state); }
function connectorStatus(state) {
  return {status:state.phase === 'complete' ? state.completion.status :
    state.phase === 'unknown' ? 'unknown' : state.phase === 'blocked' ? 'blocked' : 'running',
    phase:state.phase, requests_completed:state.completed,
    current_request_id:state.pending ? state.pending.id : null,
    invocation_id:state.completion ? state.completion.invocation_id : null,
    reason:state.reason || null};
}
function connectorAcceptOutput(state, result) {
  state.output += result.output || '';
  connectorAssert(state.output.length < 20000, 'Unexpected oversized gateway notice output');
  let split;
  while ((split=state.output.indexOf('\n')) >= 0) {
    const line=state.output.slice(0,split).trim(); state.output=state.output.slice(split+1);
    if (!line) continue;
    let message; try { message=JSON.parse(line); } catch (_) { throw new ConnectorDriverError('Unexpected gateway output'); }
    if (message.schema === 'lab-connector-completion-v1') {
      connectorAssert(['success','degraded','failed'].includes(message.status), 'Invalid completion status');
      connectorAssert(!state.pending, 'Gateway completed while a request outcome was unresolved');
      state.completion=message; state.phase='complete';
    } else {
      connectorAssert(message.schema === 'lab-connector-rpc-notice-v1' && !state.pending &&
        Number.isInteger(message.id) && message.id === state.completed+1 &&
        Number.isInteger(message.bytes) && message.bytes>0 && message.bytes<CONNECTOR_RPC_MAX &&
        /^[0-9a-f]{64}$/.test(message.sha256 || '') &&
        message.request_file === state.rpcDir+'/request-'+message.id+'.json', 'Invalid gateway request notice');
      state.pending={...message,phase:'reading',chunks:[],readOffset:0}; state.phase='running';
    }
  }
  if (result.exit_code !== undefined && state.phase !== 'complete') {
    throw new ConnectorDriverError('Gateway exited without a verified completion record');
  }
}

/**
 * ctx = {tools, load, store}; options.key identifies one process across calls.
 * Call repeatedly with the same key until complete. Each call performs at most
 * about45seconds of work; one awaited tool operation may take longer. Never
 * replay an unknown dispatched mutation. Keep calls close enough for the
 * host's300second response deadline.
 */
async function driveConnectorGateway(ctx, options) {
  connectorAssert(ctx && ctx.tools && typeof ctx.load==='function' && typeof ctx.store==='function', 'Missing driver context');
  connectorAssert(options && typeof options.key==='string' && options.key.length>0, 'Driver key required');
  const duration=Math.min(45000,Math.max(1000,options.maxMilliseconds || 45000));
  const deadline=Date.now()+duration;
  let state=ctx.load(options.key);
  if (!state) {
    connectorAssert(/^[0-9a-f]{40}$/.test(options.mainCommit || ''), 'Exact trusted main commit required');
    state={schema:'lab-connector-driver-v2',key:options.key,phase:'starting',
      checkout:connectorAbsolute(options.checkout),rpcDir:connectorAbsolute(options.rpcDir),
      diagnostics:connectorAbsolute(options.diagnostics),mainCommit:options.mainCommit,
      archiveCacheDir:options.archiveCacheDir == null ? null : connectorAbsolute(options.archiveCacheDir),
      python:options.python || 'python3',sessionId:null,output:'',pending:null,completed:0};
    state.noticeFile=state.diagnostics+'.notices.jsonl'; state.noticeOffset=0;
    connectorPersist(ctx,state);
    if (state.archiveCacheDir) {
      const identity=await connectorPython(ctx,state,CONNECTOR_CHECK_ARCHIVE_CACHE,[state.archiveCacheDir]);
      connectorAssert(Number.isInteger(identity.device) && Number.isInteger(identity.inode), 'Private archive cache identity unavailable');
      state.archiveCacheDevice=identity.device;state.archiveCacheInode=identity.inode;
      connectorPersist(ctx,state);
    }
    const spool=await connectorPython(ctx,state,CONNECTOR_CREATE_NOTICE_SPOOL,[state.noticeFile]);
    connectorAssert(Number.isInteger(spool.device) && Number.isInteger(spool.inode) && spool.bytes===0,
      'Private notice spool was not established');
    state.noticeDevice=spool.device;state.noticeInode=spool.inode;state.lastNoticeAt=Date.now();
    connectorPersist(ctx,state);
    const cmd=[state.python,'-I','-B','-c',CONNECTOR_START_WITH_SPOOL,state.noticeFile,
      String(state.noticeDevice),String(state.noticeInode),state.archiveCacheDir || '',
      String(state.archiveCacheDevice || 0),String(state.archiveCacheInode || 0),
      state.checkout+'/lab/factory/engine/connector_host.py',
      '--checkout',state.checkout,'--main-commit',state.mainCommit,
      '--diagnostics',state.diagnostics,'--rpc-dir',state.rpcDir].map(connectorQuote).join(' ');
    const result=await ctx.tools.exec_command({cmd,yield_time_ms:1000,max_output_tokens:1000});
    state.sessionId=result.session_id || null; state.phase='running';
    connectorAssert(!(result.output||'').trim(), 'Gateway emitted unexpected process output');
    if (result.exit_code!==undefined) state.processExitCode=result.exit_code;
    connectorPersist(ctx,state);
  } else {
    connectorAssert(state.schema==='lab-connector-driver-v2' && state.key===options.key, 'Driver state mismatch');
    connectorAssert(state.mainCommit===options.mainCommit && state.checkout===connectorAbsolute(options.checkout) &&
      state.rpcDir===connectorAbsolute(options.rpcDir) && state.diagnostics===connectorAbsolute(options.diagnostics) &&
      (state.archiveCacheDir || null)===(options.archiveCacheDir == null ? null : connectorAbsolute(options.archiveCacheDir)) &&
      state.python===(options.python||'python3'), 'Prepared options differ from the saved invocation');
    if (state.phase==='starting') {
      state.phase='unknown'; state.reason='Gateway startup was interrupted; do not launch a duplicate process';
    }
    if (state.pending && state.pending.phase==='dispatching' && !state.pending.response) {
      if (state.pending.mutation) {
        state.phase='unknown'; state.reason='A dispatched write has no saved result; resolve its canonical receipt before a fresh invocation';
      } else state.pending.phase='ready'; // an interrupted GET can be repeated safely
    }
    connectorPersist(ctx,state);
  }
  if (['complete','unknown'].includes(state.phase)) return connectorStatus(state);
  if (state.phase==='blocked') { state.phase='running'; delete state.reason; }
  let responseCache=null;
  let watchedProcess=false;
  try {
    while (Date.now()<deadline && state.phase!=='complete') {
      const pending=state.pending;
      if (!pending) {
        const result=await connectorPython(ctx,state,CONNECTOR_READ_NOTICES,
          [state.noticeFile,String(state.noticeDevice),String(state.noticeInode),String(state.noticeOffset)]);
        const bytes=connectorUnbase64(result.data);
        connectorAssert(result.offset===state.noticeOffset && result.bytes===bytes.length && bytes.length<=6000,
          'Private notice stream was truncated or changed');
        state.noticeOffset+=bytes.length;
        if (bytes.length) {
          state.lastNoticeAt=Date.now(); connectorAcceptOutput(state,{output:connectorText(bytes)});
        } else {
          connectorAssert(state.processExitCode===undefined, 'Gateway exited without a verified completion record');
          if (!watchedProcess && Date.now()-state.lastNoticeAt>=10000) {
            connectorAssert(Number.isInteger(state.sessionId), 'Gateway process session missing');
            const process=await ctx.tools.write_stdin({session_id:state.sessionId,chars:'',yield_time_ms:1000,max_output_tokens:1000});
            watchedProcess=true;
            connectorAssert(!(process.output||'').trim(), 'Gateway emitted unexpected process output');
            if (process.exit_code!==undefined) state.processExitCode=process.exit_code;
          }
        }
        connectorPersist(ctx,state); continue;
      }
      if (pending.phase==='reading') {
        const reads=[];
        for (let offset=pending.readOffset;offset<pending.bytes && reads.length<8;offset+=CONNECTOR_CHUNK_BYTES) {
          reads.push({offset,promise:connectorPython(ctx,state,CONNECTOR_READ_CHUNK,
            [pending.request_file,String(offset),String(CONNECTOR_CHUNK_BYTES),String(pending.bytes)])});
        }
        const results=await Promise.allSettled(reads.map(x=>x.promise));
        for (let i=0;i<results.length;i++) {
          connectorAssert(results[i].status==='fulfilled', 'Private request chunk read failed');
          const value=results[i].value,bytes=connectorUnbase64(value.data);
          connectorAssert(value.offset===reads[i].offset && value.bytes===bytes.length &&
            bytes.length===Math.min(CONNECTOR_CHUNK_BYTES,pending.bytes-reads[i].offset), 'Incomplete private request chunk');
          pending.chunks.push(value.data); pending.readOffset+=bytes.length;
        }
        if (pending.readOffset===pending.bytes) {
          const bytes=new Uint8Array(pending.bytes); let offset=0;
          for (const chunk of pending.chunks) { const part=connectorUnbase64(chunk);bytes.set(part,offset);offset+=part.length; }
          connectorAssert(offset===pending.bytes && connectorSHA256(bytes)===pending.sha256, 'Private request hash mismatch');
          let request;
          try { request=JSON.parse(connectorText(bytes)); } catch (_) { throw new ConnectorDriverError('Malformed private request JSON'); }
          connectorAssert(request.id===pending.id, 'Private request ID mismatch');
          pending.mutation=validateConnectorTool(request); pending.request=request;
          delete pending.chunks; pending.phase='ready';
        }
        connectorPersist(ctx,state); continue;
      }
      if (pending.phase==='ready') {
        connectorAssert(typeof ctx.tools[pending.request.tool]==='function', 'Required connector tool is unavailable');
        pending.phase='dispatching'; connectorPersist(ctx,state);
        let response;
        try {
          const result=await ctx.tools[pending.request.tool](pending.request.arguments);
          // Preserve the actual wrapper. Python derives HTTP status only from
          // actual structured GitHub errors, never guessed exception text.
          response={id:pending.id,ok:true,result};
        } catch (_) {
          response={id:pending.id,ok:false,error:{}};
        }
        pending.response=response; pending.writeOffset=0; pending.phase='responding';
        connectorPersist(ctx,state); // saved before any response-file operation
        continue;
      }
      if (pending.phase==='responding') {
        if (!responseCache || responseCache.id!==pending.id) {
          const json=JSON.stringify(pending.response);
          const bytes=connectorUTF8(json+'\n');
          responseCache={id:pending.id,json,bytes,digest:connectorSHA256(bytes)};
        }
        const {bytes,digest,json}=responseCache;
        connectorAssert(bytes.length<CONNECTOR_RPC_MAX, 'Actual connector result exceeds the transport bound');
        const temporary=state.rpcDir+'/response-'+pending.id+'.json.tmp';
        const target=state.rpcDir+'/response-'+pending.id+'.json';
        if (bytes.length>48000 && typeof ctx.tools.apply_patch==='function' && pending.writeOffset<bytes.length) {
          let ready=await connectorPython(ctx,state,CONNECTOR_PREPARE_LARGE_RESPONSE,
            [temporary,target,String(bytes.length),digest]);
          if (!ready.reuse) {
            await ctx.tools.apply_patch('*** Begin Patch\n*** Add File: '+temporary+'\n+'+json+'\n*** End Patch');
            ready=await connectorPython(ctx,state,CONNECTOR_PREPARE_LARGE_RESPONSE,
              [temporary,target,String(bytes.length),digest]);
          }
          connectorAssert(ready.reuse===true, 'Large local response patch was not verified');
          pending.writeOffset=bytes.length; connectorPersist(ctx,state);
          continue;
        }
        if (pending.writeOffset<bytes.length) {
          const chunk=bytes.subarray(pending.writeOffset,Math.min(bytes.length,pending.writeOffset+CONNECTOR_CHUNK_BYTES));
          const result=await connectorPython(ctx,state,CONNECTOR_WRITE_CHUNK,
            [temporary,String(pending.writeOffset),connectorBase64(chunk)]);
          connectorAssert(result.next_offset===pending.writeOffset+chunk.length, 'Response chunk was not confirmed');
          pending.writeOffset=result.next_offset; connectorPersist(ctx,state); continue;
        }
        const result=await connectorPython(ctx,state,CONNECTOR_PUBLISH_RESPONSE,
          [temporary,target,String(bytes.length),digest,String(pending.id)]);
        connectorAssert(result.published===true && result.id===pending.id, 'Response publication was not confirmed');
        state.completed=pending.id; state.pending=null; connectorPersist(ctx,state); continue;
      }
      throw new ConnectorDriverError('Unrecognized driver phase');
    }
  } catch (error) {
    // Local transfer failures with a saved actual result are resumable; remote
    // dispatch is never repeated. The fixed messages contain no request data.
    state.phase='blocked'; state.reason=error instanceof ConnectorDriverError ? error.message : 'Local driver operation failed; saved phase retained';
    connectorPersist(ctx,state);
  }
  if (state.phase==='complete' && !state.processCollected && Number.isInteger(state.sessionId)) {
    // One final session collection, never a five-second empty-stdin poll for
    // every RPC. The actual completion frame has already been verified.
    try {
      const ended=await ctx.tools.write_stdin({session_id:state.sessionId,chars:'',yield_time_ms:1000,max_output_tokens:300});
      state.processCollected=ended.exit_code!==undefined;
      if (ended.exit_code!==undefined) state.processExitCode=ended.exit_code;
    } catch (_) { state.processCollectionUnavailable=true; }
    connectorPersist(ctx,state);
  }
  return connectorStatus(state);
}

if (typeof module!=='undefined' && module.exports) module.exports={driveConnectorGateway,
  validateConnectorTool,connectorSHA256,connectorUTF8,connectorText,connectorBase64,connectorUnbase64};
