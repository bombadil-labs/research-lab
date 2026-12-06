/* Manual functions.exec adapter for the existing offline Observatory projector.
 * Load only a blob verified against trusted main. ctx = {tools, load, store}.
 * Raw source inputs never leave private scratch files or the orchestration state.
 * A separate publish call is required after the prepared artifact is reviewed.
 */
'use strict';
const DASH_REPO = 'bombadil-labs/research-lab';
const DASH_API = 'https://api.github.com/repos/' + DASH_REPO;
const DASH_MAIN_FILES = [
  'dashboard/build-data.mjs', 'dashboard/observatory-data.mjs', 'dashboard/build-site.mjs',
  'dashboard/index.html', 'dashboard/mark.svg', 'dashboard/observatory.css',
  'dashboard/atlas.css', 'dashboard/app.mjs', 'dashboard/atlas.mjs', 'dashboard/view-model.mjs',
  'lab/factory/CONTROL.json', 'lab/factory/ADMISSION.json', 'lab/factory/STANDING_QUESTIONS.json',
];
const DASH_COORD_FILES = ['lab/factory/POOL.json', 'lab/factory/knowledge/METHODS.json',
  'lab/factory/knowledge/GRAPH.json', 'lab/factory/discovery/BACKLOG.json'];
const DASH_DATA = 'dashboard/data.json';
const DASH_MAX_BYTES = 24000000;
class DashboardRefreshValidationError extends Error {}
function dashCheck(ok, message) { if (!ok) throw new DashboardRefreshValidationError(message); }
function dashSafeReason(error, fallback) {
  return error instanceof DashboardRefreshValidationError ? error.message : fallback;
}
function dashQuote(value) { return "'" + String(value).replace(/'/g, "'\"'\"'") + "'"; }
function dashSHA(value) { return typeof value === 'string' && /^[0-9a-f]{40}$/.test(value); }
function dashSHA1Bytes(bytes) {
  const length = Math.ceil((bytes.length + 9) / 64) * 64;
  const data = new Uint8Array(length); data.set(bytes); data[bytes.length] = 128;
  const low = bytes.length * 8 >>> 0, high = Math.floor(bytes.length / 0x20000000);
  for (let i = 0; i < 4; i++) { data[length-1-i] = low >>> (8*i) & 255; data[length-5-i] = high >>> (8*i) & 255; }
  const h = [0x67452301,0xefcdab89,0x98badcfe,0x10325476,0xc3d2e1f0], w = new Int32Array(80);
  const rotate = (x,n) => x << n | x >>> (32-n);
  for (let offset = 0; offset < length; offset += 64) {
    for (let i = 0; i < 16; i++) { const p=offset+4*i; w[i]=data[p]<<24|data[p+1]<<16|data[p+2]<<8|data[p+3]; }
    for (let i = 16; i < 80; i++) w[i]=rotate(w[i-3]^w[i-8]^w[i-14]^w[i-16],1);
    let [a,b,c,d,e]=h;
    for (let i = 0; i < 80; i++) {
      const f=i<20?(b&c)|(~b&d):i<40?b^c^d:i<60?(b&c)|(b&d)|(c&d):b^c^d;
      const k=i<20?0x5a827999:i<40?0x6ed9eba1:i<60?0x8f1bbcdc:0xca62c1d6;
      const next=(rotate(a,5)+f+e+k+w[i])|0;e=d;d=c;c=rotate(b,30);b=a;a=next;
    }
    [a,b,c,d,e].forEach((v,i)=>{h[i]=(h[i]+v)|0;});
  }
  return h.map(v=>(v>>>0).toString(16).padStart(8,'0')).join('');
}
function dashSHA256Bytes(bytes) {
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
// Verify the exact immutable string that will be sent to create_blob, not a
// second read of the mutable local file or merely a post-upload response hash.
function dashPayloadDigest(content) {
  dashCheck(typeof content==='string' && content.length>0 && content.length%4===0 &&
    /^[A-Za-z0-9+/]*={0,2}$/.test(content), 'Invalid collected output encoding');
  const padding=content.endsWith('==')?2:content.endsWith('=')?1:0;
  const size=content.length/4*3-padding;
  dashCheck(size>0 && size<=DASH_MAX_BYTES, 'Collected output exceeds its size bound');
  const alphabet='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/', bytes=new Uint8Array(size);
  let offset=0;
  for(let i=0;i<content.length;i+=4) {
    const value=alphabet.indexOf(content[i])<<18|alphabet.indexOf(content[i+1])<<12|
      (content[i+2]==='='?0:alphabet.indexOf(content[i+2]))<<6|
      (content[i+3]==='='?0:alphabet.indexOf(content[i+3]));
    if(offset<size)bytes[offset++]=value>>>16&255;
    if(offset<size)bytes[offset++]=value>>>8&255;
    if(offset<size)bytes[offset++]=value&255;
  }
  const header='blob '+size+'\0', gitBytes=new Uint8Array(header.length+size);
  for(let i=0;i<header.length;i++)gitBytes[i]=header.charCodeAt(i);
  gitBytes.set(bytes,header.length);
  return {size,sha256:dashSHA256Bytes(bytes),sha:dashSHA1Bytes(gitBytes)};
}
function dashResult(result) {
  let data = result;
  for (let i = 0; i < 8 && data?.structuredContent; i++) data = data.structuredContent;
  if (typeof data?.content === 'string') { try { data = JSON.parse(data.content); } catch (_) {} }
  dashCheck(data && !data.error && !data.isError, 'Connector request failed; no absence inferred');
  return data;
}
async function dashGet(ctx, suffix) {
  return dashResult(await ctx.tools.mcp__codex_apps__github_fetch({url: DASH_API + suffix}));
}
function dashTree(raw, expected) {
  dashCheck(raw?.sha === expected && raw.truncated === false && Array.isArray(raw.tree), 'Incomplete immutable Git tree');
  const map = {};
  for (const entry of raw.tree) {
    dashCheck(typeof entry.path === 'string' && !entry.path.startsWith('/') &&
      !entry.path.split('/').some(x => !x || x === '.' || x === '..') &&
      !/[\u0000-\u001f]/.test(entry.path) && !Object.hasOwn(map, entry.path) && dashSHA(entry.sha), 'Invalid Git tree entry');
    map[entry.path] = entry;
  }
  return map;
}
function dashWithoutData(tree) {
  return JSON.stringify(Object.values(tree).filter(x => x.type !== 'tree' && x.path !== DASH_DATA)
    .map(x => [x.path, x.mode, x.type, x.sha]).sort((a, b) => a[0].localeCompare(b[0])));
}
function dashEntry(tree, path, destination, optional = false) {
  const e = tree[path];
  if (!e && optional) return null;
  dashCheck(e && e.type === 'blob' && ['100644', '100755'].includes(e.mode) &&
    Number.isInteger(e.size) && e.size > 0 && e.size <= DASH_MAX_BYTES, 'Required regular source blob is unavailable');
  return {path, destination, sha: e.sha, size: e.size};
}

// This bridge has no network or credentials. All writes are inside an owner-only
// scratch directory; cache hits are rehashed before materializing source files.
const DASH_LOCAL = String.raw`import base64,hashlib,json,os,re,shutil,stat,subprocess,sys,tempfile
from pathlib import Path
p=json.loads(sys.argv[1]); op=p['op']
def need(ok):
 if not ok: raise RuntimeError('Dashboard local integrity check failed')
def private(path):
 m=path.lstat(); need(stat.S_ISREG(m.st_mode) and m.st_uid==os.getuid() and stat.S_IMODE(m.st_mode)&0o077==0)
def gitsha(raw): return hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
def atomic(path,raw):
 path.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
 fd,name=tempfile.mkstemp(prefix='.pending-',dir=path.parent)
 with os.fdopen(fd,'wb') as f: f.write(raw);f.flush();os.fsync(f.fileno())
 os.replace(name,path)
def target(work,rel):
 need(isinstance(rel,str) and not rel.startswith('/') and all(x not in ('','.','..') for x in rel.split('/')))
 out=work/rel; need(out.resolve().is_relative_to(work.resolve())); return out
if op=='init':
 root=Path(p['root']); need(root.is_absolute()); root.mkdir(parents=True,exist_ok=True,mode=0o700)
 m=root.lstat();need(stat.S_ISDIR(m.st_mode) and m.st_uid==os.getuid() and stat.S_IMODE(m.st_mode)&0o077==0)
 cache=root/'blobs';cache.mkdir(exist_ok=True,mode=0o700)
 m=cache.lstat();need(stat.S_ISDIR(m.st_mode) and m.st_uid==os.getuid() and stat.S_IMODE(m.st_mode)&0o077==0)
 work=Path(tempfile.mkdtemp(prefix='snapshot-',dir=root))
 print(json.dumps({'work':str(work),'cache':str(cache)}));sys.exit(0)
work=Path(p['work']);cache=Path(p['cache']);need(work.is_absolute() and cache.is_absolute())
if op in ('probe','write','finish'):
 e=p['entry'];need(re.fullmatch('[a-f0-9]{40}',e['sha']) and 0<e['size']<=24000000)
 cached=cache/e['sha'];part=work/('.incoming-'+e['sha']);dest=target(work,e['destination'])
 if op=='probe':
  hit=cached.exists()
  if hit:
   private(cached);raw=cached.read_bytes();need(len(raw)==e['size'] and gitsha(raw)==e['sha']);atomic(dest,raw)
  print(json.dumps({'hit':hit}));sys.exit(0)
 if op=='write':
  offset=p['offset'];raw=base64.b64decode(p['data'],validate=True)
  need(isinstance(offset,int) and 0<=offset and offset+len(raw)<=e['size'])
  if not part.exists():
   need(offset==0);fd=os.open(part,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600);os.close(fd)
  private(part)
  with part.open('r+b') as f:
   f.seek(0,2);length=f.tell()
   if length==offset:f.write(raw);f.flush();os.fsync(f.fileno())
   else:f.seek(offset);need(length>=offset+len(raw) and f.read(len(raw))==raw)
  print(json.dumps({'next_offset':offset+len(raw)}));sys.exit(0)
 private(part);raw=part.read_bytes();need(len(raw)==e['size'] and gitsha(raw)==e['sha'])
 atomic(cached,raw);atomic(dest,raw);part.unlink();print(json.dumps({'verified':True}));sys.exit(0)
if op=='archives':
 raw=target(work,'inputs/coord/lab/factory/POOL.json');private(raw);pool=json.loads(raw.read_text())
 tasks=[t for t in pool['tasks'] if t.get('_archive') and t.get('completed_at')]
 tasks.sort(key=lambda t:t['completed_at'],reverse=True);paths=[]
 for t in tasks[:24]:
  d=pool.get('_storage',{}).get('task_segments',{}).get(str(t['_archive']['bucket']))
  need(d and re.fullmatch('lab/factory/storage/task/[a-f0-9]{64}\\.json',d.get('path','')) and re.fullmatch('[a-f0-9]{64}',d.get('sha256','')))
  if d['path'] not in paths:paths.append(d['path'])
 print(json.dumps({'paths':paths,'revision':pool['revision']}));sys.exit(0)
if op=='build':
 atomic(target(work,'inputs/snapshot.json'),(json.dumps(p['snapshot'])+'\n').encode())
 for script,args in [('dashboard/build-data.mjs',['--inputs',str(work/'inputs')]),('dashboard/build-site.mjs',[])]:
  result=subprocess.run([p['node'],script,*args],cwd=work,capture_output=True,timeout=60)
  atomic(target(work,script+'.log'),result.stdout+result.stderr);need(result.returncode==0)
 output=target(work,'dashboard/data.json');os.chmod(output,0o600);private(output);raw=output.read_bytes()
 need(0<len(raw)<=24000000);data=json.loads(raw)
 need(data.get('schema')=='bombadil-observatory-v1' and data['meta']['coordination_commit']==p['snapshot']['coordinationCommit'] and data['meta']['main_commit']==p['snapshot']['mainCommit'])
 print(json.dumps({'path':str(output),'size':len(raw),'sha':gitsha(raw),'sha256':hashlib.sha256(raw).hexdigest(),'revision':data['meta']['revision'],'privacy_build_passed':True}));sys.exit(0)
if op=='read_output':
 output=target(work,'dashboard/data.json');private(output);need(output.stat().st_size==p['size'])
 with output.open('rb') as f:f.seek(p['offset']);raw=f.read(p['count'])
 print(json.dumps({'offset':p['offset'],'bytes':len(raw),'data':base64.b64encode(raw).decode()}));sys.exit(0)
raise RuntimeError('Unknown dashboard local operation')`;

async function dashLocal(ctx, state, payload, maxTokens = 1000) {
  const args = {...payload, work: state.work, cache: state.cache};
  const cmd = [state.python, '-I', '-c', DASH_LOCAL, JSON.stringify(args)].map(dashQuote).join(' ');
  const r = await ctx.tools.exec_command({cmd, yield_time_ms:1000, max_output_tokens:maxTokens});
  if (r.session_id) return {session_id:r.session_id};
  dashCheck(r.exit_code === 0, 'Local dashboard operation failed; private log retained');
  try { return JSON.parse(r.output); } catch (_) { throw new DashboardRefreshValidationError('Local transport output was incomplete'); }
}
function dashStatus(s) {
  return {status:s.phase, key:s.key, main_head:s.mainHead || null, main_input:s.mainInput || null,
    coordination_commit:s.coordHead || null, files_verified:s.index || 0, files_required:s.files?.length || 0,
    revision:s.output?.revision ?? s.revision ?? null, output:s.output || null,
    publication_commit:s.candidate || null, reason:s.reason || null};
}
async function dashPlan(ctx, s) {
  const [mh,ch] = await Promise.all([
    dashGet(ctx,'/git/ref/heads/main'), dashGet(ctx,'/git/ref/heads/research/project-coordination')]);
  dashCheck(dashSHA(mh.object?.sha) && dashSHA(ch.object?.sha), 'Invalid branch head');
  s.mainHead=mh.object.sha;s.coordHead=ch.object.sha;
  const [mc,cc] = await Promise.all([dashGet(ctx,'/git/commits/'+s.mainHead),dashGet(ctx,'/git/commits/'+s.coordHead)]);
  dashCheck(mc.sha===s.mainHead && cc.sha===s.coordHead && dashSHA(mc.tree?.sha) && dashSHA(cc.tree?.sha), 'Invalid pinned commit');
  const [mt,ct] = await Promise.all([dashGet(ctx,'/git/trees/'+mc.tree.sha+'?recursive=1'),dashGet(ctx,'/git/trees/'+cc.tree.sha+'?recursive=1')]);
  s.mainTree=dashTree(mt,mc.tree.sha);s.coordTree=dashTree(ct,cc.tree.sha);s.mainTreeSHA=mc.tree.sha;
  s.expectedBlob=dashEntry(s.mainTree,DASH_DATA,DASH_DATA).sha;
  // A data-only publication must not become a new input to its own successor.
  // This strips only proven data-only first-parent commits, not logical state.
  let pin=mc,tree=s.mainTree;
  for(let depth=0;;depth++) {
    dashCheck(depth<64, 'Data-only ancestry exceeds the bounded walk');
    if(!pin.parents?.length)break;
    const parent=await dashGet(ctx,'/git/commits/'+pin.parents[0].sha);
    dashCheck(parent.sha===pin.parents[0].sha && dashSHA(parent.tree?.sha), 'Invalid main ancestor');
    const pt=dashTree(await dashGet(ctx,'/git/trees/'+parent.tree.sha+'?recursive=1'),parent.tree.sha);
    if(dashWithoutData(tree)!==dashWithoutData(pt))break;
    pin=parent;tree=pt;
  }
  s.mainInput=pin.sha;
  dashCheck(typeof cc.committer?.date==='string' && Number.isFinite(Date.parse(cc.committer.date)), 'Canonical source timestamp unavailable');
  s.snapshot={coordinationCommit:s.coordHead,mainCommit:s.mainInput,sourceTimestamp:cc.committer.date};
  s.files=DASH_MAIN_FILES.map(path=>dashEntry(s.mainTree,path,path));
  for(const path of DASH_COORD_FILES) {
    const e=dashEntry(s.coordTree,path,'inputs/coord/'+path,path.endsWith('/BACKLOG.json'));
    if(e)s.files.push(e);
  }
  s.index=0;s.phase='sources';
}

/** Bounded read-only preparation. Reinvoke with the same key until prepared. */
async function driveDashboardRefresh(ctx, options) {
  dashCheck(ctx?.tools && ctx.load && ctx.store && typeof options?.key==='string', 'Dashboard context/key required');
  let s=ctx.load(options.key);
  if(!s) {
    dashCheck(typeof options.root==='string' && options.root.startsWith('/') && !options.root.split('/').includes('..'), 'Private absolute scratch root required');
    s={key:options.key,phase:'init',python:options.python||'python3',node:options.node||'node',root:options.root};
    ctx.store(s.key,s);
  }
  const save=()=>ctx.store(s.key,s);
  try {
    for(let step=0;step<(options.maxSteps||16);step++) {
      if(['prepared','unchanged','published','blocked','publication_unknown'].includes(s.phase))break;
      if(s.phase==='init') { Object.assign(s,await dashLocal(ctx,s,{op:'init',root:s.root}));s.phase='plan';save();continue; }
      if(s.phase==='plan') { await dashPlan(ctx,s);save();continue; }
      if(s.phase==='sources') {
        if(s.index===s.files.length) {
          if(!s.archivesPlanned) {
            const a=await dashLocal(ctx,s,{op:'archives'});s.revision=a.revision;
            for(const path of a.paths)s.files.push(dashEntry(s.coordTree,path,'inputs/coord/'+path));
            s.archivesPlanned=true;save();continue;
          }
          s.phase='build';save();continue;
        }
        const entry=s.files[s.index];
        if(!s.transfer) {
          const cached=await dashLocal(ctx,s,{op:'probe',entry});
          if(cached.hit) {s.index++;save();continue;}
          // The generic connector normalizes Git blob responses into decoded
          // text and drops their SHA. The file tool retains SHA/base64, including
          // its large-file fallback; local rehashing still verifies exact bytes.
          const blob=dashResult(await ctx.tools.mcp__codex_apps__github_fetch_file({
            repository_full_name:DASH_REPO,path:entry.path,encoding:'base64',
            ref:entry.destination.startsWith('inputs/coord/')?s.coordHead:s.mainHead}));
          dashCheck(blob.sha===entry.sha && (blob.size===undefined || blob.size===entry.size) && blob.encoding==='base64' && typeof blob.content==='string', 'Immutable blob metadata mismatch');
          const data=blob.content.replace(/\s/g,'');
          dashCheck(data.length%4===0 && /^[A-Za-z0-9+/]*={0,2}$/.test(data), 'Invalid blob transport');
          s.transfer={data,characters:0,bytes:0};save();continue;
        }
        if(s.transfer.characters<s.transfer.data.length) {
          const part=s.transfer.data.slice(s.transfer.characters,s.transfer.characters+96000);
          const r=await dashLocal(ctx,s,{op:'write',entry,offset:s.transfer.bytes,data:part});
          s.transfer.characters+=part.length;s.transfer.bytes=r.next_offset;save();continue;
        }
        await dashLocal(ctx,s,{op:'finish',entry});s.transfer=null;s.index++;save();continue;
      }
      if(s.phase==='build') {
        const r=await dashLocal(ctx,s,{op:'build',snapshot:s.snapshot,node:s.node});
        if(r.session_id) {s.buildSession=r.session_id;s.phase='building';}
        else {s.output=r;s.phase=r.sha===s.expectedBlob?'unchanged':'prepared';}
        save();continue;
      }
      if(s.phase==='building') {
        const r=await ctx.tools.write_stdin({session_id:s.buildSession,chars:'',yield_time_ms:1000,max_output_tokens:1000});
        if(r.session_id)break;
        dashCheck(r.exit_code===0,'Local projector failed; private logs retained');
        s.output=JSON.parse(r.output);s.phase=s.output.sha===s.expectedBlob?'unchanged':'prepared';save();continue;
      }
      if(s.phase==='collect_output') {
        if(s.outputOffset<s.output.size) {
          let r;
          try { r=await dashLocal(ctx,s,{op:'read_output',offset:s.outputOffset,count:s.readChunk,size:s.output.size},48000); }
          catch(e) {if(s.readChunk>4096){s.readChunk=Math.floor(s.readChunk/2/3)*3;save();continue;}throw e;}
          dashCheck(r.offset===s.outputOffset && r.bytes>0 && typeof r.data==='string', 'Invalid output transport');
          s.outputChunks.push(r.data);s.outputOffset+=r.bytes;save();continue;
        }
        s.phase='publish_ready';save();break;
      }
      if(s.phase==='publish_ready')break;
      throw new Error('Unknown dashboard preparation phase');
    }
  } catch(e) {
    s.reason=dashSafeReason(e,'Unexpected connector or local failure during dashboard preparation; details withheld');
    s.phase='blocked';save();
  }
  return dashStatus(s);
}

/** Explicitly authorize the already reviewed concrete artifact for publication. */
async function prepareDashboardPublication(ctx, key, approvedSHA256) {
  const s=ctx.load(key);
  dashCheck(s?.phase==='prepared' && s.output.sha256===approvedSHA256, 'Exact prepared artifact approval required');
  s.approvedOutput={sha256:approvedSHA256,sha:s.output.sha,size:s.output.size};
  s.outputOffset=0;s.outputChunks=[];s.readChunk=49152;s.phase='collect_output';ctx.store(key,s);
  return dashStatus(s);
}
async function publishDashboardRefresh(ctx, key) {
  const s=ctx.load(key);dashCheck(s?.phase==='publish_ready','Reviewed output transfer is incomplete');
  try {
    const content=s.outputChunks.join(''); // immutable bytes used for this exact upload
    const digest=dashPayloadDigest(content);
    dashCheck(s.approvedOutput && digest.size===s.approvedOutput.size &&
      digest.sha256===s.approvedOutput.sha256 && digest.sha===s.approvedOutput.sha &&
      digest.sha256===s.output.sha256 && digest.sha===s.output.sha,
      'Collected output differs from the approved artifact');
    const head=await dashGet(ctx,'/git/ref/heads/main');
    dashCheck(head.object?.sha===s.mainHead,'Main changed; prepare a fresh snapshot before publishing');
    const mt=dashTree(await dashGet(ctx,'/git/trees/'+s.mainTreeSHA+'?recursive=1'),s.mainTreeSHA);
    dashCheck(dashEntry(mt,DASH_DATA,DASH_DATA).sha===s.expectedBlob,'Dashboard preimage changed');
    s.phase='publishing_blob';ctx.store(key,s);
    const blob=dashResult(await ctx.tools.mcp__codex_apps__github_create_blob({repository_full_name:DASH_REPO,encoding:'base64',content}));
    dashCheck(blob.sha===s.output.sha,'Published blob differs from reviewed artifact');
    s.phase='publishing_tree';ctx.store(key,s);
    const tree=dashResult(await ctx.tools.mcp__codex_apps__github_create_tree({repository_full_name:DASH_REPO,base_tree_sha:s.mainTreeSHA,tree_elements:[{path:DASH_DATA,mode:mt[DASH_DATA].mode,type:'blob',sha:blob.sha}]}));
    const actual=dashTree(await dashGet(ctx,'/git/trees/'+tree.sha+'?recursive=1'),tree.sha);
    dashCheck(dashWithoutData(actual)===dashWithoutData(mt) && actual[DASH_DATA]?.sha===blob.sha &&
      actual[DASH_DATA]?.type==='blob' && actual[DASH_DATA]?.mode===mt[DASH_DATA].mode,'Tree changed outside dashboard/data.json');
    s.phase='publishing_commit';ctx.store(key,s);
    const commit=dashResult(await ctx.tools.mcp__codex_apps__github_create_commit({repository_full_name:DASH_REPO,parent_sha:s.mainHead,tree_sha:tree.sha,message:'chore(dashboard): refresh verified connector snapshot'}));
    const exact=await dashGet(ctx,'/git/commits/'+commit.sha);
    dashCheck(exact.sha===commit.sha && exact.tree?.sha===tree.sha && exact.parents?.length===1 && exact.parents[0].sha===s.mainHead,'Unexpected publication commit');
    s.candidate=commit.sha;s.phase='publication_unknown';ctx.store(key,s);
    await ctx.tools.mcp__codex_apps__github_update_ref({repository_full_name:DASH_REPO,branch_name:'main',sha:commit.sha,expected_sha:s.mainHead,force:false});
    return resolveDashboardPublication(ctx,key);
  } catch(e) {
    s.reason=dashSafeReason(e,'Unexpected connector or local failure during dashboard publication; details withheld');
    if(s.phase!=='publication_unknown')s.phase='blocked';ctx.store(key,s);return dashStatus(s);
  }
}
/** Read-only resolution after an uncertain CAS; never submits a replacement write. */
async function resolveDashboardPublication(ctx,key) {
  const s=ctx.load(key);dashCheck(s?.phase==='publication_unknown' && dashSHA(s.candidate),'No uncertain publication to resolve');
  try {
    const current=await dashGet(ctx,'/git/ref/heads/main');
    if(current.object?.sha===s.candidate)s.phase='published';
    else if(current.object?.sha===s.mainHead)s.reason='Publication not observed; no automatic retry';
    else {
      const comparison=await dashGet(ctx,'/compare/'+s.candidate+'...'+current.object.sha);
      if(['ahead','identical'].includes(comparison.status))s.phase='published';
      else s.reason='Main changed and publication is not in its ancestry';
    }
    if(s.phase==='published'){s.outputChunks=[];s.reason=null;}
  } catch(_) {s.reason='Unable to resolve publication; do not retry blindly';}
  ctx.store(key,s);return dashStatus(s);
}
if(typeof module!=='undefined' && module.exports)module.exports={driveDashboardRefresh,
  prepareDashboardPublication,publishDashboardRefresh,resolveDashboardPublication,
  dashTree,dashWithoutData,dashEntry,dashPayloadDigest,DASH_LOCAL,DASH_MAIN_FILES,DASH_COORD_FILES};
