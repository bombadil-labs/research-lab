"""Discovery integration: truthful receipts, isolation, and immutable ideation context."""
from copy import deepcopy
import json
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

from test_discovery import candidate, scan, NOW
from test_standing_questions import API as StandingAPI, POLICY as StandingPolicy, admitted, proposal
from test_engine import exhausted, CONTROL, FACT, W1, cmd
from machine import Rejected, apply, task, digest
from runner import API as RealAPI
from discovery import candidate_id, backlog_digest
from discovery_host import (POLICY_PATH, BACKLOG_PATH, RECEIPT_PREFIX, SCAN_PREFIX,
                            SCOUT_BRANCH, COORD, run, capture_context, verify_proposal_discoveries)
from standing_questions import verify_proposal, capture_context as capture_standing

MAIN = '1' * 40
SCOUT = '2' * 40
COORD_COMMIT = '3' * 40
POLICY = json.loads((Path(__file__).resolve().parents[1] / 'DISCOVERY.json').read_text())
ENABLED = {'enabled': True}


class API:
    def __init__(self, documents=None):
        self.documents = {(MAIN, POLICY_PATH): deepcopy(POLICY)}
        self.documents.update(deepcopy(documents or {}))
        self.scans = {}
        self.writes = []
        self.crash_receipt = False
        self.bad_readback = False
        self.has_scout = True

    def head(self, branch):
        return {'main': MAIN, SCOUT_BRANCH: SCOUT, COORD: COORD_COMMIT}[branch]

    def add_scan(self, document):
        self.scans[SCAN_PREFIX + document['id'] + '.json'] = json.dumps(document)

    def read(self, ref, path):
        if ref == SCOUT and path in self.scans:
            raw = self.scans[path]
            return raw, RealAPI.blob_sha(raw)
        document, sha = self.json(ref, path)
        return (None, None) if document is None else (json.dumps(document), sha)

    def json(self, ref, path):
        document = deepcopy(self.documents.get((ref, path)))
        if document is None:
            return None, None
        return document, RealAPI.blob_sha(json.dumps(document))

    def request(self, method, path, body=None):
        if path.startswith('git/ref/heads/'):
            return {'object': {'sha': SCOUT}} if self.has_scout else None
        if path == 'git/trees/' + SCOUT + '?recursive=1':
            return {'truncated': False, 'tree': [
                {'type': 'blob', 'mode': '100644', 'path': p, 'sha': RealAPI.blob_sha(text)}
                for p, text in self.scans.items()]}
        if path == 'git/trees/' + COORD_COMMIT + '?recursive=1':
            return {'truncated': False, 'tree': [
                {'type': 'blob', 'mode': '100644', 'path': p,
                 'sha': RealAPI.blob_sha(json.dumps(doc, indent=2) + '\n')}
                for (ref, p), doc in self.documents.items() if ref == COORD]}
        raise AssertionError((method, path, body))

    def put(self, branch, path, document, sha=None, message=''):
        if self.crash_receipt and path.startswith(RECEIPT_PREFIX):
            self.crash_receipt = False
            raise RuntimeError('Injected failure after durable backlog publication')
        self.writes.append((branch, path, deepcopy(document)))
        commit = format(len(self.writes) + 100, '040x')
        self.documents[(branch, path)] = deepcopy(document)
        self.documents[(COORD_COMMIT, path)] = deepcopy(document)
        self.documents[(commit, path)] = {} if self.bad_readback else deepcopy(document)
        return {'commit': {'sha': commit}}


def state(mode='running'):
    return {'_engine': {'mode': mode}, 'tasks': [], 'questions': [], 'workers': {}}


class DiscoveryHost(TestCase):
    def test_scan_ingestion_is_separate_from_pool_and_graph(self):
        api = API(); doc = scan(); api.add_scan(doc)
        original = state(); saved = deepcopy(original)
        response = run(api, original, ENABLED, ENABLED, NOW)
        self.assertEqual(response['processed'], 1)
        self.assertEqual(original, saved)
        self.assertEqual({path for _, path, _ in api.writes},
                         {BACKLOG_PATH, RECEIPT_PREFIX + doc['id'] + '.json'})
        self.assertEqual({branch for branch, _, _ in api.writes}, {COORD})
        backlog, _ = api.json(COORD, BACKLOG_PATH)
        self.assertEqual(backlog['latest_successful_scan'], doc['id'])
        self.assertEqual(backlog['digest'], backlog_digest(backlog))
        self.assertEqual(backlog['ranking'][0]['readiness'], 'ready-to-scope')

    def test_repeated_scan_and_unrelated_main_change_do_not_republish(self):
        api = API(); api.add_scan(scan())
        run(api, state(), ENABLED, ENABLED, NOW)
        writes = deepcopy(api.writes)
        response = run(api, state(), ENABLED, ENABLED, NOW)
        self.assertEqual(response['processed'], 0)
        self.assertEqual(api.writes, writes)

    def test_invalid_scan_is_rejected_once_and_valid_sibling_survives(self):
        api = API(); invalid = scan('SCOUT-a'); invalid['candidates'][0]['approved'] = True
        valid = scan('SCOUT-b'); api.add_scan(invalid); api.add_scan(valid)
        response = run(api, state(), ENABLED, ENABLED, NOW)
        backlog, _ = api.json(COORD, BACKLOG_PATH)
        self.assertEqual(response['processed'], 2)
        self.assertEqual(backlog['receipts']['SCOUT-a']['status'], 'rejected')
        self.assertEqual(backlog['receipts']['SCOUT-b']['status'], 'accepted')
        self.assertEqual(len(backlog['items']), 1)
        self.assertEqual(run(api, state(), ENABLED, ENABLED, NOW)['processed'], 0)

    def test_changed_consumed_blob_is_not_a_new_observation(self):
        api = API(); doc = scan(); api.add_scan(doc)
        run(api, state(), ENABLED, ENABLED, NOW)
        old, _ = api.json(COORD, BACKLOG_PATH)
        doc['candidates'][0]['source_claim'] += ' Rewritten.'; api.add_scan(doc)
        with self.assertRaisesRegex(Rejected, 'consumed discovery scan was modified'):
            run(api, state(), ENABLED, ENABLED, NOW)
        self.assertEqual(api.json(COORD, BACKLOG_PATH)[0], old)

    def test_corrupt_backlog_is_never_rehashed_as_valid(self):
        api = API(); api.add_scan(scan())
        run(api, state(), ENABLED, ENABLED, NOW)
        item = next(iter(api.documents[(COORD, BACKLOG_PATH)]['items'].values()))
        item['current']['source_claim'] = 'An unauthorized rewrite.'
        writes = deepcopy(api.writes)
        with self.assertRaisesRegex(Rejected, 'digest mismatch'):
            run(api, state(), ENABLED, ENABLED, NOW)
        self.assertEqual(api.writes, writes)

    def test_size_guard_checks_the_actual_ascii_escaped_wire_blob(self):
        api = API(); api.add_scan(scan())
        run(api, state(), ENABLED, ENABLED, NOW)
        backlog = api.documents[(COORD, BACKLOG_PATH)]
        backlog['historical_metadata'] = '\u00e9' * 1_400_000
        backlog['digest'] = backlog_digest(backlog)
        api.add_scan(scan('SCOUT-size-trigger', []))
        writes = len(api.writes)
        with self.assertRaisesRegex(Rejected, 'archival maintenance'):
            run(api, state(), ENABLED, ENABLED, NOW)
        self.assertEqual(len(api.writes), writes)

    def test_global_pauses_prevent_ingestion_but_approval_hold_only_preserves_authority(self):
        for mode, control, admission in [('paused', ENABLED, ENABLED),
                                        ('running', {'enabled': False}, ENABLED),
                                        ('running', ENABLED, {'enabled': False})]:
            with self.subTest(mode=mode, control=control, admission=admission):
                api = API(); api.add_scan(scan())
                self.assertEqual(run(api, state(mode), control, admission, NOW)['status'], 'paused')
                self.assertEqual(api.writes, [])
        api = API(); api.add_scan(scan()); held = state('awaiting_approval')
        run(api, held, ENABLED, ENABLED, NOW)
        self.assertEqual(held, state('awaiting_approval'))

    def test_missing_and_disabled_policy_do_not_start_a_feed(self):
        for mode in ('missing', 'disabled'):
            api = API()
            if mode == 'missing': del api.documents[(MAIN, POLICY_PATH)]
            else: api.documents[(MAIN, POLICY_PATH)]['enabled'] = False
            self.assertEqual(run(api, state(), ENABLED, ENABLED, NOW)['status'], 'disabled')
            self.assertEqual(api.writes, [])

    def test_crash_after_backlog_commit_repairs_receipt_without_second_ingestion(self):
        api = API(); doc = scan(); api.add_scan(doc); api.crash_receipt = True
        with self.assertRaises(RuntimeError): run(api, state(), ENABLED, ENABLED, NOW)
        committed, _ = api.json(COORD, BACKLOG_PATH)
        self.assertEqual(committed['receipts'][doc['id']]['status'], 'accepted')
        self.assertIsNone(api.json(COORD, RECEIPT_PREFIX + doc['id'] + '.json')[0])
        run(api, state(), ENABLED, ENABLED, NOW)
        self.assertEqual(api.json(COORD, BACKLOG_PATH)[0], committed)
        self.assertEqual(api.json(COORD, RECEIPT_PREFIX + doc['id'] + '.json')[0],
                         committed['receipts'][doc['id']])

    def test_uncertain_readback_never_fabricates_rejection(self):
        api = API(); doc = scan(); api.add_scan(doc); api.bad_readback = True
        with self.assertRaisesRegex(Rejected, 'publication uncertain'):
            run(api, state(), ENABLED, ENABLED, NOW)
        self.assertIsNone(api.json(COORD, RECEIPT_PREFIX + doc['id'] + '.json')[0])
        api.bad_readback = False
        run(api, state(), ENABLED, ENABLED, NOW)
        self.assertEqual(api.json(COORD, RECEIPT_PREFIX + doc['id'] + '.json')[0]['status'], 'accepted')

    def test_bounded_batches_and_partial_scan_watermark(self):
        api = API(); api.documents[(MAIN, POLICY_PATH)]['max_pending_scans_per_wake'] = 1
        api.add_scan(scan('SCOUT-a', [], status='partial'))
        api.add_scan(scan('SCOUT-b', []))
        self.assertEqual(run(api, state(), ENABLED, ENABLED, NOW)['processed'], 1)
        self.assertIsNone(api.json(COORD, BACKLOG_PATH)[0]['latest_successful_scan'])
        self.assertEqual(run(api, state(), ENABLED, ENABLED, NOW)['processed'], 1)
        self.assertEqual(api.json(COORD, BACKLOG_PATH)[0]['latest_successful_scan'], 'SCOUT-b')

    def test_coverage_watermark_compares_instants_not_offset_strings(self):
        api = API()
        earlier = scan('SCOUT-a', []); earlier['coverage']['window_end'] = '2026-11-26T23:00:00+04:00'
        later = scan('SCOUT-b', [])
        api.add_scan(earlier); api.add_scan(later)
        run(api, state(), ENABLED, ENABLED, NOW)
        self.assertEqual(api.json(COORD, BACKLOG_PATH)[0]['latest_successful_scan'], 'SCOUT-b')

    def test_pinned_context_and_unmatched_leads_preserve_distinctions(self):
        api = API(); doc = scan(); doc['candidates'][0]['standing_question_ids'] = ['SQ-RH']
        api.add_scan(doc); run(api, state(), ENABLED, ENABLED, NOW)
        context = capture_context(api, MAIN)
        self.assertEqual(context['backlog_ref']['commit'], COORD_COMMIT)
        self.assertEqual(context['candidates'][0]['source_version'], 'v1')
        pinned = deepcopy(context)
        api.documents[(COORD_COMMIT, BACKLOG_PATH)]['items'] = {}
        self.assertEqual(context, pinned)
        cid = context['candidates'][0]['id']
        proposal_body = {'discovery_backlog_ref': context['backlog_ref'], 'options': [
            {'standing_question_ids': ['SQ-RH'], 'discovery_candidate_ids': [cid],
             'discovery_rationale': 'This external lead may help; it remains unreviewed.'}]}
        verify_proposal_discoveries(proposal_body, {'discovery_context': context}, {'SQ-RH'})
        for case in ('wrong-pin', 'absent', 'no-link', 'no-reason'):
            bad = deepcopy(proposal_body)
            if case == 'wrong-pin': bad['discovery_backlog_ref']['commit'] = 'f' * 40
            if case == 'absent': bad['options'][0]['discovery_candidate_ids'] = ['unknown']
            if case == 'no-link': bad['options'][0]['standing_question_ids'] = ['SQ-OTHER']
            if case == 'no-reason': bad['options'][0].pop('discovery_rationale')
            with self.subTest(case=case), self.assertRaises(Rejected):
                verify_proposal_discoveries(bad, {'discovery_context': context}, {'SQ-RH', 'SQ-OTHER'})

    def test_external_candidate_cannot_replace_reviewed_prior_work(self):
        api, pool, tid, _ = admitted(); ideator = task(pool, tid)
        body = proposal(ideator)
        body['synthesis']['evidence'] = [{'task_id': candidate_id('arxiv:2611.00001'),
                                          'commit': SCOUT, 'path': SCAN_PREFIX + 'x.json'}]
        with self.assertRaisesRegex(Rejected, 'admitted completed'):
            verify_proposal(api, body, ideator, pool)

    def test_corrupt_external_feed_does_not_block_ordinary_ideation(self):
        api = StandingAPI()
        with patch('discovery_host.capture_context', side_effect=Rejected('Bad external projection')):
            context = capture_standing(api, StandingPolicy)
        self.assertEqual(context['discovery_context']['status'], 'unavailable')
        self.assertIn('Bad external projection', context['discovery_context']['reason'])

    def test_empty_feed_and_populated_backlog_have_no_exhaustion_authority(self):
        start = exhausted()
        after, receipt = apply(start, cmd(start, 'ideate', None), W1, FACT)
        self.assertEqual(receipt['status'], 'accepted')
        self.assertEqual(after['questions'], start['questions'])
        self.assertEqual(len(after['tasks']), len(start['tasks']) + 1)
        # Neither an external publication nor its pending scan is a POOL task;
        # nothing in discovery ingestion receives this state as a mutable target.
        api = API(); api.add_scan(scan()); saved = deepcopy(after)
        run(api, after, ENABLED, ENABLED, NOW)
        self.assertEqual(after, saved)
