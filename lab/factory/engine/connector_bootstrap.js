/* Prepare a clean trusted-main checkout inside functions.exec.
 * Load this reviewed file from an immutable main commit before invoking it.
 * No source bytes, credentials, commands or canonical state are printed.
 */
async function prepareConnectorGateway(context, options) {
  const {tools, store} = context;
  const repo = 'bombadil-labs/research-lab';
  const prefix = 'lab/factory/engine/';
  const sha = /^[0-9a-f]{40}$/;
  const check = (value, message) => { if (!value) throw new Error(message); };
  const quote = value => "'" + value.replaceAll("'", "'\"'\"'") + "'";
  const structured = result => {
    let value = result;
    for (let i = 0; i < 6; i++) {
      check(value && typeof value === 'object', 'Invalid connector response');
      check(!value.isError && !value.error && !value.error_code, 'Connector read failed');
      if (value.structuredContent) { value = value.structuredContent; continue; }
      return value;
    }
    throw new Error('Invalid connector response nesting');
  };
  const get = async path => {
    const value = structured(await tools.mcp__codex_apps__github_fetch({
      url: 'https://api.github.com/repos/' + repo + '/' + path
    }));
    return typeof value.content === 'string' ? JSON.parse(value.content) : value;
  };
  const run = async (script, argument, maxTokens = 1000) => {
    const result = await tools.exec_command({
      cmd: 'python3 -I -B -c ' + quote(script) + ' ' + quote(JSON.stringify(argument)),
      max_output_tokens: maxTokens,
      yield_time_ms: 1000
    });
    check(result.exit_code === 0 && !result.session_id, 'Source preparation did not finish successfully');
    return result.output;
  };
  check(typeof options.key === 'string' && /^[A-Za-z0-9_-]{1,120}$/.test(options.key), 'Invalid preparation key');
  check(typeof options.baseDir === 'string' && options.baseDir.startsWith('/') &&
    !options.baseDir.split('/').includes('..') && !/[\0\r\n]/.test(options.baseDir), 'Absolute scratch directory required');
  const head = (await get('git/ref/heads/main')).object?.sha;
  check(sha.test(head || ''), 'Current trusted main unavailable');
  if (options.expectedMainCommit) check(head === options.expectedMainCommit, 'Trusted main moved before preparation');
  const commit = await get('git/commits/' + head);
  check(sha.test(commit.tree?.sha || ''), 'Trusted source tree unavailable');
  const tree = await get('git/trees/' + commit.tree.sha + '?recursive=1');
  check(tree.truncated === false && Array.isArray(tree.tree), 'Complete trusted source tree required');
  const entries = tree.tree.filter(item => item.path?.startsWith(prefix) &&
    (item.path.endsWith('.py') || ['connector_driver.js', 'connector_bootstrap.js'].includes(item.path.slice(prefix.length))));
  check(entries.some(item => item.path === prefix + 'connector_host.py') &&
    entries.some(item => item.path === prefix + 'runner.py') &&
    entries.some(item => item.path === prefix + 'connector_driver.js'), 'Connector host is not installed on main');
  for (const item of entries) check(item.type === 'blob' && ['100644', '100755'].includes(item.mode) &&
    sha.test(item.sha || '') && !item.path.split('/').some(p => p === '..' || p === '.' || p === ''), 'Unsafe executable source entry');
  const runRoot = options.baseDir.replace(/\/$/, '') + '/lab-connector-' + options.key;
  const checkout = runRoot + '/checkout';
  await run("import json,sys,pathlib,os\na=json.loads(sys.argv[1]);p=pathlib.Path(a['root']);p.mkdir(mode=0o700,exist_ok=False);os.chmod(p,0o700);(p/'checkout'/'lab'/'factory'/'engine').mkdir(parents=True,mode=0o700)\nprint('created')", {root: runRoot});
  // Read independent immutable sources in bounded batches; writes stay sequential.
  for (let start = 0; start < entries.length; start += 8) {
    const batch = entries.slice(start, start + 8);
    const results = await Promise.allSettled(batch.map(item => tools.mcp__codex_apps__github_fetch_file({
      repository_full_name: repo, path: item.path, ref: head, encoding: 'utf-8'
    })));
    for (let i = 0; i < batch.length; i++) {
      check(results[i].status === 'fulfilled', 'Immutable source download failed');
      const item = batch[i], file = structured(results[i].value);
      check(file.sha === item.sha && typeof file.content === 'string' && file.content.length < 8000000,
        'Source metadata mismatch or oversized source');
      const target = checkout + '/' + item.path;
      const pieces = [];
      for (let offset = 0; offset < file.content.length;) {
        let end = Math.min(offset + 8000, file.content.length);
        if (end < file.content.length && /[\uD800-\uDBFF]/.test(file.content[end - 1])) end++;
        pieces.push(file.content.slice(offset, end));
        offset = end;
      }
      if (!pieces.length) pieces.push('');
      for (let index = 0; index < pieces.length; index++) {
        const content = pieces[index];
        await run("import json,sys,pathlib,os\na=json.loads(sys.argv[1]);p=pathlib.Path(a['path']);p.parent.mkdir(parents=True,exist_ok=True);flags=os.O_WRONLY|os.O_CREAT|os.O_EXCL if a['first'] else os.O_WRONLY|os.O_APPEND\nfd=os.open(p,flags,0o600)\nwith os.fdopen(fd,'wb') as out:out.write(a['content'].encode('utf-8'))\nprint('written')",
          {path: target, content, first: index === 0});
      }
    }
  }
  const manifest = Object.fromEntries(entries.map(item => [item.path, item.sha]));
  const verification = JSON.parse(await run("import json,sys,pathlib,hashlib,os\na=json.loads(sys.argv[1]);root=pathlib.Path(a['checkout']);expected=a['manifest']\nfor rel,want in expected.items():\n p=root/rel;assert p.is_file() and not p.is_symlink();raw=p.read_bytes();got=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\\0'+raw).hexdigest();assert got==want,'Executable source hash mismatch'\nactual={p.relative_to(root).as_posix() for p in (root/'lab/factory/engine').rglob('*') if p.is_file()};assert actual==set(expected),'Unexpected executable file'\nprint(json.dumps({'verified_files':len(expected),'verified':True}))",
    {checkout, manifest}));
  check(verification.verified === true, 'Executable source verification failed');
  // Cache only the objects referenced by one exact coordination manifest. This
  // is an optimization; the unchanged host still hydrates and validates state.
  let archiveCacheDir = null, archiveCache = null;
  if (options.prepareArchiveCache !== false) {
    check(manifest[prefix + 'connector_archive.py'], 'Verified archive preparation helper required');
    check(typeof tools.apply_patch === 'function', 'Private archive staging tool required');
    archiveCacheDir = options.baseDir.replace(/\/$/, '') + '/lab-connector-archive-cache';
    const coordination = (await get('git/ref/heads/research/project-coordination')).object?.sha;
    check(sha.test(coordination || ''), 'Immutable coordination head unavailable');
    const fetchExact = async path => {
      const file = structured(await tools.mcp__codex_apps__github_fetch_file({
        repository_full_name: repo, path, ref: coordination, encoding: 'utf-8'
      }));
      check(file.encoding === 'utf-8' && sha.test(file.sha || '') && typeof file.content === 'string',
        'Exact archive file metadata unavailable');
      const selected = {sha: file.sha, encoding: file.encoding, content: file.content};
      if (Object.hasOwn(file, 'size')) selected.size = file.size;
      return selected;
    };
    const stage = async (name, payload) => {
      const path = runRoot + '/' + name;
      await run("import json,sys,pathlib,os,stat\na=json.loads(sys.argv[1]);p=pathlib.Path(a['path']);m=p.parent.lstat();assert stat.S_ISDIR(m.st_mode) and m.st_uid==os.getuid() and stat.S_IMODE(m.st_mode)==0o700 and p.parent.resolve()==p.parent;assert not os.path.lexists(p)\nprint('ready')", {path});
      const serialized = JSON.stringify(payload);
      check(serialized.length < 32000000, 'Archive staging batch exceeds its bound');
      try { await tools.apply_patch('*** Begin Patch\n*** Add File: ' + path + '\n+' + serialized + '\n*** End Patch'); }
      catch (_) { throw new Error('Private archive staging failed'); }
    };
    const archive = async (operation, argument = {}) => {
      const result = await tools.exec_command({
        cmd: ['python3', '-I', '-B', checkout + '/' + prefix + 'connector_archive.py', operation,
          JSON.stringify({run_root: runRoot, cache_dir: archiveCacheDir, ...argument})].map(quote).join(' '),
        yield_time_ms: 10000, max_output_tokens: 6000
      });
      check(result.exit_code === 0 && !result.session_id, 'Archive cache verification did not finish successfully');
      return JSON.parse(result.output);
    };
    await stage('archive-manifest.json', {file: await fetchExact('lab/factory/POOL.json')});
    const plan = await archive('inspect', {stage: 'archive-manifest.json', source_commit: coordination});
    check(Number.isInteger(plan.missing_count) && plan.missing_count >= 0 && plan.missing_count <= 2000,
      'Invalid bounded archive plan');
    let sequence = 0;
    for (let start = 0; start < plan.missing_count; start += 8) {
      const page = await archive('batch', {start});
      check(page.start === start && page.total === plan.missing_count && Array.isArray(page.files) &&
        page.files.length === Math.min(8, plan.missing_count-start), 'Invalid bounded archive plan page');
      const batch = page.files;
      const results = await Promise.allSettled(batch.map(item => fetchExact(item.path)));
      // Stage bounded groups in one private file, not thousands of argv chunks.
      let files = [], size = 0;
      const publish = async () => {
        if (!files.length) return;
        const name = 'archive-batch-' + sequence++ + '.json';
        await stage(name, {files});
        const result = await archive('publish', {stage: name});
        check(result.published === files.length, 'Incomplete archive cache publication');
        files = []; size = 0;
      };
      for (let index = 0; index < batch.length; index++) {
        check(results[index].status === 'fulfilled', 'Immutable archive download failed');
        const item = {path: batch[index].path, file: results[index].value};
        const cost = JSON.stringify(item).length;
        check(cost < 30000000, 'Archive stage object exceeds its bound');
        if (size + cost > 30000000) await publish();
        files.push(item); size += cost;
      }
      await publish();
    }
    archiveCache = await archive('finish');
  }
  const latest = (await get('git/ref/heads/main')).object?.sha;
  check(latest === head, 'Trusted main changed during preparation; prepare a new invocation');
  const result = {key: options.key, checkout, mainCommit: head, rpcDir: runRoot + '/rpc',
    diagnostics: runRoot + '/diagnostics.json', verifiedFiles: verification.verified_files,
    bootstrapBlob: manifest[prefix + 'connector_host.py'], driverBlob: manifest[prefix + 'connector_driver.js'],
    archiveCacheDir, archiveCache};
  store('connector-prepared:' + options.key, result);
  return result;
}

if (typeof module !== 'undefined') module.exports = {prepareConnectorGateway};
