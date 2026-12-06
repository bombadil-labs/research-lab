"""Connector runtime trust, real adapter publication and crash regressions."""
from copy import deepcopy
import base64
import io
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.parse import parse_qs, unquote, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
import connector_host as host
import projector_receipts as projector
import runner
from machine import canonical
from test_segmented_storage import FakeGit, history, inspect, CONTROL
from test_projector_receipts import state as projector_state

MAIN = 'f' * 40
SUCCESS_ONLY_REF_ACK = {'content': [{'type': 'text', 'text': 'Action completed.'}],
                        'structuredContent': {'success': True}, 'isError': False}


def invocation():
    return host.ConnectorInvocation('mbilokonsky', '603525', host.REPOSITORY,
        host.REPOSITORY_ID, MAIN, 'a' * 64, 'connector-test', '2026-12-06T19:00:00Z')


def config():
    return {'enabled': True, 'allowed_github_actors': ['mbilokonsky'],
            'connector_host': {'schema': 'lab-connector-host-v1', 'enabled': True,
                              'allowed_actor_ids': ['603525'],
                              'repository_id': host.REPOSITORY_ID}}


class FakeMCP:
    """Transport model uses the production Git/state codec through runner.API."""
    def __init__(self):
        self.git = FakeGit(history())
        self.calls = []
        self.main = MAIN
        self.fail_receipt_once = False
        self.fail_after_ref_once = False
        self.ref_success_only = False

    def call(self, tool, args):
        self.calls.append((tool, deepcopy(args)))
        op = tool.removeprefix('mcp__codex_apps__github_')
        if op in ('fetch', 'fetch_file'):
            path = (args['url'].split('/repos/' + host.REPOSITORY + '/', 1)[1] if op == 'fetch'
                    else 'contents/' + args['path'] + '?ref=' + args['ref'])
            if path == 'git/ref/heads/main':
                value = {'object': {'sha': self.main}}
            elif path.startswith('git/trees/'):
                ref = path[len('git/trees/'):].split('?', 1)[0]
                tree_sha = self.git.commits[ref]['tree']['sha'] if ref in self.git.commits else ref
                value = {'truncated': False, 'tree': [
                    {'path': name, 'type': 'blob', 'mode': '100644',
                     'sha': host.blob_sha(content.encode()), 'size': len(content.encode())}
                    for name, content in self.git.trees[tree_sha].items()]}
            elif path.startswith('contents/'):
                parsed = urlsplit(path)
                target = unquote(parsed.path[len('contents/'):])
                ref = parse_qs(parsed.query)['ref'][0]
                if ref == MAIN and target == 'lab/factory/CONTROL.json':
                    content = canonical(CONTROL)
                    sha = host.blob_sha(content.encode())
                elif ref == MAIN and target == 'lab/factory/ADMISSION.json':
                    content = canonical(config())
                    sha = host.blob_sha(content.encode())
                elif ref == MAIN and target == 'lab/factory/INBOX.json':
                    content = canonical({'seeds': []})
                    sha = host.blob_sha(content.encode())
                elif ref == MAIN:
                    raise HTTPError('connector', 404, 'missing', {}, None)
                else:
                    content, sha = self.git.read(ref, target)
                if content is None:
                    raise HTTPError('connector', 404, 'missing', {}, None)
                raw = content.encode()
                if op == 'fetch_file':
                    return {'content': [], 'structuredContent': {
                        'content': content if args['encoding'] == 'utf-8' else base64.b64encode(raw).decode(),
                        'sha': sha, 'encoding': args['encoding']}, 'isError': False}
                # Actual generic fetch returns decoded file text, not REST
                # file metadata; only directory/metadata endpoints remain JSON.
                return {'structuredContent': {'title': target, 'content': content,
                                             'display_url': 'https://github.com/' + host.REPOSITORY}}
            else:
                value = self.git.request('GET', path)
            return {'content': json.dumps(value)}
        if op == 'create_tree':
            return self.git.request('POST', 'git/trees',
                {'base_tree': args['base_tree_sha'], 'tree': args['tree_elements']})
        if op == 'create_commit':
            return self.git.request('POST', 'git/commits',
                {'tree': args['tree_sha'], 'parents': [args['parent_sha']],
                 'message': args['message']})
        if op == 'update_ref':
            if args['expected_sha'] != self.git.tip:
                raise HTTPError('connector', 409, 'stale expected ref', {}, None)
            result = self.git.request('PATCH', 'git/refs/heads/' + args['branch_name'],
                                      {'sha': args['sha'], 'force': args['force']})
            if self.fail_after_ref_once:
                self.fail_after_ref_once = False
                raise host.ConnectorError('Transport disconnected after publication')
            if self.ref_success_only:
                return deepcopy(SUCCESS_ONLY_REF_ACK)
            return result
        if op in ('create_file', 'update_file'):
            if self.fail_receipt_once and '/receipts/' in args['path']:
                self.fail_receipt_once = False
                raise host.ConnectorError('Receipt publication unavailable')
            old, sha = self.git.read(args['branch'], args['path'])
            if op == 'create_file' and old is not None:
                raise HTTPError('connector', 422, 'create-only conflict', {}, None)
            if op == 'update_file' and args['sha'] != sha:
                raise HTTPError('connector', 409, 'blob conflict', {}, None)
            parent = self.git.tip
            tree = self.git.request('POST', 'git/trees', {
                'base_tree': self.git.commits[parent]['tree']['sha'],
                'tree': [{'path': args['path'], 'mode': '100644', 'type': 'blob',
                          'content': args['content']}]})
            commit = self.git.request('POST', 'git/commits', {
                'tree': tree['sha'], 'parents': [parent], 'message': args['message']})
            self.git.request('PATCH', 'git/refs/heads/' + args['branch'],
                             {'sha': commit['sha'], 'force': False})
            return {'content': [{'type': 'text', 'text': 'Action completed.'}],
                    'structuredContent': {'commit_sha': commit['sha']}, 'isError': False}
        raise AssertionError((tool, args))


class ConnectorPolicyTests(unittest.TestCase):
    def test_explicit_opt_in_and_actual_account_id_required(self):
        self.assertEqual(invocation().authorize(config()), ('mbilokonsky', 'connector', {}))
        for mutate in (
            lambda c: c.pop('connector_host'),
            lambda c: c['connector_host'].update(enabled=False),
            lambda c: c['connector_host'].update(allowed_actor_ids=['999']),
            lambda c: c.update(allowed_github_actors=['someone-else']),
            lambda c: c['connector_host'].update(repository_id='999'),
        ):
            with self.subTest(mutate=mutate):
                changed = config(); mutate(changed)
                with self.assertRaises(host.ConnectorError):
                    invocation().authorize(changed)

    def test_create_and_update_keep_distinct_contents_preconditions(self):
        body = {'branch': host.COORD, 'message': 'receipt',
                'content': base64.b64encode(b'hello').decode()}
        path = 'contents/lab/factory/receipts/W1/test.json'
        tool, args = host.request_to_tool('PUT', path, body)
        self.assertTrue(tool.endswith('create_file'))
        self.assertNotIn('sha', args)
        tool, args = host.request_to_tool('PUT', path, {**body, 'sha': 'a' * 40})
        self.assertTrue(tool.endswith('update_file'))
        self.assertEqual(args['sha'], 'a' * 40)
        for invalid in ('', None, 'fake'):
            with self.assertRaises(host.ConnectorError):
                host.request_to_tool('PUT', path, {**body, 'sha': invalid})
        with self.assertRaises(host.ConnectorError):
            host.request_to_tool('PUT', 'contents/lab/factory/POOL.json', body)

    def test_mutations_cannot_target_main_force_or_unknown_parent(self):
        body = {'sha': 'a' * 40, 'force': False}
        for path, value, parent in (
            ('git/refs/heads/main', body, 'b' * 40),
            ('git/refs/heads/' + host.COORD, {**body, 'force': True}, 'b' * 40),
            ('git/refs/heads/' + host.COORD, body, None),
        ):
            with self.assertRaises(host.ConnectorError):
                host.request_to_tool('PATCH', path, value, expected_head=parent)
        for path in ('contents/../secrets', 'contents/%2e%2e/file', 'https://evil.test/data'):
            with self.assertRaises(host.ConnectorError):
                host.request_to_tool('GET', path)

    def test_tool_errors_are_operational_and_unknown_success_fails_closed(self):
        with self.assertRaises(HTTPError) as seen:
            host.structured({'error': 'GitHub API error 409: private body'})
        self.assertEqual(seen.exception.code, 409)
        self.assertNotIn('private body', str(seen.exception))
        with self.assertRaises(host.ConnectorError):
            host.structured({'error': 'unknown outcome containing private data'})
        with self.assertRaises(host.ConnectorError):
            host.normalize_result('PATCH', 'git/refs/heads/' + host.COORD,
                                  {'sha': 'a' * 40}, {'message': 'maybe'})


class ActualConnectorShapeTests(unittest.TestCase):
    def test_contents_create_and_replace_read_actual_immutable_bytes_without_write_retry(self):
        target = 'lab/factory/receipts/GATEWAY/exact-content.json'
        commit, prior_blob = 'a' * 40, 'b' * 40
        for replacement in (False, True):
            for outcome in ('exact', 'different-bytes', 'wrong-blob', 'missing',
                            'readback-409', 'readback-transport', 'lost-write-response'):
                with self.subTest(replacement=replacement, outcome=outcome):
                    writes, reads = [], []
                    class ContentsTransport:
                        def call(transport, tool, args):
                            if tool.endswith('_fetch'):
                                self.assertTrue(args['url'].endswith('git/ref/heads/main'))
                                return {'object': {'sha': MAIN}}
                            if tool.endswith(('_create_file', '_update_file')):
                                self.assertEqual(tool.endswith('_update_file'), replacement)
                                self.assertEqual(args.get('sha'), prior_blob if replacement else None)
                                writes.append(args)
                                if outcome == 'lost-write-response':
                                    raise host.ConnectorError('private write outcome lost')
                                return {'content': [{'type': 'text', 'text': 'Action completed.'}],
                                        'structuredContent': {'commit_sha': commit}, 'isError': False}
                            self.assertTrue(tool.endswith('_fetch_file'))
                            self.assertEqual(args, {'repository_full_name': host.REPOSITORY,
                                'path': target, 'ref': commit, 'encoding': 'utf-8'})
                            reads.append(args)
                            if outcome in ('missing', 'readback-409'):
                                raise HTTPError('connector', 404 if outcome == 'missing' else 409,
                                                'private readback error', {}, None)
                            if outcome == 'readback-transport':
                                raise host.ConnectorError('private readback lost')
                            content = '{}\n' if outcome == 'different-bytes' else writes[0]['content']
                            sha = 'c' * 40 if outcome == 'wrong-blob' else host.blob_sha(content.encode())
                            return {'structuredContent': {'content': content, 'encoding': 'utf-8',
                                                         'sha': sha, 'size': len(content.encode())},
                                    'isError': False}
                    api = host.connector_api(runner, ContentsTransport(), invocation())
                    api.invocation_authorized = True
                    if outcome == 'exact':
                        result = api.put(host.COORD, target, {'exact': 'π / 🌱'},
                                         prior_blob if replacement else None)
                        self.assertEqual(result, {'commit': {'sha': commit},
                            'content': {'sha': host.blob_sha(writes[0]['content'].encode())}})
                    else:
                        with self.assertRaises(host.ConnectorError) as seen:
                            api.put(host.COORD, target, {'exact': 'π / 🌱'},
                                    prior_blob if replacement else None)
                        if outcome != 'lost-write-response':
                            self.assertNotIn('private', str(seen.exception))
                    self.assertEqual(len(writes), 1)
                    self.assertEqual(len(reads), 0 if outcome == 'lost-write-response' else 1)

    def test_success_only_ref_ack_requires_exact_observed_head_and_never_retries_write(self):
        target, parent = 'a' * 40, 'b' * 40
        observations = [({'object': {'sha': target}}, True),
                        ({'object': {'sha': 'c' * 40}}, False), ({}, False), (None, False),
                        (HTTPError('connector', 409, 'private readback conflict', {}, None), False),
                        (host.ConnectorError('private readback unavailable'), False)]
        for observed, confirmed in observations:
            with self.subTest(confirmed=confirmed, kind=type(observed).__name__):
                writes, ref_reads = [], []
                class ActualTransport:
                    def call(transport, tool, args):
                        if tool.endswith('_update_ref'):
                            writes.append(args)
                            return deepcopy(SUCCESS_ONLY_REF_ACK)
                        self.assertTrue(tool.endswith('_fetch'))
                        if args['url'].endswith('git/ref/heads/main'):
                            return {'object': {'sha': MAIN}}
                        self.assertTrue(args['url'].endswith('git/ref/heads/' + host.COORD))
                        ref_reads.append(args)
                        if isinstance(observed, Exception):
                            raise observed
                        return observed
                api = host.connector_api(runner, ActualTransport(), invocation())
                api.invocation_authorized = True
                api._created_parents[target] = parent
                if confirmed:
                    self.assertEqual(api.request('PATCH', 'git/refs/heads/' + host.COORD,
                        {'sha': target, 'force': False}), {'object': {'sha': target}})
                else:
                    with self.assertRaises(host.ConnectorError) as seen:
                        api.request('PATCH', 'git/refs/heads/' + host.COORD,
                                    {'sha': target, 'force': False})
                    self.assertNotIn('private', str(seen.exception))
                self.assertEqual(len(writes), 1)
                self.assertEqual(len(ref_reads), 1)
                self.assertEqual(writes[0]['expected_sha'], parent)
                self.assertIs(writes[0]['force'], False)
        with self.assertRaises(host.ConnectorError):
            host.normalize_result('PATCH', 'git/refs/heads/' + host.COORD,
                                  {'sha': target}, SUCCESS_ONLY_REF_ACK)

    def test_actual_outer_error_with_nested_404_is_an_absent_file(self):
        message = 'GitHub API error 404: {"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/contents#get-repository-content","status":"404"}'
        actual = {'content': [{'type': 'text', 'text': message}],
                  'structuredContent': {'error': message, 'error_code': 'NOT_FOUND',
                      'error_data': {'message': 'Not Found',
                          'documentation_url': 'https://docs.github.com/rest/repos/contents#get-repository-content',
                          'status': '404'}}, 'isError': True}
        with self.assertRaises(HTTPError) as seen:
            host.structured(actual)
        self.assertEqual(seen.exception.code, 404)
        self.assertNotIn('documentation_url', str(seen.exception))
        class MissingTransport:
            def call(transport, tool, args):
                self.assertTrue(tool.endswith('_fetch_file'))
                return actual
        api = host.connector_api(runner, MissingTransport(), invocation())
        self.assertEqual(api.read(MAIN, 'lab/factory/receipts/W1/absent.json'), (None, None))
        self.assertEqual(api.request_count, 1)

    def test_actual_nested_409_stays_definitive_without_write_retry(self):
        message = 'GitHub API error 409: {"message":"private conflict detail","status":"409"}'
        actual = {'content': [{'type': 'text', 'text': message}], 'isError': True,
                  'structuredContent': {'structuredContent': {'error': message,
                      'error_code': 'CONFLICT',
                      'error_data': {'message': 'private conflict detail', 'status': '409'}}}}
        writes = []
        class ConflictTransport:
            def call(transport, tool, args):
                if tool.endswith('_fetch'):
                    return {'object': {'sha': MAIN}}
                self.assertTrue(tool.endswith('_update_file'))
                writes.append(args)
                return actual
        api = host.connector_api(runner, ConflictTransport(), invocation())
        api.invocation_authorized = True
        with self.assertRaises(HTTPError) as seen:
            api.put(host.COORD, 'lab/factory/receipts/W1/existing.json', {}, 'a' * 40)
        self.assertEqual(seen.exception.code, 409)
        self.assertEqual(len(writes), 1)
        self.assertNotIn('private conflict detail', str(seen.exception))

    def test_outer_error_cannot_become_inner_success_or_display_text_status(self):
        for inner in ({'sha': 'a' * 40}, {'structuredContent': {'sha': 'a' * 40}}):
            with self.subTest(inner=inner), self.assertRaises(host.ConnectorError) as seen:
                host.structured({'isError': True, 'structuredContent': inner,
                    'content': [{'type': 'text', 'text': 'GitHub API error 404: private display text'}]})
            self.assertNotIn('private display text', str(seen.exception))

    def test_unknown_or_conflicting_nested_errors_remain_unknown(self):
        for inner in (
            {'error': 'private transport failure', 'error_data': {'status': '409'}},
            {'error': 'GitHub API error 200: private malformed status'},
            {'error': 'GitHub API error 409: private conflict', 'error_code': 'NOT_FOUND'},
            {'error': 'GitHub API error 409: private conflict',
             'structuredContent': {'error': 'GitHub API error 404: private absence'}},
        ):
            with self.subTest(inner=inner), self.assertRaises(host.ConnectorError) as seen:
                host.structured({'isError': True, 'structuredContent': inner})
            self.assertNotIn('private', str(seen.exception))

    def test_decoded_fetch_file_wrapper_restores_verified_bytes_not_parsed_document(self):
        # Shape observed from real fetch_file on ADMISSION, December 6. Generic
        # fetch instead returns {title,content,display_url} without a blob SHA.
        text = '{"schema":"lab-admission-config-v3","enabled":true}\n'
        sha = host.blob_sha(text.encode())
        actual = {'content': [{'type': 'text', 'text': 'connector display block'}],
                  'structuredContent': {'content': text, 'encoding': 'utf-8', 'sha': sha,
                                        'display_url': 'https://github.com/bombadil-labs/research-lab',
                                        'display_title': 'ADMISSION.json'}, 'isError': False}
        result = host.normalize_file_result(actual)
        self.assertEqual(base64.b64decode(result['content']), text.encode())
        self.assertEqual(result['sha'], sha)
        self.assertEqual(result['size'], len(text.encode()))
        with self.assertRaises(host.ConnectorError):
            host.normalize_file_result({'structuredContent': {
                'title': 'ADMISSION.json', 'content': text, 'display_url': 'https://github.com/'}})
        changed = deepcopy(actual)
        changed['structuredContent']['content'] += ' '
        with self.assertRaises(host.ConnectorError): host.normalize_file_result(changed)

    def test_directory_reads_stay_generic_and_do_not_become_file_reads(self):
        listing = [{'type': 'dir', 'path': 'lab/factory/proposals/epoch'}]
        class DirectoryTransport:
            def call(transport, tool, args):
                self.assertTrue(tool.endswith('_fetch'))
                return {'structuredContent': {'title': 'directory', 'content': json.dumps(listing)}}
        api = host.connector_api(runner, DirectoryTransport(), invocation())
        self.assertEqual(api.request('GET', 'contents/lab/factory/proposals?ref=' + MAIN), listing)

    def test_json_blob_text_is_never_parsed_as_its_own_metadata(self):
        raw = b'{"sha":"not metadata","content":"the entire JSON is evidence"}\n'
        sha = host.blob_sha(raw)
        actual = {'structuredContent': {'title': 'blob', 'content': raw.decode()}}
        result = host.normalize_result('GET', 'git/blobs/' + sha, None, actual)
        self.assertEqual(base64.b64decode(result['content']), raw)
        with self.assertRaises(host.ConnectorError):
            host.normalize_result('GET', 'git/blobs/' + 'a' * 40, None, actual)

    def test_observed_tree_routes_binary_blob_to_exact_base64_file(self):
        from evidence_wait_host import _raw_blob
        raw = b'%PDF-1.7\n\x00\xff\x80\xfe exact binary source\n'
        sha = host.blob_sha(raw)
        entry = {'type': 'blob', 'mode': '100644', 'path': 'lab/factory/source-cache/hash/source.bin',
                 'sha': sha, 'size': len(raw)}
        calls = []
        class BinaryTransport:
            corrupt = False
            def call(transport, tool, args):
                calls.append((tool, args))
                if tool.endswith('_fetch'):
                    self.assertIn('git/trees/' + MAIN, args['url'])
                    return {'structuredContent': {'content': json.dumps({'tree': [entry], 'truncated': False})}}
                self.assertTrue(tool.endswith('_fetch_file'))
                self.assertEqual(args, {'repository_full_name': host.REPOSITORY,
                    'path': entry['path'], 'ref': MAIN, 'encoding': 'base64'})
                return {'structuredContent': {'content': base64.b64encode(raw + (b'x' if transport.corrupt else b'')).decode(),
                                              'encoding': 'base64', 'sha': sha}}
        transport = BinaryTransport()
        api = host.connector_api(runner, transport, invocation())
        api.request('GET', 'git/trees/' + MAIN + '?recursive=1')
        self.assertEqual(_raw_blob(api, entry, hashlib.sha256(raw).hexdigest()), sha)
        self.assertEqual(len(calls), 2)
        transport.corrupt = True
        with self.assertRaises(host.ConnectorError): _raw_blob(api, entry, hashlib.sha256(raw).hexdigest())


class SourceVerificationTests(unittest.TestCase):
    def checkout(self, root):
        engine = root / host.ENGINE; engine.mkdir(parents=True)
        entries = []
        for name in ('runner.py', 'connector_host.py', 'machine.py'):
            raw = ('# exact ' + name + '\n').encode()
            (engine / name).write_bytes(raw)
            entries.append({'path': host.ENGINE + '/' + name, 'type': 'blob',
                            'mode': '100644', 'sha': host.blob_sha(raw)})
        return engine, {'tree': entries, 'truncated': False}

    def test_exact_all_python_bytes_and_complete_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); engine, tree = self.checkout(root)
            self.assertEqual(len(host.verify_source(root, MAIN, tree)), 64)
            for bad in ({**tree, 'truncated': True}, {'tree': [], 'truncated': False}):
                with self.assertRaises(host.ConnectorError): host.verify_source(root, MAIN, bad)
            (engine / 'machine.py').write_text('# altered\n')
            with self.assertRaises(host.ConnectorError): host.verify_source(root, MAIN, tree)

    def test_extra_shadow_source_symlink_and_bytecode_fail_before_import(self):
        cases = ('shadow.py', 'machine.pyc', 'module.so', '__pycache__/runner.cpython.pyc')
        for extra in cases:
            with self.subTest(extra=extra), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp); engine, tree = self.checkout(root)
                target = engine / extra; target.parent.mkdir(exist_ok=True)
                target.write_bytes(b'not verified')
                with self.assertRaises(host.ConnectorError): host.verify_source(root, MAIN, tree)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); engine, tree = self.checkout(root)
            (engine / 'machine.py').unlink()
            (root / 'elsewhere.py').write_text('# exact machine.py\n')
            (engine / 'machine.py').symlink_to(root / 'elsewhere.py')
            with self.assertRaises(host.ConnectorError): host.verify_source(root, MAIN, tree)

    def test_actual_bootstrap_identity_and_policy_fail_before_gateway_import(self):
        for failure in ('profile-missing', 'profile-account', 'repository-id',
                        'repository-name', 'no-push', 'main-changed', 'disabled'):
            with self.subTest(failure=failure), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp); _, tree = self.checkout(root)
                class BootstrapTransport:
                    def call(transport, tool, args):
                        self.assertIn(tool, ('mcp__codex_apps__github_get_profile',
                                             'mcp__codex_apps__github_fetch',
                                             'mcp__codex_apps__github_fetch_file'))
                        if tool.endswith('get_profile'):
                            return {} if failure == 'profile-missing' else {
                                'nickname': 'mbilokonsky',
                                'id': '999' if failure == 'profile-account' else '603525'}
                        if tool.endswith('fetch_file'):
                            self.assertEqual(args['path'], 'lab/factory/ADMISSION.json')
                            self.assertEqual(args['ref'], MAIN)
                            policy = config()
                            if failure == 'disabled': policy['connector_host']['enabled'] = False
                            content = canonical(policy)
                            return {'structuredContent': {'content': content, 'encoding': 'utf-8',
                                                          'sha': host.blob_sha(content.encode())}}
                        url = args['url']
                        if url.endswith('/' + host.REPOSITORY):
                            value = {'id': 999 if failure == 'repository-id' else int(host.REPOSITORY_ID),
                                'full_name': 'other/repo' if failure == 'repository-name' else host.REPOSITORY,
                                'permissions': {'push': failure != 'no-push'}}
                        elif url.endswith('git/ref/heads/main'):
                            value = {'object': {'sha': 'e' * 40 if failure == 'main-changed' else MAIN}}
                        elif '/git/trees/' in url:
                            value = tree
                        elif 'contents/lab/factory/ADMISSION.json' in url:
                            policy = config()
                            if failure == 'disabled': policy['connector_host']['enabled'] = False
                            raw = canonical(policy).encode()
                            value = {'type': 'file', 'size': len(raw), 'sha': host.blob_sha(raw),
                                     'encoding': 'base64', 'content': base64.b64encode(raw).decode()}
                        else:
                            raise AssertionError(url)
                        return {'content': json.dumps(value)}
                with patch.object(host.importlib, 'import_module') as importer:
                    with self.assertRaises(host.ConnectorError):
                        host.bootstrap(BootstrapTransport(), root, MAIN)
                    importer.assert_not_called()


class ConnectorPublicationTests(unittest.TestCase):
    def setUp(self):
        self.transport = FakeMCP()
        self.api = host.connector_api(runner, self.transport, invocation())
        self.api.invocation_authorized = True

    def command(self, suffix):
        state, _ = self.api.json(host.COORD, runner.POOL)
        return {'schema': 'lab-command-v1', 'id': 'connector-inspect-' + suffix,
                'type': 'inspect', 'expected_revision': state['revision'], 'data': {}}

    def process(self, command):
        return runner.process(self.api, command, 'W1',
            {'commit': 'c' * 40, 'branch': 'research/commands-w1',
             'path': 'lab/factory/commands/' + command['id'] + '.json'}, config())

    def test_production_pack_cas_readback_and_preserved_unrelated_file(self):
        before, sha = self.api.json(host.COORD, runner.POOL)
        next_state, command, receipt = inspect(before, 90)
        parent = self.transport.git.tip
        result = self.api.put(host.COORD, runner.POOL, next_state, sha, 'accept')
        self.assertEqual(self.api.json(host.COORD, runner.POOL)[0], next_state)
        self.assertEqual(self.api.read(self.transport.git.tip, 'lab/other.txt')[0], 'preserve me')
        refs = [args for tool, args in self.transport.calls if tool.endswith('update_ref')]
        self.assertEqual(len(refs), 1)
        self.assertEqual(refs[0]['expected_sha'], parent)
        self.assertIs(refs[0]['force'], False)
        self.assertEqual(result['commit']['sha'], self.transport.git.tip)
        self.assertEqual(next_state['_engine']['receipts'][command['id']], receipt)

    def test_production_atomic_publication_accepts_actual_success_only_ref_ack_after_readback(self):
        self.transport.ref_success_only = True
        before, sha = self.api.json(host.COORD, runner.POOL)
        next_state, command, receipt = inspect(before, 91)
        parent = self.transport.git.tip
        result = self.api.put(host.COORD, runner.POOL, next_state, sha, 'accept actual acknowledgment')
        self.assertEqual(result['commit']['sha'], self.transport.git.tip)
        self.assertEqual(self.api.json(host.COORD, runner.POOL)[0], next_state)
        updates = [(index, args) for index, (tool, args) in enumerate(self.transport.calls)
                   if tool.endswith('_update_ref')]
        self.assertEqual(len(updates), 1)
        index, args = updates[0]
        self.assertEqual(args['expected_sha'], parent)
        self.assertIs(args['force'], False)
        tool, readback = self.transport.calls[index + 1]
        self.assertTrue(tool.endswith('_fetch'))
        self.assertTrue(readback['url'].endswith('git/ref/heads/' + host.COORD))
        self.assertEqual(next_state['_engine']['receipts'][command['id']], receipt)

    def test_production_projector_receipts_receive_observed_blob_identity_for_create_and_update(self):
        state = projector_state()
        control = {'projector_receipt_policy': projector.POLICY}
        first = projector.publish(self.api, state, control)
        self.assertEqual(first, {'checked': 1, 'fast': 0, 'read': 1, 'created': 1})
        command_id, path, expected = next(projector.receipts(state))
        receipt, blob = self.api.json(host.COORD, path)
        self.assertEqual(receipt, expected)
        index, index_blob = self.api.json(host.COORD, projector.INDEX)
        self.assertEqual(index['entries'][command_id]['blob_sha'], blob)
        writes = [(i, tool, args) for i, (tool, args) in enumerate(self.transport.calls)
                  if tool.endswith(('_create_file', '_update_file'))]
        self.assertEqual(len(writes), 2)
        for i, tool, args in writes:
            self.assertTrue(tool.endswith('_create_file'))
            next_tool, observed = self.transport.calls[i + 1]
            self.assertTrue(next_tool.endswith('_fetch_file'))
            self.assertEqual(observed['path'], args['path'])
            self.assertIn(observed['ref'], self.transport.git.commits)
            self.assertNotEqual(observed['ref'], host.COORD)
        # A second accepted projector event creates one receipt and replaces
        # the existing index using its exact previously observed blob SHA.
        new_id = command_id + '-second'
        event = deepcopy(state['_engine']['journal'][0])
        event['id'] = event['command']['id'] = new_id
        record = deepcopy(state['_engine']['receipts'][command_id])
        record['id'] = new_id
        state['_engine']['journal'].append(event)
        state['_engine']['receipts'][new_id] = record
        self.transport.calls.clear()
        second = projector.publish(self.api, state, control)
        self.assertEqual(second, {'checked': 2, 'fast': 1, 'read': 1, 'created': 1})
        writes = [(tool, args) for tool, args in self.transport.calls
                  if tool.endswith(('_create_file', '_update_file'))]
        self.assertEqual(len(writes), 2)
        self.assertTrue(writes[0][0].endswith('_create_file'))
        self.assertTrue(writes[1][0].endswith('_update_file'))
        self.assertEqual(writes[1][1]['path'], projector.INDEX)
        self.assertEqual(writes[1][1]['sha'], index_blob)
        self.transport.calls.clear()
        self.assertEqual(projector.publish(self.api, state, control)['fast'], 2)
        self.assertFalse(any(tool.endswith(('_create_file', '_update_file'))
                             for tool, _ in self.transport.calls))

    def test_concurrent_writer_is_preserved_and_no_forced_retry(self):
        before, sha = self.api.json(host.COORD, runner.POOL)
        self.transport.git.race = True
        with self.assertRaises(HTTPError):
            self.api.put(host.COORD, runner.POOL, before, sha, 'migration')
        self.assertEqual(self.api.json(host.COORD, runner.POOL)[0], before)
        self.assertEqual(self.api.read(self.transport.git.tip, 'lab/concurrent.txt')[0], 'concurrent')
        self.assertEqual(sum(tool.endswith('update_ref') for tool, _ in self.transport.calls), 1)

    def test_unknown_ref_write_keeps_accepted_state_and_same_command_recovers(self):
        command = self.command('unknown-ref')
        original, _ = self.api.json(host.COORD, runner.POOL)
        self.transport.fail_after_ref_once = True
        with self.assertRaises(host.ConnectorError): self.process(command)
        accepted, _ = self.api.json(host.COORD, runner.POOL)
        self.assertEqual(accepted['revision'], original['revision'] + 1)
        self.assertEqual(accepted['_engine']['receipts'][command['id']]['status'], 'accepted')
        receipt_path = 'lab/factory/receipts/W1/' + command['id'] + '.json'
        self.assertIsNone(self.api.json(host.COORD, receipt_path)[0])
        receipt = self.process(command)
        self.assertEqual(receipt['status'], 'accepted')
        self.assertEqual(self.api.json(host.COORD, runner.POOL)[0]['revision'], accepted['revision'])

    def test_receipt_crash_and_duplicate_do_not_repeat_transition(self):
        command = self.command('receipt-crash')
        self.transport.fail_receipt_once = True
        with self.assertRaises(host.ConnectorError): self.process(command)
        accepted, _ = self.api.json(host.COORD, runner.POOL)
        receipt = self.process(command)
        self.assertEqual(receipt['status'], 'accepted')
        self.assertEqual(self.process(command), receipt)
        self.assertEqual(self.api.json(host.COORD, runner.POOL)[0], accepted)

    def test_main_change_or_missing_authorization_stops_visible_writes(self):
        state, sha = self.api.json(host.COORD, runner.POOL)
        self.api.invocation_authorized = False
        with self.assertRaises(host.ConnectorError):
            self.api.put(host.COORD, runner.POOL, state, sha, 'forbidden')
        self.assertFalse(any('create_' in tool or 'update_' in tool for tool, _ in self.transport.calls))
        self.api.invocation_authorized = True
        self.transport.main = 'e' * 40
        with self.assertRaises(host.ConnectorError):
            self.api.put(host.COORD, runner.POOL, state, sha, 'obsolete code')
        self.assertFalse(any(tool.endswith('update_ref') for tool, _ in self.transport.calls))

    def test_main_policy_reads_use_code_pin_and_contents_conflict_is_not_retried(self):
        control, _ = self.api.json('main', 'lab/factory/CONTROL.json')
        self.assertEqual(control, CONTROL)
        self.assertTrue(self.transport.calls[-1][0].endswith('fetch_file'))
        self.assertEqual(self.transport.calls[-1][1]['ref'], MAIN)
        path = 'lab/factory/receipts/W1/new.json'
        self.api.put(host.COORD, path, {'ok': True})
        count = len(self.transport.calls)
        with self.assertRaises(HTTPError): self.api.put(host.COORD, path, {'ok': False})
        self.assertEqual(sum(tool.endswith('create_file') for tool, _ in self.transport.calls[count:]), 1)


class TransportTests(unittest.TestCase):
    def test_json_response_identity_and_unknown_failure(self):
        for text in ('', '{', '{"id":2,"ok":true,"result":{}}\n',
                     '{"id":1,"ok":false,"error":{}}\n'):
            with self.subTest(text=text):
                transport = host.JsonLinesTransport(io.StringIO(text), io.StringIO())
                with self.assertRaises(host.ConnectorError):
                    transport.call('mcp__codex_apps__github_get_profile', {})

    def test_file_transport_keeps_large_payload_out_of_stdout(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp) / 'rpc'
            class ReplySink(io.StringIO):
                def flush(sink):
                    notice = json.loads(sink.getvalue().splitlines()[-1])
                    request = json.loads(Path(notice['request_file']).read_bytes())
                    self.assertEqual(request['arguments']['content'], 'private-' * 200_000)
                    self.assertEqual(notice['bytes'], Path(notice['request_file']).stat().st_size)
                    response = directory / ('response-' + str(notice['id']) + '.json')
                    temporary = response.with_suffix('.tmp')
                    with open(temporary, 'x', opener=lambda p, flags: os.open(p, flags, 0o600)) as out:
                        json.dump({'id': notice['id'], 'ok': True, 'result': {'sha': 'a' * 40}}, out)
                    temporary.replace(response)
            sink = ReplySink()
            transport = host.FileTransport(directory, sink, timeout=0.2)
            result = transport.call('mcp__codex_apps__github_create_file', {'content': 'private-' * 200_000})
            self.assertEqual(result, {'sha': 'a' * 40})
            self.assertLess(len(sink.getvalue()), 500)
            self.assertNotIn('private-', sink.getvalue())


if __name__ == '__main__':
    unittest.main(verbosity=2)
