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
      cmd: 'python3 -I -c ' + quote(script) + ' ' + quote(JSON.stringify(argument)),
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
      repository_full_name: repo, path: item.path, ref: head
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
  const latest = (await get('git/ref/heads/main')).object?.sha;
  check(latest === head, 'Trusted main changed during preparation; prepare a new invocation');
  const result = {key: options.key, checkout, mainCommit: head, rpcDir: runRoot + '/rpc',
    diagnostics: runRoot + '/diagnostics.json', verifiedFiles: verification.verified_files,
    bootstrapBlob: manifest[prefix + 'connector_host.py'], driverBlob: manifest[prefix + 'connector_driver.js']};
  store('connector-prepared:' + options.key, result);
  return result;
}

if (typeof module !== 'undefined') module.exports = {prepareConnectorGateway};
