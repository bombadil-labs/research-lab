"""Exact expired-maintenance fencing may cross only unrelated revisions."""
from copy import deepcopy
from dataclasses import replace
from unittest import TestCase
from unittest.mock import Mock
from urllib.error import HTTPError
from urllib.parse import quote

from machine import apply, task, replay, Rejected
from test_engine import FACT, W1, HEALTH, HUMAN, cmd
from test_cultivation import CURATOR, installed, open_claim
from test_revision_rebase import advance, open_command
from cultivation_host import verify_empty_namespace


def expired_fence():
    state, tid = open_claim(installed())
    owner = task(state, tid)['owner']
    command = cmd(state, 'cultivation_fence_empty', tid,
                  {'source_generation': owner['generation'], 'source_run_id': owner['run_id']})
    pinned = 'f' * 40
    facts = replace(FACT, now='2026-11-15T07:01:00Z', cultivation={
        'state_snapshot_commit': pinned,
        'empty_namespace': {'commit': pinned,
                            'path': 'lab/factory/cultivation/runs/' + tid + '/' + owner['run_id'],
                            'run_id': owner['run_id'], 'generation': owner['generation']}})
    return state, tid, command, facts


class MaintenanceFenceRebase(TestCase):
    def test_exact_fence_rebases_once_with_original_identity_and_replays(self):
        anchor, tid, command, facts = expired_fence()
        advanced = advance(anchor, facts)
        out, receipt = apply(advanced, command, CURATOR, facts)
        self.assertEqual(task(out, tid)['status'], 'cancelled')
        self.assertEqual(task(out, tid)['attempt_history'][-1], task(anchor, tid)['owner'])
        self.assertIsNone(out['workers']['CURATOR']['current_task'])
        self.assertEqual(receipt['revision_rebase']['policy'], 'guarded-maintenance-fence-v1')
        self.assertEqual(out['_engine']['journal'][-1]['command'], command)
        self.assertEqual(apply(out, command, CURATOR, facts), (out, receipt))
        self.assertEqual(out['_engine']['cultivation']['empty_failures'], 1)
        journal = out['_engine']['journal'][len(anchor['_engine']['journal']):]
        self.assertEqual(replay(anchor, journal, out['_engine']['contexts']), out)

    def test_rebase_requires_exact_original_run_and_generation(self):
        state, _, command, facts = expired_fence()
        advanced = advance(state, facts)
        for fields in ({'source_generation': 1},
                       {'source_generation': 1, 'source_run_id': 'different-run'},
                       {'source_generation': 2, 'source_run_id': 'run'},
                       {'source_generation': True, 'source_run_id': 'run'}):
            with self.subTest(fields=fields), self.assertRaises(Rejected):
                apply(advanced, {**command, 'data': fields}, CURATOR, facts)

    def test_rebase_requires_empty_proof_from_exact_current_snapshot(self):
        state, _, command, facts = expired_fence()
        advanced = advance(state, facts)
        variants = [{}, {'empty_namespace': facts.cultivation['empty_namespace']}]
        for field, value in [('commit', 'e' * 40), ('path', 'wrong-namespace'),
                             ('run_id', 'different-run'), ('generation', 2)]:
            changed = deepcopy(facts.cultivation)
            changed['empty_namespace'][field] = value
            variants.append(changed)
        for proof in variants:
            with self.subTest(proof=proof), self.assertRaises(Rejected):
                apply(advanced, command, CURATOR, replace(facts, cultivation=proof))

    def test_age_lease_hold_and_same_task_guards_are_unchanged(self):
        state, tid, command, facts = expired_fence()
        advanced = advance(state, facts)
        with self.assertRaises(Rejected):
            apply(advanced, command, CURATOR, replace(facts, now='2026-11-15T06:59:00Z'))
        live = deepcopy(advanced)
        task(live, tid)['owner']['lease_expires_at'] = '2026-11-15T08:00:00Z'
        with self.assertRaises(Rejected):
            apply(live, command, CURATOR, facts)
        related, _ = apply(state, cmd(state, 'inspect', tid), W1, facts)
        with self.assertRaisesRegex(Rejected, 'same task'):
            apply(related, command, CURATOR, facts)
        own, _ = apply(state, cmd(state, 'inspect', None), CURATOR, facts)
        with self.assertRaisesRegex(Rejected, 'same actor'):
            apply(own, command, CURATOR, facts)
        held, _ = apply(state, cmd(state, 'pause', None), HUMAN,
                        replace(facts, user_decision={'decision_ref': 'actual-user'}))
        with self.assertRaises(Rejected):
            apply(held, command, CURATOR, facts)

    def test_health_and_other_recovery_operations_remain_strict(self):
        state, _, command, facts = expired_fence()
        advanced = advance(state, facts)
        with self.assertRaisesRegex(Rejected, 'operation requires exact revision'):
            apply(advanced, command, HEALTH, facts)
        with self.assertRaisesRegex(Rejected, 'operation requires exact revision'):
            apply(advanced, {**command, 'type': 'cultivation_recover'}, CURATOR, facts)

    def test_missing_history_and_rebase_window_remain_bounded(self):
        state, _, command, facts = expired_fence()
        advanced = advance(state, facts)
        advanced['_engine']['journal'].pop()
        with self.assertRaisesRegex(Rejected, 'incomplete intervening history'):
            apply(advanced, command, CURATOR, facts)
        advanced = state
        for index in range(33):
            advanced = advance(advanced, facts, cid='advance-' + str(index))
        with self.assertRaisesRegex(Rejected, 'Stale expected revision'):
            apply(advanced, command, CURATOR, facts)

    def test_malformed_data_rejects_before_rebase_instead_of_crashing(self):
        state = installed()
        command, facts = open_command(state)
        for value in (None, [], 'wrong'):
            with self.subTest(value=value), self.assertRaisesRegex(Rejected, 'Data must be object'):
                apply(advance(state), {**command, 'data': value}, CURATOR, facts)

    def test_host_proves_exact_namespace_at_supplied_immutable_snapshot(self):
        state, _, command, facts = expired_fence()
        pinned = facts.cultivation['state_snapshot_commit']
        api = Mock()
        api.request.return_value = None
        verified = verify_empty_namespace(api, state, command, pinned)
        self.assertEqual(verified, facts.cultivation)
        namespace = verified['empty_namespace']['path']
        api.request.assert_called_once_with('GET', 'contents/' + quote(namespace, safe='/') + '?ref=' + pinned)
        api.head.assert_not_called()
        for response in ([], [{'name': 'CHECKPOINT.json'}], {'type': 'file'}):
            api.request.return_value = response
            with self.subTest(response=response), self.assertRaisesRegex(Rejected, 'artifacts exist'):
                verify_empty_namespace(api, state, command, pinned)
        with self.assertRaisesRegex(Rejected, 'Exact coordination snapshot'):
            verify_empty_namespace(api, state, command, 'research/project-coordination')
        api.request.side_effect = HTTPError('read', 403, 'Forbidden', {}, None)
        with self.assertRaises(HTTPError):
            verify_empty_namespace(api, state, command, pinned)
