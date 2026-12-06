const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const os = require('node:os');
const path = require('node:path');
const crypto = require('node:crypto');
const {execFile} = require('node:child_process');
const {promisify} = require('node:util');
const exec = promisify(execFile);
const {prepareConnectorGateway} = require('../engine/connector_bootstrap.js');
const MAIN = 'a'.repeat(40), TREE = 'b'.repeat(40), PREFIX = 'lab/factory/engine/';
const blob = content => {const b = Buffer.from(content); return crypto.createHash('sha1').update(Buffer.concat([Buffer.from('blob ' + b.length + '\0'), b])).digest('hex');};

async function fixture(t, mutate = () => {}) {
  const baseDir = await fs.mkdtemp(path.join(os.tmpdir(), 'lab-source-bootstrap-'));
  t.after(() => fs.rm(baseDir, {recursive:true, force:true}));
  const sources = {
    [PREFIX+'connector_host.py']: '# verified bootstrap\n',
    [PREFIX+'runner.py']: '# '+ 'x'.repeat(7997) + '🙂\n',
    [PREFIX+'connector_driver.js']: '// reviewed driver\n',
    [PREFIX+'connector_bootstrap.js']: '// reviewed preparation\n'
  };
  const data = {sources, tree:{truncated:false,tree:Object.entries(sources).map(([p,c])=>({path:p,sha:blob(c),type:'blob',mode:'100644'}))},head:MAIN,downloads:0};
  mutate(data);
  const saved = new Map();
  const tools = {
    mcp__codex_apps__github_fetch: async ({url}) => {
      let result;
      if (url.endsWith('/git/ref/heads/main')) result={object:{sha:data.head}};
      else if (url.endsWith('/git/commits/'+MAIN)) result={tree:{sha:TREE}};
      else if (url.endsWith('/git/trees/'+TREE+'?recursive=1')) result=data.tree;
      else throw new Error('Unexpected repository read');
      return {structuredContent:{content:JSON.stringify(result)}};
    },
    mcp__codex_apps__github_fetch_file: async ({repository_full_name,path:p,ref}) => {
      assert.equal(repository_full_name,'bombadil-labs/research-lab');assert.equal(ref,MAIN);
      data.downloads++;
      if (data.moveMain) data.head='c'.repeat(40);
      const item=data.tree.tree.find(x=>x.path===p);
      return {structuredContent:{sha:item.sha,content:sources[p]}};
    },
    exec_command: async ({cmd}) => {
      try {const result=await exec('/bin/bash',['-c',cmd],{maxBuffer:1000000});return {exit_code:0,output:result.stdout};}
      catch(e){return {exit_code:e.code||1,output:''};}
    }
  };
  return {context:{tools,store:(k,v)=>saved.set(k,v)}, options:{key:'test',baseDir},data,saved};
}

test('prepares exact verified source, preserving Unicode across chunk boundaries', async t => {
  const f=await fixture(t);const p=await prepareConnectorGateway(f.context,f.options);
  assert.equal(p.mainCommit,MAIN);assert.equal(p.verifiedFiles,4);
  assert.equal(await fs.readFile(path.join(p.checkout,PREFIX+'runner.py'),'utf8'),f.data.sources[PREFIX+'runner.py']);
  assert.equal((await fs.stat(path.dirname(p.checkout))).mode&0o777,0o700);
  assert.equal((await fs.stat(path.join(p.checkout,PREFIX+'runner.py'))).mode&0o777,0o600);
  assert.equal(f.saved.get('connector-prepared:test').driverBlob,blob(f.data.sources[PREFIX+'connector_driver.js']));
});
test('rejects mismatched downloaded bytes even when tool metadata repeats expected SHA', async t => {
  const f=await fixture(t,d=>{d.sources[PREFIX+'runner.py']='changed bytes\n';});
  await assert.rejects(prepareConnectorGateway(f.context,f.options),/preparation did not finish/);
  assert.equal(f.saved.size,0);
});
test('rejects truncated inventory before creating or downloading source', async t => {
  const f=await fixture(t,d=>{d.tree.truncated=true;});
  await assert.rejects(prepareConnectorGateway(f.context,f.options),/Complete trusted source tree/);
  assert.equal(f.data.downloads,0);
});
test('rejects source traversal and symbolic source metadata', async t => {
  for (const unsafe of [{path:PREFIX+'../evil.py',mode:'100644'}, {path:PREFIX+'evil.py',mode:'120000'}]) {
    const f=await fixture(t,d=>{d.tree.tree.push({...unsafe,type:'blob',sha:'d'.repeat(40)});});
    await assert.rejects(prepareConnectorGateway(f.context,f.options),/Unsafe executable source/);
    assert.equal(f.data.downloads,0);
  }
});
test('never overwrites an existing runtime checkout', async t => {
  const f=await fixture(t);await prepareConnectorGateway(f.context,f.options);
  await assert.rejects(prepareConnectorGateway(f.context,f.options),/preparation did not finish/);
});
test('rejects main moving during preparation without publishing ready state', async t => {
  const f=await fixture(t,d=>{d.moveMain=true;});
  await assert.rejects(prepareConnectorGateway(f.context,f.options),/Trusted main changed during preparation/);
  assert.equal(f.saved.size,0);
});
