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
const COORD = 'd'.repeat(40), STORAGE = 'lab/factory/storage/';
const blob = content => {const b = Buffer.from(content); return crypto.createHash('sha1').update(Buffer.concat([Buffer.from('blob ' + b.length + '\0'), b])).digest('hex');};
const canonical = value => value && typeof value==='object' ? (Array.isArray(value) ?
  '['+value.map(canonical).join(',')+']' : '{'+Object.keys(value).sort().map(k=>JSON.stringify(k)+':'+canonical(value[k])).join(',')+'}') : JSON.stringify(value);
const digest = value => crypto.createHash('sha256').update(canonical(value)).digest('hex');
const exact = content => ({content,encoding:'utf-8',sha:blob(content),size:Buffer.byteLength(content)});

async function fixture(t, mutate = () => {}) {
  const baseDir = await fs.mkdtemp(path.join(os.tmpdir(), 'lab-source-bootstrap-'));
  t.after(() => fs.rm(baseDir, {recursive:true, force:true}));
  const sources = {
    [PREFIX+'connector_host.py']: '# verified bootstrap\n',
    [PREFIX+'runner.py']: '# '+ 'x'.repeat(7997) + '🙂\n',
    [PREFIX+'connector_driver.js']: '// reviewed driver\n',
    [PREFIX+'connector_bootstrap.js']: '// reviewed preparation\n',
    [PREFIX+'connector_archive.py']: await fs.readFile(path.join(__dirname,'../engine/connector_archive.py'),'utf8')
  };
  const data = {sources, tree:{truncated:false,tree:Object.entries(sources).map(([p,c])=>({path:p,sha:blob(c),type:'blob',mode:'100644'}))},head:MAIN,downloads:0,
    fileReads:[],files:{},active:0,maxActive:0,patches:0};
  mutate(data);
  const saved = new Map();
  const tools = {
    mcp__codex_apps__github_fetch: async ({url}) => {
      let result;
      if (url.endsWith('/git/ref/heads/main')) result={object:{sha:data.head}};
      else if (url.endsWith('/git/ref/heads/research/project-coordination')) result={object:{sha:COORD}};
      else if (url.endsWith('/git/commits/'+MAIN)) result={tree:{sha:TREE}};
      else if (url.endsWith('/git/trees/'+TREE+'?recursive=1')) result=data.tree;
      else throw new Error('Unexpected repository read');
      return {structuredContent:{content:JSON.stringify(result)}};
    },
    mcp__codex_apps__github_fetch_file: async ({repository_full_name,path:p,ref,encoding}) => {
      assert.equal(repository_full_name,'bombadil-labs/research-lab');assert.equal(encoding,'utf-8');
      if (ref===COORD) {
        data.fileReads.push(p);data.active++;data.maxActive=Math.max(data.maxActive,data.active);
        await new Promise(resolve=>setTimeout(resolve,5));data.active--;
        assert.ok(data.files[p]);
        return {structuredContent:JSON.parse(JSON.stringify(data.files[p]))};
      }
      assert.equal(ref,MAIN);
      data.downloads++;
      if (data.moveMain) data.head='c'.repeat(40);
      const item=data.tree.tree.find(x=>x.path===p);
      return {structuredContent:{sha:item.sha,content:sources[p]}};
    },
    apply_patch: async patch => {
      const lines=patch.split('\n'), target=lines[1].slice('*** Add File: '.length);
      assert.ok(target.startsWith(baseDir+'/lab-connector-'));
      assert.equal(lines.length,4);assert.equal(lines[0],'*** Begin Patch');assert.equal(lines[3],'*** End Patch');
      await fs.writeFile(target,lines[2].slice(1)+'\n',{mode:0o644,flag:'wx'});data.patches++;
      return {};
    },
    exec_command: async ({cmd}) => {
      try {const result=await exec('/bin/bash',['-c',cmd],{maxBuffer:1000000});return {exit_code:0,output:result.stdout};}
      catch(e){return {exit_code:e.code||1,output:''};}
    }
  };
  return {context:{tools,store:(k,v)=>saved.set(k,v)}, options:{key:'test',baseDir,prepareArchiveCache:false},data,saved};
}

async function cacheFixture(t) {
  const f=await fixture(t);f.options.prepareArchiveCache=true;
  const refs={journal:[],task:{},outbox:{}};
  for (const [index,kind] of ['journal','journal','task','outbox'].entries()) {
    const value={schema:'fixture-'+kind,index,unicode:'exact π 🙂 bytes',padding:'x'.repeat(index===0?55000:10)};
    const key=digest(value),p=STORAGE+kind+'/'+key+'.json';
    const ref={path:p,sha256:key};
    if (kind==='journal') refs.journal.push(ref);else refs[kind][String(index)]=ref;
    f.data.files[p]=exact(canonical(value)+'\n');
  }
  const unused={unused:true};
  f.data.unused=STORAGE+'task/'+digest(unused)+'.json';f.data.files[f.data.unused]=exact(canonical(unused)+'\n');
  f.data.manifest={revision:1,_storage:{schema:'lab-pool-storage-v1',journal_segments:refs.journal,
    task_segments:refs.task,outbox_segments:refs.outbox}};
  f.data.files['lab/factory/POOL.json']=exact(JSON.stringify(f.data.manifest)+'\n');
  return f;
}

test('prepares exact verified source, preserving Unicode across chunk boundaries', async t => {
  const f=await fixture(t);const p=await prepareConnectorGateway(f.context,f.options);
  assert.equal(p.mainCommit,MAIN);assert.equal(p.verifiedFiles,5);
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

test('prefetches only referenced immutable archives in parallel and reuses verified private cache', async t => {
  const f=await cacheFixture(t);const first=await prepareConnectorGateway(f.context,f.options);
  assert.deepEqual(first.archiveCache,{source_commit:COORD,referenced:4,reused:0,downloaded:4});
  assert.equal(f.data.fileReads.length,5);assert.ok(!f.data.fileReads.includes(f.data.unused));
  assert.ok(f.data.maxActive>1 && f.data.maxActive<=8);assert.equal(f.data.patches,2);
  assert.equal((await fs.stat(first.archiveCacheDir)).mode&0o777,0o700);
  for (const p of f.data.fileReads.filter(p=>p.startsWith(STORAGE))) {
    const target=path.join(first.archiveCacheDir,p.slice(STORAGE.length));
    assert.equal(await fs.readFile(target,'utf8'),f.data.files[p].content);
    assert.equal((await fs.stat(target)).mode&0o777,0o600);
    assert.equal((await fs.stat(path.dirname(target))).mode&0o777,0o700);
  }
  assert.equal((await fs.readdir(path.join(first.checkout,PREFIX))).some(p=>p==='__pycache__'),false);
  f.data.fileReads=[];
  const second=await prepareConnectorGateway(f.context,{...f.options,key:'second'});
  assert.equal(second.archiveCacheDir,first.archiveCacheDir);
  assert.deepEqual(second.archiveCache,{source_commit:COORD,referenced:4,reused:4,downloaded:0});
  assert.deepEqual(f.data.fileReads,['lab/factory/POOL.json']);
  const changed=f.data.manifest._storage.journal_segments[0].path;
  await fs.writeFile(path.join(first.archiveCacheDir,changed.slice(STORAGE.length)),'{"corrupt":true}\n');
  f.data.fileReads=[];
  const third=await prepareConnectorGateway(f.context,{...f.options,key:'third'});
  assert.equal(third.archiveCache.reused,3);assert.equal(third.archiveCache.downloaded,1);
  assert.deepEqual(f.data.fileReads,['lab/factory/POOL.json',changed]);
});

test('rejects actual file byte, reported size, encoding and archive content-address mismatches', async t => {
  for (const kind of ['manifest-sha','manifest-size','manifest-encoding','object-sha','object-digest']) {
    const f=await cacheFixture(t);
    const p=kind.startsWith('manifest')?'lab/factory/POOL.json':f.data.manifest._storage.journal_segments[0].path;
    if (kind.endsWith('sha')) {f.data.files[p].content+=' ';f.data.files[p].size++;}
    else if (kind.endsWith('size')) f.data.files[p].size++;
    else if (kind.endsWith('encoding')) f.data.files[p].encoding='base64';
    else f.data.files[p]=exact('{"different":"valid Git bytes, wrong content address"}\n');
    await assert.rejects(prepareConnectorGateway(f.context,f.options),/Archive cache verification|Exact archive file metadata/);
    assert.equal(f.saved.size,0);
  }
});

test('unsafe descriptor paths fail before any archive object download', async t => {
  const f=await cacheFixture(t);
  f.data.manifest._storage.journal_segments[0].path='lab/factory/storage/../outside.json';
  f.data.files['lab/factory/POOL.json']=exact(JSON.stringify(f.data.manifest));
  await assert.rejects(prepareConnectorGateway(f.context,f.options),/Archive cache verification/);
  assert.deepEqual(f.data.fileReads,['lab/factory/POOL.json']);assert.equal(f.saved.size,0);
});

test('cache directories and existing cache objects cannot be symlinks or publicly readable', async t => {
  for (const kind of ['root-symlink','root-public','object-symlink','object-public']) {
    const f=await cacheFixture(t),cache=path.join(f.options.baseDir,'lab-connector-archive-cache');
    const outside=path.join(f.options.baseDir,'outside');await fs.mkdir(outside,{mode:0o700});
    if (kind==='root-symlink') await fs.symlink(outside,cache);
    else {
      await fs.mkdir(cache,{mode:kind==='root-public'?0o755:0o700});
      if (kind.startsWith('object')) {
        const p=f.data.manifest._storage.journal_segments[0].path;
        const target=path.join(cache,p.slice(STORAGE.length));await fs.mkdir(path.dirname(target),{mode:0o700});
        if (kind==='object-symlink') await fs.symlink(path.join(outside,'untouched'),target);
        else await fs.writeFile(target,f.data.files[p].content,{mode:0o644});
      }
    }
    await assert.rejects(prepareConnectorGateway(f.context,f.options),/Archive cache verification/);
    assert.deepEqual(await fs.readdir(outside),[]);assert.equal(f.saved.size,0);
  }
});
