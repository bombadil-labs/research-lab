import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync,writeFileSync,mkdtempSync,rmSync,statSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {resolve,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import {spawnSync} from 'node:child_process';
import vm from 'node:vm';
const here=dirname(fileURLToPath(import.meta.url));
const projectors=process.env.DASHBOARD_PROJECTOR_ROOT||resolve(here,'..');
const scope={module:{exports:{}},console};
vm.runInNewContext(readFileSync(resolve(here,'connector-refresh.js'),'utf8'),scope);
const api=scope.module.exports;
const sha=s=>createHash('sha1').update(s).digest('hex');
const blobsha=s=>sha(Buffer.concat([Buffer.from('blob '+Buffer.byteLength(s)+'\0'),Buffer.from(s)]));
const encode=o=>({structuredContent:{content:JSON.stringify(o)}});
const now='2026-12-06T18:29:56Z';

function fixture(t,{backlog=false,corruptBlob=false,privacyFailure=false}={}) {
  const root=mkdtempSync(resolve(tmpdir(),'dashboard-connector-test-'));
  t.after(()=>rmSync(root,{recursive:true,force:true}));
  const blobs=new Map(),trees=new Map(),commits=new Map(),stored=new Map(),writes=[];
  function entry(path,content){const id=blobsha(content);blobs.set(id,content);return{path,mode:'100644',type:'blob',sha:id,size:Buffer.byteLength(content)};}
  function tree(entries){const id=sha(JSON.stringify(entries));trees.set(id,{sha:id,truncated:false,tree:entries});return id;}
  const mainEntries=api.DASH_MAIN_FILES.map(path=>{
    let content;
    if(path==='lab/factory/CONTROL.json')content=JSON.stringify({enabled:true,budgets:{}});
    else if(path==='lab/factory/ADMISSION.json')content=JSON.stringify({enabled:true});
    else if(path==='lab/factory/STANDING_QUESTIONS.json')content=JSON.stringify({questions:[]});
    else content=readFileSync(resolve(projectors,path),'utf8');
    if(privacyFailure&&path==='dashboard/build-data.mjs')content+='\nconst injected=JSON.parse(readFileSync(target,"utf8"));injected.receipts=[];writeFileSync(target,JSON.stringify(injected));\n';
    return entry(path,content);
  });
  mainEntries.push(entry('dashboard/data.json','{}\n'));
  const coordEntries=[
    entry('lab/factory/POOL.json',JSON.stringify({revision:1416,updated_at:now,tasks:[],questions:[],workers:{},_engine:{mode:'paused'}})),
    entry('lab/factory/knowledge/METHODS.json',JSON.stringify({methods:[]})),
    entry('lab/factory/knowledge/GRAPH.json',JSON.stringify({nodes:[],assertions:[]})),
  ];
  if(backlog)coordEntries.push(entry('lab/factory/discovery/BACKLOG.json',JSON.stringify({items:{},ranking:[]})));
  const initial=sha('main'),coord=sha('coord');let head=initial;
  commits.set(initial,{sha:initial,tree:{sha:tree(mainEntries)},parents:[],committer:{date:now}});
  commits.set(coord,{sha:coord,tree:{sha:tree(coordEntries)},parents:[],committer:{date:now}});
  const tools={
    async mcp__codex_apps__github_fetch_file({path,ref,encoding}) {
      assert.equal(encoding,'base64');
      const e=trees.get(commits.get(ref)?.tree.sha)?.tree.find(e=>e.path===path);
      if(!e)return{structuredContent:{error:'not found'}};
      const text=blobs.get(e.sha);
      return{structuredContent:{sha:e.sha,encoding:'base64',content:Buffer.from(corruptBlob?text+'bad':text).toString('base64')}};
    },
    async mcp__codex_apps__github_fetch({url}) {
      const route=url.replace('https://api.github.com/repos/bombadil-labs/research-lab','');
      if(route==='/git/ref/heads/main')return encode({object:{sha:head}});
      if(route==='/git/ref/heads/research/project-coordination')return encode({object:{sha:coord}});
      if(route.startsWith('/git/commits/'))return encode(commits.get(route.split('/').at(-1))||{error:'not found'});
      if(route.startsWith('/git/trees/'))return encode(trees.get(route.split('/').at(-1).split('?')[0])||{error:'not found'});
      if(route.startsWith('/git/blobs/')){
        const id=route.split('/').at(-1),text=blobs.get(id);
        if(text===undefined)return encode({error:'not found'});
        return encode({sha:id,size:Buffer.byteLength(text),encoding:'base64',content:Buffer.from(corruptBlob?text+'bad':text).toString('base64')});
      }
      if(route.startsWith('/compare/'))return encode({status:head===initial?'behind':'diverged'});
      throw Error('Unexpected read '+route);
    },
    async exec_command({cmd}) {
      const r=spawnSync('bash',['-c',cmd],{encoding:'utf8',maxBuffer:32000000,timeout:15000});
      return {exit_code:r.status??1,output:r.stdout||''};
    },
    async mcp__codex_apps__github_create_blob(args){writes.push({kind:'blob'});const raw=Buffer.from(args.content,'base64').toString('utf8');const id=blobsha(raw);blobs.set(id,raw);return{structuredContent:{sha:id}};},
    async mcp__codex_apps__github_create_tree(args){
      writes.push({kind:'tree',args});assert.equal(args.tree_elements.length,1);assert.equal(args.tree_elements[0].path,'dashboard/data.json');
      const entries=trees.get(args.base_tree_sha).tree.map(e=>e.path==='dashboard/data.json'?{...e,sha:args.tree_elements[0].sha,size:Buffer.byteLength(blobs.get(args.tree_elements[0].sha))}:e);
      return{structuredContent:{sha:tree(entries)}};
    },
    async mcp__codex_apps__github_create_commit(args){writes.push({kind:'commit',args});const id=sha(args.parent_sha+args.tree_sha);commits.set(id,{sha:id,tree:{sha:args.tree_sha},parents:[{sha:args.parent_sha}],committer:{date:now}});return{structuredContent:{sha:id}};},
    async mcp__codex_apps__github_update_ref(args){writes.push({kind:'ref',args});assert.equal(args.branch_name,'main');assert.equal(args.force,false);assert.equal(args.expected_sha,head);head=args.sha;return{structuredContent:{object:{sha:head}}};},
  };
  const ctx={tools,load:key=>stored.has(key)?JSON.parse(JSON.stringify(stored.get(key))):undefined,store:(key,value)=>stored.set(key,JSON.parse(JSON.stringify(value)))};
  return{root,ctx,writes,stored,initial,coord,getHead:()=>head,setHead:x=>{head=x;},blobs,commits,trees};
}
async function prepare(f,key='snapshot') {
  let result;
  for(let n=0;n<10;n++){
    result=await api.driveDashboardRefresh(f.ctx,{key,root:f.root,maxSteps:120});
    if(['prepared','unchanged','blocked'].includes(result.status))return result;
  }
  throw Error('Preparation did not terminate');
}
async function collect(f,r,approved=false){
  if(!approved)await api.prepareDashboardPublication(f.ctx,r.key,r.output.sha256);
  for(let n=0;n<10;n++){
    const out=await api.driveDashboardRefresh(f.ctx,{key:r.key,maxSteps:120});
    if(out.status==='publish_ready')return out;
    assert.notEqual(out.status,'blocked');
  }
  throw Error('Output transfer did not terminate');
}

test('real projector and static privacy build prepare privately without remote writes',async t=>{
  const f=fixture(t),r=await prepare(f);
  assert.equal(r.status,'prepared',r.reason);assert.equal(r.revision,1416);assert.equal(r.output.privacy_build_passed,true);assert.equal(f.writes.length,0);
  assert.equal(statSync(r.output.path).mode&0o777,0o600);
  const data=JSON.parse(readFileSync(r.output.path,'utf8'));
  assert.equal(data.lab.mode,'paused');assert.equal(data.meta.coordination_commit,f.coord);
  assert.ok(data.meta.warnings.some(x=>x.includes('backlog')));
});
test('exact output publishes only data.json with expected parent and nonforced main CAS',async t=>{
  const f=fixture(t),r=await prepare(f);await collect(f,r);
  const out=await api.publishDashboardRefresh(f.ctx,r.key);
  assert.equal(out.status,'published',out.reason);assert.equal(f.writes.filter(x=>x.kind==='ref').length,1);
  assert.equal(f.writes.find(x=>x.kind==='ref').args.expected_sha,f.initial);
});
test('data-only commit cannot feed its own input pin; repeated source snapshot skips writes',async t=>{
  const f=fixture(t),r=await prepare(f);await collect(f,r);await api.publishDashboardRefresh(f.ctx,r.key);
  const count=f.writes.length,next=await prepare(f,'second');
  assert.equal(next.status,'unchanged',next.reason);assert.equal(next.main_input,f.initial);assert.equal(f.writes.length,count);
});
test('corrupted downloaded bytes fail verification before projection or publication',async t=>{
  const f=fixture(t,{corruptBlob:true}),r=await prepare(f);
  assert.equal(r.status,'blocked');assert.equal(f.writes.length,0);
});
test('confirmed absent optional backlog is allowed, retrieval failure is not absence',async t=>{
  const f=fixture(t,{backlog:true});const original=f.ctx.tools.mcp__codex_apps__github_fetch_file;
  f.ctx.tools.mcp__codex_apps__github_fetch_file=async args=>args.path.endsWith('/BACKLOG.json')?encode({error:'unavailable'}):original(args);
  const r=await prepare(f);assert.equal(r.status,'blocked');assert.equal(f.writes.length,0);
});
test('existing static privacy check rejects forbidden output before any publication',async t=>{
  const f=fixture(t,{privacyFailure:true}),r=await prepare(f);
  assert.equal(r.status,'blocked');assert.equal(f.writes.length,0);
});
test('artifact-specific approval rejects a different local output digest',async t=>{
  const f=fixture(t),r=await prepare(f);
  await assert.rejects(api.prepareDashboardPublication(f.ctx,r.key,'0'.repeat(64)),/artifact approval/);
  assert.equal(f.writes.length,0);
});
test('changed main parent aborts before creating any Git object',async t=>{
  const f=fixture(t),r=await prepare(f);await collect(f,r);f.setHead(sha('concurrent-main'));
  const out=await api.publishDashboardRefresh(f.ctx,r.key);
  assert.equal(out.status,'blocked');assert.match(out.reason,/Main changed/);assert.equal(f.writes.length,0);
});
test('uncertain CAS resolves accepted candidate without a second write',async t=>{
  const f=fixture(t),r=await prepare(f);await collect(f,r);
  const update=f.ctx.tools.mcp__codex_apps__github_update_ref;
  f.ctx.tools.mcp__codex_apps__github_update_ref=async args=>{await update(args);throw Error('response lost');};
  const unknown=await api.publishDashboardRefresh(f.ctx,r.key);assert.equal(unknown.status,'publication_unknown');
  const out=await api.resolveDashboardPublication(f.ctx,r.key);assert.equal(out.status,'published');assert.equal(f.writes.filter(x=>x.kind==='ref').length,1);
});
test('incomplete trees and nonregular source files fail closed',()=>{
  assert.throws(()=>api.dashTree({sha:'a'.repeat(40),truncated:true,tree:[]},'a'.repeat(40)),/Incomplete/);
  assert.throws(()=>api.dashEntry({'script':{type:'blob',mode:'120000',sha:'a'.repeat(40),size:5}},'script','script'),/regular/);
});
test('upload digests match independent Node hashes across binary and padding boundaries',()=>{
  for(const length of [1,2,3,55,56,63,64,65,1024,65539]){
    const raw=Buffer.alloc(length);for(let i=0;i<length;i++)raw[i]=(i*37+length)&255;
    const actual=api.dashPayloadDigest(raw.toString('base64'));
    assert.equal(actual.size,length);
    assert.equal(actual.sha256,createHash('sha256').update(raw).digest('hex'));
    assert.equal(actual.sha,createHash('sha1').update(Buffer.concat([Buffer.from('blob '+raw.length+'\0'),raw])).digest('hex'));
  }
});
test('same-size local mutation after approval is blocked before any remote write',async t=>{
  const f=fixture(t),r=await prepare(f);
  await api.prepareDashboardPublication(f.ctx,r.key,r.output.sha256);
  const raw=readFileSync(r.output.path),at=raw.indexOf(Buffer.from('paused'));assert.ok(at>=0);
  raw[at]='x'.charCodeAt(0);writeFileSync(r.output.path,raw);
  await collect(f,r,true);
  const out=await api.publishDashboardRefresh(f.ctx,r.key);
  assert.equal(out.status,'blocked');assert.match(out.reason,/differs from the approved artifact/);assert.equal(f.writes.length,0);
});
test('corrupted assembled payload is blocked before any remote write',async t=>{
  const f=fixture(t),r=await prepare(f);await collect(f,r);
  const s=f.ctx.load(r.key),raw=Buffer.from(s.outputChunks[0],'base64');raw[0]^=1;
  s.outputChunks[0]=raw.toString('base64');f.ctx.store(r.key,s);
  const out=await api.publishDashboardRefresh(f.ctx,r.key);
  assert.equal(out.status,'blocked');assert.match(out.reason,/differs from the approved artifact/);assert.equal(f.writes.length,0);
});
test('both approved digest identities are enforced independently',async t=>{
  const f=fixture(t),r=await prepare(f);await collect(f,r);const original=f.ctx.load(r.key);
  for(const [field,length]of [['sha',40],['sha256',64]]){
    const changed=JSON.parse(JSON.stringify(original));changed.approvedOutput[field]='0'.repeat(length);f.ctx.store(r.key,changed);
    const out=await api.publishDashboardRefresh(f.ctx,r.key);
    assert.equal(out.status,'blocked');assert.equal(f.writes.length,0);
  }
});
test('unexpected preparation tool errors never expose their secret message',async t=>{
  const f=fixture(t),marker='SECRET_PREPARE_MARKER_4591';
  f.ctx.tools.mcp__codex_apps__github_fetch=async()=>{throw Error(marker);};
  const r=await prepare(f);assert.equal(r.status,'blocked');
  assert.equal(JSON.stringify(r).includes(marker),false);assert.equal(JSON.stringify(f.ctx.load(r.key)).includes(marker),false);
  assert.match(r.reason,/details withheld/);assert.equal(f.writes.length,0);
});
test('unexpected publication tool errors never expose their secret message',async t=>{
  const f=fixture(t),r=await prepare(f);await collect(f,r);const marker='SECRET_PUBLISH_MARKER_8592';
  f.ctx.tools.mcp__codex_apps__github_create_blob=async()=>{throw Error(marker);};
  const out=await api.publishDashboardRefresh(f.ctx,r.key);assert.equal(out.status,'blocked');
  assert.equal(JSON.stringify(out).includes(marker),false);assert.equal(JSON.stringify(f.ctx.load(r.key)).includes(marker),false);
  assert.match(out.reason,/details withheld/);assert.equal(f.writes.length,0);
});
