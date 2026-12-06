"""Explicit, opt-in GitHub connector host for the unchanged admission gateway.

This stdlib-only bootstrap verifies the checkout before importing runner. Its
JSON-lines transport carries actual MCP tool calls, never simulated Actions
environment variables or a copied access token. Do not print RPC payloads.
"""
from __future__ import annotations

import argparse
import base64
import contextlib
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import importlib
import json
import os
from pathlib import Path
import re
import stat
import sys
import time
from urllib.error import HTTPError
from urllib.parse import parse_qsl, quote, unquote, urlencode, urlsplit
import uuid

REPOSITORY = 'bombadil-labs/research-lab'
REPOSITORY_ID = '1457475334'
COORD = 'research/project-coordination'
ENGINE = 'lab/factory/engine'
SHA = re.compile(r'[0-9a-f]{40}')
MAX_FRAME = 32_000_000
TOOLS = frozenset('mcp__codex_apps__github_' + name for name in (
    'get_profile', 'fetch', 'fetch_file', 'create_tree', 'create_commit', 'update_ref',
    'create_file', 'update_file'))
WRITE_BRANCHES = frozenset((COORD, 'research/factory-work',
                            'research/new-project-review'))


class ConnectorError(RuntimeError):
    """Operational/integrity failure; never a synthetic command rejection."""


def require(condition, message):
    if not condition:
        raise ConnectorError(message)


def blob_sha(raw):
    return hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()


def structured(result):
    """Unwrap actual results without losing an outer wrapper's failure flag."""
    value = result
    failed = False
    statuses = set()
    for _ in range(6):
        require(isinstance(value, dict), 'Invalid connector result')
        if value.get('isError') or value.get('error') or value.get('error_code'):
            failed = True
            message = value.get('error', '')
            match = re.match(r'GitHub API error (\d{3}):', message) if isinstance(message, str) else None
            if match and 400 <= int(match.group(1)) <= 599:
                statuses.add(int(match.group(1)))
            if value.get('error_code') == 'NOT_FOUND':
                statuses.add(404)
        if isinstance(value.get('structuredContent'), dict):
            value = value['structuredContent']
            continue
        # MCP can put isError outside the structured HTTP evidence. Inspect
        # every wrapper before classifying it; display text is never evidence.
        if failed:
            if len(statuses) == 1:
                raise HTTPError('connector', statuses.pop(), 'GitHub connector request failed', {}, None)
            raise ConnectorError('GitHub connector request failed; outcome unverified')
        return value
    raise ConnectorError('Invalid connector wrapper depth')


def fetched(result):
    value = structured(result)
    if (isinstance(value.get('content'), str)
            and not (value.get('type') == 'file' and value.get('encoding') in ('base64', 'none'))):
        try:
            return json.loads(value['content'])
        except (ValueError, TypeError) as exc:
            raise ConnectorError('Invalid JSON GitHub response') from exc
    return value


class JsonLinesTransport:
    """One outstanding request; EOF/unknown write outcomes are not retried."""
    def __init__(self, incoming, outgoing):
        self.incoming = incoming
        self.outgoing = outgoing
        self.sequence = 0

    def call(self, tool, arguments):
        require(tool in TOOLS, 'Unsupported connector tool')
        self.sequence += 1
        request = {'schema': 'lab-connector-rpc-v1', 'id': self.sequence,
                   'tool': tool, 'arguments': arguments}
        encoded = json.dumps(request, separators=(',', ':'))
        require(len(encoded.encode()) < MAX_FRAME, 'Connector request too large')
        self.outgoing.write(encoded + '\n')
        self.outgoing.flush()
        line = self.incoming.readline(MAX_FRAME + 1)
        require(bool(line) and len(line.encode()) < MAX_FRAME and line.endswith('\n'),
                'Connector response unavailable or oversized; outcome unverified')
        try:
            response = json.loads(line)
        except ValueError as exc:
            raise ConnectorError('Malformed connector response; outcome unverified') from exc
        require(isinstance(response, dict) and type(response.get('id')) is int
                and response['id'] == self.sequence, 'Mismatched connector response')
        if response.get('ok') is not True:
            status = (response.get('error') or {}).get('status')
            if type(status) is int and 400 <= status <= 599:
                raise HTTPError('connector', status, 'Connector request failed', {}, None)
            raise ConnectorError('Connector transport failed; outcome unverified')
        return structured(response.get('result'))


class FileTransport:
    """Private spool files prevent tool-output truncation of large Git objects.

    The driver publishes each response with an atomic rename. Stdout contains
    only a small notice; request/response bytes must stay inside tool execution.
    """
    def __init__(self, directory, outgoing, timeout=300):
        original = Path(directory)
        require(not original.is_symlink(), 'RPC directory must not be a symlink')
        original.mkdir(mode=0o700, parents=True, exist_ok=True)
        self.directory = original.resolve()
        require(stat.S_IMODE(self.directory.stat().st_mode) == 0o700
                and self.directory.stat().st_uid == os.getuid()
                and not any(self.directory.iterdir()), 'RPC directory must be private and empty')
        self.outgoing = outgoing
        self.timeout = timeout
        self.sequence = 0

    def call(self, tool, arguments):
        require(tool in TOOLS, 'Unsupported connector tool')
        self.sequence += 1
        request = {'schema': 'lab-connector-rpc-v1', 'id': self.sequence,
                   'tool': tool, 'arguments': arguments}
        raw = json.dumps(request, separators=(',', ':')).encode()
        require(len(raw) < MAX_FRAME, 'Connector request too large')
        path = self.directory / ('request-' + str(self.sequence) + '.json')
        with open(path, 'xb', opener=lambda p, flags: os.open(p, flags, 0o600)) as stream:
            stream.write(raw)
        notice = {'schema': 'lab-connector-rpc-notice-v1', 'id': self.sequence,
                  'request_file': str(path), 'bytes': len(raw),
                  'sha256': hashlib.sha256(raw).hexdigest()}
        self.outgoing.write(json.dumps(notice) + '\n')
        self.outgoing.flush()
        response_path = self.directory / ('response-' + str(self.sequence) + '.json')
        deadline = time.monotonic() + self.timeout
        while not response_path.exists():
            require(time.monotonic() < deadline,
                    'Connector response timed out; outcome unverified')
            time.sleep(0.05)
        metadata = response_path.lstat()
        require(stat.S_ISREG(metadata.st_mode) and stat.S_IMODE(metadata.st_mode) & 0o077 == 0
                and metadata.st_uid == os.getuid() and metadata.st_size < MAX_FRAME,
                'Connector response file is not private regular bounded data')
        try:
            response = json.loads(response_path.read_bytes())
        except (ValueError, UnicodeError) as exc:
            raise ConnectorError('Malformed connector response; outcome unverified') from exc
        require(isinstance(response, dict) and type(response.get('id')) is int
                and response['id'] == self.sequence, 'Mismatched connector response')
        if response.get('ok') is not True:
            status = (response.get('error') or {}).get('status')
            if type(status) is int and 400 <= status <= 599:
                raise HTTPError('connector', status, 'Connector request failed', {}, None)
            raise ConnectorError('Connector transport failed; outcome unverified')
        return structured(response.get('result'))


def _safe_path(path):
    require(isinstance(path, str) and path and not path.startswith('/')
            and '\\' not in path and '#' not in path and '://' not in path,
            'Invalid repository-relative API path')
    decoded = unquote(path.split('?', 1)[0])
    require(not any(part in ('.', '..', '') for part in decoded.split('/')),
            'Invalid API path traversal')


def request_to_tool(method, path, body=None, *, expected_head=None, file_read=False):
    """Allowlisted, lossless mapping of the existing runner's REST operations."""
    _safe_path(path)
    prefix = 'mcp__codex_apps__github_'
    repo = {'repository_full_name': REPOSITORY}
    if method == 'GET':
        require(body is None and path.startswith(('contents/', 'git/ref/heads/',
                'git/trees/', 'git/commits/', 'git/blobs/', 'compare/')),
                'Unsupported connector read')
        if file_read:
            parsed = urlsplit(path)
            query = parse_qsl(parsed.query, keep_blank_values=True)
            require(parsed.path.startswith('contents/') and len(query) == 1
                    and query[0][0] == 'ref' and bool(query[0][1]),
                    'Exact file read requires one explicit ref')
            return prefix + 'fetch_file', {**repo,
                'path': unquote(parsed.path[len('contents/'):]),
                'ref': query[0][1], 'encoding': 'utf-8'}
        return prefix + 'fetch', {'url': 'https://api.github.com/repos/' + REPOSITORY + '/' + path}
    require(isinstance(body, dict), 'Missing mutation body')
    if method == 'POST' and path == 'git/trees':
        require(set(body) == {'base_tree', 'tree'} and SHA.fullmatch(body.get('base_tree', ''))
                and isinstance(body['tree'], list), 'Invalid tree request')
        return prefix + 'create_tree', {**repo, 'base_tree_sha': body['base_tree'],
                                       'tree_elements': body['tree']}
    if method == 'POST' and path == 'git/commits':
        require(set(body) == {'message', 'tree', 'parents'} and isinstance(body['message'], str)
                and SHA.fullmatch(body.get('tree', '')) and isinstance(body['parents'], list)
                and len(body['parents']) == 1 and SHA.fullmatch(body['parents'][0]),
                'Invalid single-parent commit request')
        return prefix + 'create_commit', {**repo, 'message': body['message'],
                 'tree_sha': body['tree'], 'parent_sha': body['parents'][0]}
    if method == 'PATCH' and path.startswith('git/refs/heads/'):
        branch = unquote(path[len('git/refs/heads/'):])
        require(branch == COORD and set(body) == {'sha', 'force'}
                and body.get('force') is False and SHA.fullmatch(body.get('sha', ''))
                and isinstance(expected_head, str) and SHA.fullmatch(expected_head),
                'Canonical publication requires a known single parent and nonforced CAS')
        return prefix + 'update_ref', {**repo, 'branch_name': branch, 'sha': body['sha'],
                                      'expected_sha': expected_head, 'force': False}
    if method == 'PUT' and path.startswith('contents/'):
        target = unquote(path[len('contents/'):])
        require('?' not in target and body.get('branch') in WRITE_BRANCHES
                and target.startswith(('lab/factory/', 'lab/projects/', 'lab/reviews/'))
                and target != 'lab/factory/POOL.json' and isinstance(body.get('message'), str)
                and set(body) <= {'branch', 'message', 'content', 'sha'},
                'Unsupported contents mutation')
        try:
            content = base64.b64decode(body['content'], validate=True).decode('utf-8')
        except (KeyError, ValueError, UnicodeError) as exc:
            raise ConnectorError('Invalid contents encoding') from exc
        args = {**repo, 'branch': body['branch'], 'path': target,
                'content': content, 'message': body['message']}
        if 'sha' in body:
            require(isinstance(body['sha'], str) and SHA.fullmatch(body['sha']),
                    'Contents replacement requires exact blob SHA')
            return prefix + 'update_file', {**args, 'sha': body['sha']}
        return prefix + 'create_file', args
    raise ConnectorError('Unsupported connector mutation')


def normalize_file_result(result):
    """Recover REST file metadata only from exact returned bytes and actual SHA.

    github_fetch unwraps file content. The purpose-built fetch_file tool keeps
    the Git blob SHA, so full-file callers use it instead of the generic tool.
    """
    value = structured(result)
    require(isinstance(value.get('content'), str) and isinstance(value.get('sha'), str)
            and SHA.fullmatch(value['sha']) and value.get('encoding') in ('utf-8', 'base64'),
            'Exact file bytes and Git blob identity are unavailable')
    try:
        raw = (value['content'].encode('utf-8') if value['encoding'] == 'utf-8'
               else base64.b64decode(''.join(value['content'].split()), validate=True))
    except (ValueError, UnicodeError) as exc:
        raise ConnectorError('File byte encoding is invalid') from exc
    require(len(raw) < 10_000_001 and blob_sha(raw) == value['sha'],
            'Returned file bytes do not match the actual Git blob SHA')
    if value.get('size') is not None:
        require(type(value['size']) is int and value['size'] == len(raw),
                'Returned file size differs from verified bytes')
    return {'type': 'file', 'sha': value['sha'], 'size': len(raw),
            'encoding': 'base64', 'content': base64.b64encode(raw).decode()}


def normalize_blob_result(path, result):
    """Generic blob reads can be decoded text; exact SHA proves byte fidelity."""
    expected = path[len('git/blobs/'):]
    require(SHA.fullmatch(expected), 'Exact blob read requires an immutable SHA')
    value = structured(result)
    if value.get('encoding') == 'base64' and value.get('sha') == expected:
        try:
            raw = base64.b64decode(''.join(value['content'].split()), validate=True)
        except (KeyError, ValueError, TypeError) as exc:
            raise ConnectorError('Blob byte encoding is invalid') from exc
    else:
        require(isinstance(value.get('content'), str), 'Exact raw blob content is unavailable')
        try:
            raw = value['content'].encode('utf-8')
        except UnicodeError as exc:
            raise ConnectorError('Blob text does not preserve exact bytes') from exc
    require(len(raw) <= 10_000_000 and blob_sha(raw) == expected,
            'Decoded blob does not match the requested Git object')
    return {'sha': expected, 'size': len(raw), 'encoding': 'base64',
            'content': base64.b64encode(raw).decode()}


def normalize_result(method, path, body, result, *, file_read=False, read_ref=None, read_file=None):
    if method == 'GET' and file_read:
        return normalize_file_result(result)
    if method == 'GET' and path.startswith('git/blobs/'):
        return normalize_blob_result(path, result)
    value = fetched(result) if method == 'GET' else structured(result)
    if method == 'GET':
        return value
    if method == 'POST':
        require(isinstance(value, dict) and SHA.fullmatch(value.get('sha', '')),
                'Git object creation was not confirmed')
        return value
    if method == 'PATCH':
        returned = value.get('object', {}).get('sha') or value.get('sha')
        if returned is None:
            # The actual connector may acknowledge a ref update with only
            # {success: true}. Observe the ref; never substitute the requested
            # SHA or replay a write whose readback is uncertain.
            require(value.get('success') is True and callable(read_ref)
                    and path.startswith('git/refs/heads/'),
                    'Ref publication was not confirmed; outcome unverified')
            try:
                observed = read_ref('git/ref/heads/' + path[len('git/refs/heads/'):])
            except Exception as exc:
                # A readback HTTP conflict is not evidence that the preceding
                # write failed. Keep it out of the caller's CAS retry path.
                raise ConnectorError('Ref publication readback unavailable; outcome unverified') from exc
            returned = (observed.get('object', {}).get('sha')
                        if isinstance(observed, dict) else None)
        require(returned == body['sha'], 'Ref publication was not confirmed; outcome unverified')
        return {'object': {'sha': returned}}
    commit = value.get('commit', {}).get('sha') or value.get('commit_sha') or value.get('sha')
    require(isinstance(commit, str) and SHA.fullmatch(commit),
            'Contents publication was not confirmed; outcome unverified')
    require(method == 'PUT' and path.startswith('contents/') and callable(read_file),
            'Contents publication readback unavailable; outcome unverified')
    try:
        # Contents tools acknowledge the commit, not the new blob identity.
        # Read the exact immutable file through the existing byte/SHA validator
        # before exposing content.sha to projector receipts and other callers.
        target = unquote(path[len('contents/'):])
        text, observed_sha = read_file(commit, target)
        require(isinstance(text, str) and isinstance(observed_sha, str)
                and SHA.fullmatch(observed_sha), 'Contents readback is missing')
        observed = text.encode('utf-8')
        expected = base64.b64decode(body['content'], validate=True)
        require(observed == expected and blob_sha(observed) == observed_sha,
                'Contents readback differs from the requested exact bytes')
    except Exception as exc:
        # Even a readback HTTP409/404 cannot classify an acknowledged write as
        # uncommitted or enter the caller's optimistic write-retry path.
        raise ConnectorError('Contents publication readback unverified; outcome unknown') from exc
    return {'commit': {'sha': commit}, 'content': {'sha': observed_sha}}


@dataclass(frozen=True)
class ConnectorInvocation:
    actor: str
    actor_id: str
    repository: str
    repository_id: str
    trusted_main_commit: str
    source_manifest_sha256: str
    invocation_id: str
    started_at: str

    def authorize(self, config):
        policy = config.get('connector_host') or {}
        require(policy.get('schema') == 'lab-connector-host-v1'
                and policy.get('enabled') is True, 'Connector host is not enabled')
        require(self.actor in config.get('allowed_github_actors', [])
                and self.actor_id in policy.get('allowed_actor_ids', []),
                'Connector account is not authorized')
        require(self.repository == REPOSITORY and self.repository_id == REPOSITORY_ID
                and policy.get('repository_id') == REPOSITORY_ID,
                'Connector repository identity mismatch')
        require(SHA.fullmatch(self.trusted_main_commit)
                and re.fullmatch(r'[0-9a-f]{64}', self.source_manifest_sha256),
                'Trusted source identity missing')
        return self.actor, 'connector', {}

    def provenance(self):
        return {'execution_kind': 'connector', 'runtime': 'github-mcp-connector-v1',
                'actor': self.actor, 'actor_id': self.actor_id,
                'repository': self.repository, 'repository_id': self.repository_id,
                'trusted_main_commit': self.trusted_main_commit,
                'source_manifest_sha256': self.source_manifest_sha256,
                'invocation_id': self.invocation_id, 'invocation_at': self.started_at}


def verify_source(checkout, commit, tree):
    require(isinstance(commit, str) and SHA.fullmatch(commit), 'Exact trusted main commit required')
    root = Path(checkout).resolve()
    engine = root / ENGINE
    require(engine.is_dir() and not engine.is_symlink(), 'Verified engine directory missing')
    require(isinstance(tree, dict) and tree.get('truncated') is False
            and isinstance(tree.get('tree'), list), 'Complete source tree required')
    entries = {item['path']: item for item in tree['tree']
               if isinstance(item, dict) and isinstance(item.get('path'), str)
               and item['path'].startswith(ENGINE + '/') and item['path'].endswith('.py')}
    require(ENGINE + '/runner.py' in entries and ENGINE + '/connector_host.py' in entries,
            'Trusted source is missing the connector host')
    for path in engine.rglob('*'):
        require(not path.is_symlink(), 'Symlinked executable search path is not trusted')
        require(path.suffix not in ('.pyc', '.pyo', '.so', '.pyd', '.dll'),
                'Compiled or cached executable files require a clean checkout')
    local = {file.relative_to(root).as_posix() for file in engine.rglob('*.py')}
    require(local == set(entries), 'Untracked or missing engine Python source')
    manifest = {}
    for relative, item in sorted(entries.items()):
        require(item.get('type') == 'blob' and item.get('mode') in ('100644', '100755')
                and SHA.fullmatch(item.get('sha', '')), 'Invalid executable source entry')
        path = root / relative
        require(not any(parent.is_symlink() for parent in [path, *path.parents]
                        if parent != root.parent) and path.resolve().is_relative_to(engine),
                'Symlinked or escaped source is not trusted')
        raw = path.read_bytes()
        require(len(raw) < 8_000_000 and blob_sha(raw) == item['sha'],
                'Local executable bytes differ from trusted main')
        manifest[relative] = item['sha']
    return hashlib.sha256(json.dumps(manifest, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def read_pinned_json(transport, commit, path):
    """Verify small trusted configuration before importing any gateway module."""
    api_path = 'contents/' + quote(path, safe='/') + '?ref=' + commit
    tool, args = request_to_tool('GET', api_path, file_read=True)
    metadata = normalize_file_result(transport.call(tool, args))
    require(isinstance(metadata, dict) and metadata.get('type') == 'file'
            and isinstance(metadata.get('sha'), str) and SHA.fullmatch(metadata['sha'])
            and type(metadata.get('size')) is int and 0 <= metadata['size'] < 2_000_000,
            'Trusted configuration metadata is invalid')
    source = metadata
    if metadata.get('encoding') != 'base64' or (metadata['size'] and not metadata.get('content')):
        tool, args = request_to_tool('GET', 'git/blobs/' + metadata['sha'])
        source = fetched(transport.call(tool, args))
        require(source.get('sha') == metadata['sha'] and source.get('size') == metadata['size'],
                'Trusted configuration blob identity differs')
    try:
        raw = base64.b64decode(''.join(source['content'].split()), validate=True)
        require(source.get('encoding') == 'base64' and len(raw) == metadata['size']
                and blob_sha(raw) == metadata['sha'], 'Trusted configuration bytes differ')
        result = json.loads(raw)
    except (KeyError, ValueError, UnicodeError) as exc:
        raise ConnectorError('Trusted configuration encoding is invalid') from exc
    require(isinstance(result, dict), 'Trusted configuration must be an object')
    return result


def bootstrap(transport, checkout, commit):
    """Real connector calls establish identity; caller JSON cannot supply it."""
    profile = structured(transport.call('mcp__codex_apps__github_get_profile', {}))
    metadata = fetched(transport.call('mcp__codex_apps__github_fetch',
        {'url': 'https://api.github.com/repos/' + REPOSITORY}))
    actor = profile.get('nickname') or profile.get('login')
    actor_id = profile.get('id')
    require(isinstance(actor, str) and re.fullmatch(r'[A-Za-z0-9-]+', actor)
            and type(actor_id) in (str, int) and str(actor_id).isdigit(),
            'Authenticated connector profile is unavailable')
    require(str(metadata.get('id')) == REPOSITORY_ID and metadata.get('full_name') == REPOSITORY
            and metadata.get('permissions', {}).get('push') is True,
            'Authenticated repository write access is unavailable')
    tool, args = request_to_tool('GET', 'git/ref/heads/main')
    head = fetched(transport.call(tool, args))
    require(head.get('object', {}).get('sha') == commit, 'Trusted main changed before bootstrap')
    tool, args = request_to_tool('GET', 'git/trees/' + commit + '?recursive=1')
    tree = fetched(transport.call(tool, args))
    manifest = verify_source(checkout, commit, tree)
    started = datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')
    invocation = ConnectorInvocation(actor, str(actor_id), REPOSITORY, REPOSITORY_ID,
        commit, manifest, 'connector-' + uuid.uuid4().hex, started)
    config = read_pinned_json(transport, commit, 'lab/factory/ADMISSION.json')
    invocation.authorize(config)
    engine = (Path(checkout).resolve() / ENGINE)
    # Invoke this file with Python -I. Only verified engine code is added.
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(engine))
    runner = importlib.import_module('runner')
    require(Path(runner.__file__).resolve().parent == engine, 'Runner import source mismatch')
    api = connector_api(runner, transport, invocation)
    return runner, api, invocation


def connector_api(runner, transport, invocation):
    class ConnectorAPI(runner.API):
        def __init__(self):
            super().__init__(None, repository=REPOSITORY)
            self.actor = invocation.actor
            self._created_parents = {}
            self._file_read_depth = 0
            self._blob_locations = {}

        def read(self, ref, path):
            # Preserve the production API.read byte/size/hash/cache validators.
            # Only its file request uses fetch_file; namespace/directory reads
            # elsewhere in the host retain generic fetch semantics.
            self._file_read_depth += 1
            try:
                return super().read(ref, path)
            finally:
                self._file_read_depth -= 1

        def _current_main(self):
            tool, args = request_to_tool('GET', 'git/ref/heads/main')
            self.request_count += 1
            result = fetched(transport.call(tool, args))
            require(result.get('object', {}).get('sha') == invocation.trusted_main_commit,
                    'Trusted main changed; start a newly verified invocation')
            return result

        def request(self, method, path, body=None):
            require(self.request_count < 10_000, 'Connector invocation request bound reached')
            if method != 'GET':
                require(self.invocation_authorized, 'Connector write before invocation authorization')
            if method == 'GET' and path == 'git/ref/heads/main':
                return self._current_main()
            if method == 'GET':
                parts = urlsplit(path)
                pairs = [(key, invocation.trusted_main_commit if key == 'ref' and value == 'main' else value)
                         for key, value in parse_qsl(parts.query, keep_blank_values=True)]
                path = parts.path + (('?' + urlencode(pairs, quote_via=quote)) if pairs else '')
                if path.startswith('compare/') and path.endswith('...main'):
                    path = path[:-4] + invocation.trusted_main_commit
            if method in ('PATCH', 'PUT'):
                self._current_main()
            parent = self._created_parents.get((body or {}).get('sha')) if method == 'PATCH' else None
            file_read = method == 'GET' and path.startswith('contents/') and self._file_read_depth > 0
            blob_sha_requested = path[len('git/blobs/'):] if method == 'GET' and path.startswith('git/blobs/') else None
            location = self._blob_locations.get(blob_sha_requested)
            if location:
                # Binary cache validation already observes the exact immutable
                # source tree. Fetch that file as bytes instead of asking a
                # generic text-oriented tool to represent a binary blob.
                tool = 'mcp__codex_apps__github_fetch_file'
                args = {'repository_full_name': REPOSITORY, 'path': location['path'],
                        'ref': location['ref'], 'encoding': 'base64'}
            else:
                tool, args = request_to_tool(method, path, body, expected_head=parent, file_read=file_read)
            for attempt in range(3):
                self.request_count += 1
                try:
                    result = transport.call(tool, args)
                    if location:
                        value = normalize_file_result(result)
                        require(value['sha'] == blob_sha_requested and value['size'] == location['size'],
                                'Observed immutable blob path returned different bytes')
                    else:
                        value = normalize_result(method, path, body, result, file_read=file_read,
                            read_ref=lambda ref: self.request('GET', ref), read_file=self.read)
                    if method == 'POST' and path == 'git/commits':
                        self._created_parents[value['sha']] = body['parents'][0]
                    if method == 'GET' and path.startswith('git/trees/'):
                        ref = path[len('git/trees/'):].split('?', 1)[0]
                        if (SHA.fullmatch(ref) and isinstance(value, dict)
                                and value.get('truncated') is False and isinstance(value.get('tree'), list)):
                            for item in value['tree']:
                                if (isinstance(item, dict) and item.get('type') == 'blob'
                                        and item.get('mode') == '100644' and isinstance(item.get('sha'), str)
                                        and SHA.fullmatch(item['sha']) and isinstance(item.get('path'), str)
                                        and type(item.get('size')) is int and 0 <= item['size'] <= 10_000_000):
                                    self._blob_locations[item['sha']] = {
                                        'ref': ref, 'path': item['path'], 'size': item['size']}
                    return value
                except HTTPError as error:
                    if method == 'GET' and error.code == 404:
                        return None
                    delay = runner.read_retry_delay(error, attempt)
                    if method != 'GET' or delay is None or attempt == 2:
                        raise
                    self.read_retries += 1
                    time.sleep(delay)
    return ConnectorAPI()


def run_cli(argv=None):
    require(sys.flags.isolated, 'Connector host must start with Python -I')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checkout', required=True)
    parser.add_argument('--main-commit', required=True)
    parser.add_argument('--diagnostics', required=True)
    parser.add_argument('--rpc-dir', required=True)
    args = parser.parse_args(argv)
    transport = FileTransport(args.rpc_dir, sys.stdout)
    api = diagnostics = invocation = runner = None
    status = 'failed'
    try:
        runner, api, invocation = bootstrap(transport, args.checkout, args.main_commit)
        diagnostics = runner.Diagnostics(args.diagnostics)
        diagnostics.data.update(invocation.provenance(), event='connector',
                                run_id='', run_attempt='')
        diagnostics.save()
        # Existing runner output includes command bodies/leases. Do not expose
        # it on the RPC channel or save it as a public diagnostic.
        with open(os.devnull, 'w') as sink, contextlib.redirect_stdout(sink):
            runner.main(api, diagnostics, invocation=invocation)
        status = 'degraded' if diagnostics.data['failures'] else 'success'
    except Exception as error:
        if diagnostics is not None:
            diagnostics.fail(error)
    if diagnostics is not None:
        diagnostics.finish(api, status)
        if api is not None and api.invocation_authorized:
            try:
                path = 'lab/factory/diagnostics/connector/' + invocation.invocation_id + '.json'
                previous, sha = api.json(COORD, path)
                if previous != diagnostics.data:
                    api.put(COORD, path, diagnostics.data, sha,
                            'lab: record authenticated connector gateway diagnostic')
            except Exception as error:
                diagnostics.data['diagnostic_publication_failure'] = runner.safe_failure(error)
                diagnostics.save()
    transport.outgoing.write(json.dumps({'schema': 'lab-connector-completion-v1',
        'status': status, 'invocation_id': invocation.invocation_id if invocation else None,
        'requests': api.request_count if api else 0}) + '\n')
    transport.outgoing.flush()
    return 0 if status == 'success' else 1


if __name__ == '__main__':
    raise SystemExit(run_cli())
