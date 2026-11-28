"""Fresh Git heads, real large-blob reads, and exact durable receipt recovery."""
import base64
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys
import unittest
from urllib.error import HTTPError
from urllib.parse import parse_qs, unquote, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
from machine import Rejected, apply, digest
from runner import API, COORD, POOL
from state_store import pack
from test_engine import state, cmd, FACT, W1
from test_worker_handoff import Clock
from worker_handoff import resolve_receipt, wait_for_command_receipt

A, B = 'a' * 40, 'b' * 40


def accepted():
    initial = state()
    command = cmd(initial, 'claim', cid='original-claim')
    current, receipt = apply(initial, command, W1, FACT)
    published = {**receipt, 'command_hash': digest(command)}
    return initial, current, command, published


class GitReadAPI(API):
    """Exercise runner.API's actual metadata/blob/JSON path; no network writes."""
    def __init__(self, files, heads=(A,), errors=None):
        self.files = {}
        self.blobs = {}
        self.heads = heads
        self.head_reads = 0
        self.requests = []
        self.errors = errors or {}
        for identity, obj in files.items():
            raw = json.dumps(obj, ensure_ascii=False).encode()
            sha = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
            blob = {'sha': sha, 'size': len(raw), 'encoding': 'base64',
                    'content': base64.b64encode(raw).decode()}
            self.blobs[sha] = blob
            self.files[identity] = {**blob, 'type': 'file'}
            if len(raw) > 1_048_576:
                self.files[identity].update(encoding='none', content='')

    def request(self, method, path, body=None):
        self.requests.append((method, path))
        if method != 'GET':
            raise AssertionError('Receipt acquisition must be read-only')
        if path in self.errors:
            raise self.errors[path]
        if path.startswith('git/ref/heads/'):
            head = self.heads[min(self.head_reads, len(self.heads) - 1)]
            self.head_reads += 1
            return {'object': {'sha': head}}
        if path.startswith('git/blobs/'):
            return deepcopy(self.blobs.get(path.removeprefix('git/blobs/')))
        url = urlsplit(path)
        if not url.path.startswith('contents/'):
            raise AssertionError('Unexpected API read')
        file_path = unquote(url.path.removeprefix('contents/'))
        ref = parse_qs(url.query)['ref'][0]
        return deepcopy(self.files.get((ref, file_path)))

    def hydrate(self, *args):
        raise AssertionError('Receipt lookup must not hydrate all archive history')


class ReceiptResolution(unittest.TestCase):
    def setUp(self):
        self.initial, self.current, self.command, self.receipt = accepted()
        self.path = 'lab/factory/receipts/W1/' + self.command['id'] + '.json'

    def resolve(self, api, command=None):
        return resolve_receipt(api, worker_id='W1', command=command or self.command)

    def wait(self, api, clock):
        return wait_for_command_receipt(api, worker_id='W1', command=self.command,
            pushed_at=0, monotonic=lambda: clock.now, sleep=clock.sleep)

    def archive(self):
        current = deepcopy(self.current)
        for _ in range(17):
            current, _ = apply(current, cmd(current, 'heartbeat'), W1, FACT)
        # A real >1 MiB manifest reproduces empty GitHub Contents responses.
        current['summary'] = 'x' * 1_050_000
        manifest, objects = pack(current)
        seq = manifest['_storage']['receipt_index'][self.command['id']]
        ref = manifest['_storage']['journal_segments'][seq]
        return manifest, objects, ref

    def test_each_check_resolves_fresh_head_and_finds_delayed_receipt(self):
        api = GitReadAPI({(A, POOL): self.initial, (B, self.path): self.receipt}, heads=(A, B))
        clock = Clock()
        outcome = self.wait(api, clock)
        self.assertEqual(outcome['status'], 'accepted')
        self.assertEqual(api.head_reads, 2)
        self.assertEqual([c['coordination_commit'] for c in outcome['checks']], [A, B])
        self.assertEqual([c['source'] for c in outcome['checks']], ['absent', 'standalone'])
        self.assertEqual([c['elapsed_seconds'] for c in outcome['checks']], [30, 120])
        self.assertNotIn('host-token', str(outcome['checks']))
        self.assertLessEqual(max(clock.waits), 60)

    def test_confirmed_absence_cannot_return_pending_before_final_elapsed_check(self):
        api = GitReadAPI({(A, POOL): self.initial})
        clock = Clock()
        outcome = self.wait(api, clock)
        self.assertEqual(outcome['status'], 'pending')
        self.assertIsNone(outcome['receipt'])
        self.assertEqual([c['elapsed_seconds'] for c in outcome['checks']], [30, 120, 300])
        self.assertEqual(api.head_reads, 3)
        self.assertLessEqual(max(clock.waits), 60)

    def test_delayed_caller_preserves_confirmed_push_clock_without_burst_of_old_checks(self):
        for elapsed, expected in ((150, [150, 300]), (450, [450])):
            with self.subTest(elapsed=elapsed):
                clock = Clock()
                clock.now = elapsed
                outcome = self.wait(GitReadAPI({(A, POOL): self.initial}), clock)
                self.assertEqual([c['elapsed_seconds'] for c in outcome['checks']], expected)
                self.assertEqual(outcome['status'], 'pending')

    def test_standalone_receipt_identity_hash_type_and_principal_must_match(self):
        for field, value in (('id', 'other'), ('worker_id', 'W2'), ('command_hash', 'bad'),
                             ('type', 'complete'), ('fingerprint', 'bad'), ('status', 'pending')):
            with self.subTest(field=field):
                receipt = {**self.receipt, field: value}
                with self.assertRaises(Rejected):
                    self.resolve(GitReadAPI({(A, self.path): receipt}))

    def test_rejected_receipt_is_terminal_without_resubmission_or_pool_read(self):
        receipt = {'schema': 'lab-command-receipt-v1', 'id': self.command['id'],
                   'worker_id': 'W1', 'status': 'rejected',
                   'command_hash': digest(self.command), 'reason': 'Stale expected revision'}
        api = GitReadAPI({(A, self.path): receipt})
        outcome = self.wait(api, Clock())
        self.assertEqual(outcome['status'], 'rejected')
        self.assertEqual(len(outcome['checks']), 1)
        self.assertFalse(any(POOL in path for _, path in api.requests))

    def test_missing_standalone_recovers_exact_embedded_tail_receipt(self):
        result = self.resolve(GitReadAPI({(A, POOL): self.current}))
        self.assertEqual(result['source'], 'embedded-tail')
        self.assertEqual(result['receipt']['id'], self.command['id'])

    def test_large_manifest_uses_exact_blob_and_only_targeted_journal_shard(self):
        manifest, objects, ref = self.archive()
        api = GitReadAPI({(A, POOL): manifest, **{(A, p): o for p, o in objects.items()}})
        result = self.resolve(api)
        self.assertEqual(result['source'], 'embedded-archive')
        self.assertEqual(result['receipt']['id'], self.command['id'])
        self.assertTrue(any(path.startswith('git/blobs/') for _, path in api.requests))
        archive_reads = [path for _, path in api.requests if 'contents/lab/factory/storage/' in path]
        self.assertEqual(archive_reads, ['contents/' + ref['path'] + '?ref=' + A])
        self.assertEqual(api.head_reads, 1)

    def test_embedded_journal_mismatch_is_a_blocker_not_absence(self):
        for field, value in (('actor', 'W2'), ('role', 'health'), ('command', {}),
                             ('revision', -1), ('hash', 'bad')):
            with self.subTest(field=field):
                current = deepcopy(self.current)
                current['_engine']['journal'][0][field] = value
                with self.assertRaises(Rejected):
                    self.resolve(GitReadAPI({(A, POOL): current}))
        current = deepcopy(self.current)
        current['_engine']['receipts'][self.command['id']]['fingerprint'] = 'bad'
        with self.assertRaises(Rejected):
            self.resolve(GitReadAPI({(A, POOL): current}))

    def test_malformed_missing_or_corrupt_archive_is_never_pending(self):
        for case in ('index', 'path', 'digest', 'missing', 'metadata', 'tail-overlap'):
            with self.subTest(case=case):
                manifest, objects, ref = self.archive()
                if case == 'index': manifest['_storage']['receipt_index'][self.command['id']] = 99
                if case == 'path': ref['path'] = 'lab/factory/elsewhere.json'
                if case == 'digest': objects[ref['path']]['receipts'][self.command['id']]['status'] = 'rejected'
                if case == 'missing': del objects[ref['path']]
                if case == 'metadata': ref['count'] += 1
                if case == 'tail-overlap': manifest['_engine']['receipts'][self.command['id']] = self.receipt
                api = GitReadAPI({(A, POOL): manifest, **{(A, p): o for p, o in objects.items()}})
                with self.assertRaises(Rejected): self.resolve(api)

    def test_empty_contents_blob_corruption_cannot_be_treated_as_absence(self):
        manifest, objects, _ = self.archive()
        api = GitReadAPI({(A, POOL): manifest, **{(A, p): o for p, o in objects.items()}})
        sha = api.files[(A, POOL)]['sha']
        api.blobs[sha]['content'] = base64.b64encode(b'wrong blob').decode()
        with self.assertRaises(Rejected): self.resolve(api)

    def test_present_invalid_storage_metadata_is_not_a_legacy_empty_history(self):
        for meta in (None, {}, {'schema': 'unknown'}):
            with self.subTest(meta=meta):
                current = {**self.initial, '_storage': meta}
                with self.assertRaises(Rejected):
                    self.resolve(GitReadAPI({(A, POOL): current}))

    def test_read_errors_and_missing_pool_propagate_without_pending_diagnostics(self):
        for status in (403, 429, 503):
            with self.subTest(status=status):
                path = 'contents/' + self.path + '?ref=' + A
                api = GitReadAPI({}, errors={path: HTTPError('https://example.invalid', status,
                                                            'read blocked', None, None)})
                with self.assertRaises(HTTPError): self.wait(api, Clock())
                self.assertFalse(any(POOL in p for _, p in api.requests))
        with self.assertRaises(Rejected): self.resolve(GitReadAPI({}))


if __name__ == '__main__':
    unittest.main()
