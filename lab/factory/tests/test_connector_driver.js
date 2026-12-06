'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const os=require('node:os');
const path=require('node:path');
const cp=require('node:child_process');
const crypto=require('node:crypto');
const driver=require('../engine/connector_driver.js');
const P='mcp__codex_apps__github_';
let tests=0;

async function test(name, callback) {
  await callback(); tests++; process.stdout.write('ok '+tests+' - '+name+'\n');
}
function clone(value) { return value===undefined ? undefined : JSON.parse(JSON.stringify(value)); }
function fixture(request, response={sha:'a'.repeat(40)}) {
  const directory=fs.mkdtempSync(path.join(os.tmpdir(),'connector-driver-test-'));
  const rpcDir=path.join(directory,'rpc');fs.mkdirSync(rpcDir,{mode:0o700});
  const raw=Buffer.from(JSON.stringify(request));
  const requestFile=path.join(rpcDir,'request-1.json');fs.writeFileSync(requestFile,raw,{mode:0o600});
  const notice={schema:'lab-connector-rpc-notice-v1',id:1,request_file:requestFile,
    bytes:raw.length,sha256:crypto.createHash('sha256').update(raw).digest('hex')};
  const states=new Map();let dispatched=0,failedWrite=false,pollCalls=0;
  let completionWritten=false,fragmentTail=null,completionTail=null,identityChanged=false;
  const controls={failFirstResponseWrite:false,wrongHash:false,throwPrivateError:false,
    fragmentedNotices:false,replaceNoticeIdentity:false,invalidNoticePermissions:false,truncateNotice:false};
  const noticeFile=path.join(directory,'diagnostics.json.notices.jsonl');
  const ctx={load:key=>clone(states.get(key)),store:(key,value)=>states.set(key,clone(value)),tools:{}};
  ctx.tools.exec_command=async args=>{
    if (args.cmd.includes('/lab/factory/engine/connector_host.py')) {
      const selected={...notice,sha256:controls.wrongHash?'0'.repeat(64):notice.sha256};
      const text=JSON.stringify(selected)+'\n';
      fragmentTail=controls.fragmentedNotices?text.slice(17):null;
      fs.writeFileSync(noticeFile,fragmentTail?text.slice(0,17):text);
      if (controls.invalidNoticePermissions) fs.chmodSync(noticeFile,0o644);
      return {session_id:123,output:''};
    }
    const noticeRead=args.cmd.includes('connector_read_notices_v1');
    if (noticeRead && controls.replaceNoticeIdentity && !identityChanged) {
      const replacement=noticeFile+'.replacement';
      fs.writeFileSync(replacement,fs.readFileSync(noticeFile),{mode:0o600});
      fs.renameSync(replacement,noticeFile);identityChanged=true;
    }
    if (noticeRead && !completionWritten && fs.existsSync(path.join(rpcDir,'response-1.json'))) {
      const text=JSON.stringify({schema:'lab-connector-completion-v1',status:'success',
        invocation_id:'connector-fixture',requests:1})+'\n';
      if (controls.truncateNotice) fs.truncateSync(noticeFile,0);
      completionTail=controls.fragmentedNotices?text.slice(11):null;
      fs.appendFileSync(noticeFile,completionTail?text.slice(0,11):text);completionWritten=true;
    }
    if (controls.failFirstResponseWrite && !failedWrite && args.cmd.includes('response-1.json.tmp')) {
      failedWrite=true;throw new Error('private-secret-must-not-appear');
    }
    try {
      const result={exit_code:0,output:cp.execSync(args.cmd,{encoding:'utf8',maxBuffer:20000,stdio:['ignore','pipe','pipe']})};
      if (noticeRead && fragmentTail) {fs.appendFileSync(noticeFile,fragmentTail);fragmentTail=null;}
      if (noticeRead && completionTail) {fs.appendFileSync(noticeFile,completionTail);completionTail=null;}
      return result;
    } catch (_) { return {exit_code:1,output:'sanitized local failure'}; }
  };
  ctx.tools.write_stdin=async()=>{
    pollCalls++;
    assert.ok(fs.existsSync(path.join(rpcDir,'response-1.json')));
    return {exit_code:0,output:''};
  };
  ctx.tools[request.tool]=async args=>{
    dispatched++;assert.deepEqual(args,request.arguments);
    if (controls.throwPrivateError) throw new Error('private-secret-must-not-appear');
    return clone(response);
  };
  const options={key:'fixture',checkout:directory,mainCommit:'f'.repeat(40),rpcDir,
    diagnostics:path.join(directory,'diagnostics.json'),maxMilliseconds:45000};
  return {ctx,options,directory,rpcDir,request,notice,controls,states,
    dispatched:()=>dispatched,pollCalls:()=>pollCalls,cleanup:()=>fs.rmSync(directory,{recursive:true,force:true})};
}
function request(tool='fetch',args={url:'https://api.github.com/repos/bombadil-labs/research-lab'}) {
  return {schema:'lab-connector-rpc-v1',id:1,tool:P+tool,arguments:args};
}

(async()=>{
  await test('SHA-256/base64/UTF-8 match independent Node implementations',async()=>{
    for (const text of ['', 'abc', 'Unicode π / 🌱', 'x'.repeat(100000)]) {
      const bytes=driver.connectorUTF8(text);
      assert.equal(driver.connectorSHA256(bytes),crypto.createHash('sha256').update(text).digest('hex'));
      assert.equal(driver.connectorBase64(bytes),Buffer.from(text).toString('base64'));
      assert.equal(driver.connectorText(driver.connectorUnbase64(driver.connectorBase64(bytes))),text);
    }
  });
  await test('scope checks reject foreign repository and forced/unconditional ref updates',async()=>{
    assert.throws(()=>driver.validateConnectorTool(request('fetch',{url:'https://api.github.com/repos/other/repo'})));
    assert.throws(()=>driver.validateConnectorTool(request('update_ref',{repository_full_name:'bombadil-labs/research-lab',
      branch_name:'research/project-coordination',sha:'a'.repeat(40),force:true,expected_sha:'b'.repeat(40)})));
    assert.throws(()=>driver.validateConnectorTool(request('update_ref',{repository_full_name:'bombadil-labs/research-lab',
      branch_name:'research/project-coordination',sha:'a'.repeat(40),force:false})));
    for (const tail of ['contents/../secret','contents/%2e%2e/secret','contents/./x','contents//x',
      'contents/x\\y','contents/x#fragment','contents/x\nnext','contents/%00x']) {
      assert.throws(()=>driver.validateConnectorTool(request('fetch',{
        url:'https://api.github.com/repos/bombadil-labs/research-lab/'+tail})));
      assert.throws(()=>driver.validateConnectorTool(request('create_file',{
        repository_full_name:'bombadil-labs/research-lab',branch:'research/project-coordination',
        path:'lab/factory/'+tail,content:'x',message:'test'})));
    }
    for (const encoding of ['utf-8','base64']) {
      assert.equal(driver.validateConnectorTool(request('fetch_file',{
        repository_full_name:'bombadil-labs/research-lab',path:'lab/factory/ADMISSION.json',
        ref:'f'.repeat(40),encoding})),false);
    }
    for (const change of [{repository_full_name:'other/repo'},{start_line:1},{encoding:'unknown'},
      {path:'lab/factory/%2e%2e/secret'},{ref:''}]) {
      assert.throws(()=>driver.validateConnectorTool(request('fetch_file',{
        repository_full_name:'bombadil-labs/research-lab',path:'lab/factory/ADMISSION.json',
        ref:'f'.repeat(40),encoding:'utf-8',...change})));
    }
  });
  await test('large request and actual response cross private chunk transport exactly once',async()=>{
    const original=request('create_tree',{repository_full_name:'bombadil-labs/research-lab',base_tree_sha:'b'.repeat(40),
      tree_elements:[{path:'lab/factory/POOL.json',mode:'100644',type:'blob',content:'private-lease-fixture'.repeat(5000)}]});
    const f=fixture(original,{sha:'a'.repeat(40),large:'private-result'.repeat(3000)});
    try {
      const result=await driver.driveConnectorGateway(f.ctx,f.options);
      assert.equal(result.status,'success');assert.equal(f.dispatched(),1);
      const file=path.join(f.rpcDir,'response-1.json');
      assert.equal(fs.statSync(file).mode&0o777,0o600);
      const actual=JSON.parse(fs.readFileSync(file));
      assert.equal(actual.result.large,'private-result'.repeat(3000));
      assert.ok(!JSON.stringify(result).includes('private-'));
    } finally {f.cleanup();}
  });
  await test('interrupted dispatched mutation is never replayed',async()=>{
    const f=fixture(request('create_commit',{repository_full_name:'bombadil-labs/research-lab',
      tree_sha:'a'.repeat(40),parent_sha:'b'.repeat(40),message:'test'}));
    try {
      f.states.set('fixture',{schema:'lab-connector-driver-v2',key:'fixture',phase:'running',completed:0,
        ...f.options,python:'python3',
        pending:{id:1,phase:'dispatching',mutation:true,request:f.request}});
      const result=await driver.driveConnectorGateway(f.ctx,f.options);
      assert.equal(result.status,'unknown');assert.equal(f.dispatched(),0);
    } finally {f.cleanup();}
  });
  await test('a saved invocation cannot be reused with changed prepared options',async()=>{
    const f=fixture(request());
    try {
      const result=await driver.driveConnectorGateway(f.ctx,f.options);assert.equal(result.status,'success');
      const before=f.dispatched();
      for (const changed of [{mainCommit:'e'.repeat(40)},{checkout:f.directory+'/different'},
        {rpcDir:f.rpcDir+'/different'},{diagnostics:f.directory+'/other.json'},{python:'different-python'},
        {archiveCacheDir:f.directory+'/other-cache'}]) {
        await assert.rejects(()=>driver.driveConnectorGateway(f.ctx,{...f.options,...changed}),/Prepared options differ/);
        assert.equal(f.dispatched(),before);
      }
    } finally {f.cleanup();}
  });
  await test('large-response patch fast path is private, hash-verified and resumes without redispatch',async()=>{
    const f=fixture(request(),{sha:'a'.repeat(40),large:'Ω-private-result'.repeat(100000)});
    let patches=0,failAfterPatch=true;
    f.ctx.tools.apply_patch=async patch=>{
      patches++;
      const lines=patch.split('\n'), target=lines[1].slice('*** Add File: '.length);
      assert.equal(target,path.join(f.rpcDir,'response-1.json.tmp'));
      fs.writeFileSync(target,lines[2].slice(1)+'\n',{mode:0o644});
      if (failAfterPatch) {failAfterPatch=false;throw new Error('local-result-unknown');}
      return {};
    };
    try {
      const first=await driver.driveConnectorGateway(f.ctx,f.options);
      assert.equal(first.status,'blocked');assert.equal(f.dispatched(),1);assert.equal(patches,1);
      const second=await driver.driveConnectorGateway(f.ctx,f.options);
      assert.equal(second.status,'success');assert.equal(f.dispatched(),1);assert.equal(patches,1);
      const target=path.join(f.rpcDir,'response-1.json');
      assert.equal(fs.statSync(target).mode&0o777,0o600);
      const actual=JSON.parse(fs.readFileSync(target));assert.equal(actual.result.large,'Ω-private-result'.repeat(100000));
    } finally {f.cleanup();}
  });
  await test('large-response fast path refuses a dangling symlink before local patch',async()=>{
    const f=fixture(request(),{large:'private-result'.repeat(5000)});
    let patches=0;
    f.ctx.tools.apply_patch=async()=>{patches++;throw new Error('must not patch');};
    const outside=path.join(f.directory,'outside');
    fs.symlinkSync(outside,path.join(f.rpcDir,'response-1.json.tmp'));
    try {
      const result=await driver.driveConnectorGateway(f.ctx,f.options);
      assert.equal(result.status,'blocked');assert.equal(patches,0);assert.equal(f.dispatched(),1);
      assert.equal(fs.existsSync(outside),false);
    } finally {f.cleanup();}
  });
  await test('saved actual response survives local write interruption without remote redispatch',async()=>{
    const f=fixture(request());f.controls.failFirstResponseWrite=true;
    try {
      const first=await driver.driveConnectorGateway(f.ctx,f.options);
      assert.equal(first.status,'blocked');assert.equal(f.dispatched(),1);
      assert.ok(!JSON.stringify(first).includes('private-secret'));
      assert.ok(f.ctx.load('fixture').pending.response);
      const second=await driver.driveConnectorGateway(f.ctx,f.options);
      assert.equal(second.status,'success');assert.equal(f.dispatched(),1);
    } finally {f.cleanup();}
  });
  await test('notice hash mismatch blocks before any repository tool dispatch',async()=>{
    const f=fixture(request());f.controls.wrongHash=true;
    try {
      const result=await driver.driveConnectorGateway(f.ctx,f.options);
      assert.equal(result.status,'blocked');assert.equal(f.dispatched(),0);
    } finally {f.cleanup();}
  });
  await test('fragmented private notices and completion avoid per-request process polling',async()=>{
    const f=fixture(request());f.controls.fragmentedNotices=true;
    try {
      const result=await driver.driveConnectorGateway(f.ctx,f.options);
      assert.equal(result.status,'success');assert.equal(f.dispatched(),1);
      assert.equal(f.pollCalls(),1); // final collection only
      const state=f.ctx.load('fixture');
      assert.equal(state.output,'');assert.equal(state.noticeOffset,fs.statSync(state.noticeFile).size);
    } finally {f.cleanup();}
  });
  await test('private notice inode and permissions are checked before dispatch',async()=>{
    for (const control of ['replaceNoticeIdentity','invalidNoticePermissions']) {
      const f=fixture(request());f.controls[control]=true;
      try {
        const result=await driver.driveConnectorGateway(f.ctx,f.options);
        assert.equal(result.status,'blocked');assert.equal(f.dispatched(),0);assert.equal(f.pollCalls(),0);
      } finally {f.cleanup();}
    }
  });
  await test('truncated notice stream cannot replay an already answered request',async()=>{
    const f=fixture(request());f.controls.truncateNotice=true;
    try {
      const result=await driver.driveConnectorGateway(f.ctx,f.options);
      assert.equal(result.status,'blocked');assert.equal(f.dispatched(),1);
      assert.equal(f.ctx.load('fixture').completed,1);
    } finally {f.cleanup();}
  });
  await test('tool transport exception becomes unknown operational failure without leaked text',async()=>{
    const f=fixture(request());f.controls.throwPrivateError=true;
    try {
      await driver.driveConnectorGateway(f.ctx,f.options);
      const response=JSON.parse(fs.readFileSync(path.join(f.rpcDir,'response-1.json')));
      assert.deepEqual(response,{id:1,ok:false,error:{}});assert.equal(f.dispatched(),1);
    } finally {f.cleanup();}
  });
  await test('an explicitly selected private archive cache is bound at isolated host startup',async()=>{
    for (const enabled of [true,false]) {
      const directory=fs.mkdtempSync(path.join(os.tmpdir(),'connector-cache-start-'));
      try {
        const engine=path.join(directory,'lab/factory/engine');fs.mkdirSync(engine,{recursive:true});
        const cache=path.join(directory,"cache with 'quotes'");fs.mkdirSync(cache,{mode:0o700});
        const resultFile=path.join(directory,'observed.json');
        fs.writeFileSync(path.join(engine,'connector_host.py'),
          "import json,os,sys\nfrom pathlib import Path\n"+
          "Path("+JSON.stringify(resultFile)+").write_text(json.dumps({'cache':os.environ.get('LAB_ARCHIVE_CACHE_DIR'),'isolated':sys.flags.isolated,'no_bytecode':sys.dont_write_bytecode}))\n"+
          "print(json.dumps({'schema':'lab-connector-completion-v1','status':'success','invocation_id':'cache-fixture','requests':0}))\n");
        const saved=new Map(),ctx={load:k=>clone(saved.get(k)),store:(k,v)=>saved.set(k,clone(v)),tools:{
          exec_command:async ({cmd})=>({exit_code:0,output:cp.execSync(cmd,{encoding:'utf8',
            env:{...process.env,LAB_ARCHIVE_CACHE_DIR:'/unvalidated-inherited-value'},stdio:['ignore','pipe','pipe']})})
        }};
        const options={key:'cache-start',checkout:directory,mainCommit:'f'.repeat(40),
          rpcDir:path.join(directory,'rpc'),diagnostics:path.join(directory,'diagnostics.json'),
          archiveCacheDir:enabled?cache:null};
        const result=await driver.driveConnectorGateway(ctx,options);assert.equal(result.status,'success');
        assert.deepEqual(JSON.parse(fs.readFileSync(resultFile)),{cache:enabled?cache:null,isolated:1,no_bytecode:true});
        if (enabled) {
          assert.equal(saved.get('cache-start').archiveCacheInode,fs.statSync(cache).ino);
          assert.equal(saved.get('cache-start').archiveCacheDevice,fs.statSync(cache).dev);
        }
      } finally {fs.rmSync(directory,{recursive:true,force:true});}
    }
  });
  await test('unsafe private archive cache selection fails before any repository dispatch',async()=>{
    for (const kind of ['public','symlink']) {
      const f=fixture(request());
      try {
        const cache=path.join(f.directory,'cache');
        if (kind==='public') fs.mkdirSync(cache,{mode:0o755});
        else fs.symlinkSync(f.directory,cache);
        await assert.rejects(driver.driveConnectorGateway(f.ctx,{...f.options,archiveCacheDir:cache}),/Local RPC transfer/);
        assert.equal(f.dispatched(),0);assert.equal(f.pollCalls(),0);
      } finally {f.cleanup();}
    }
  });
  process.stdout.write('Passed '+tests+' connector driver tests.\n');
})().catch(error=>{process.stderr.write(error.stack+'\n');process.exitCode=1;});
