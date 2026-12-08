"""Synthetic round-renewal liveness, authority and replay regressions.

No research is executed and no canonical state or remote service is changed.
The exhausted-round fixture reproduces a real split-planner protocol dead end.
"""
from copy import deepcopy
from dataclasses import replace
import unittest
from unittest.mock import patch

from test_planner_handoffs import (ARTIFACT, COMMIT, COORD, FakeAPI,
    PACKET, REF, RUN, TID, W2, command, facts, initial, owned_command)
import runner
from machine import ATOMIC_RENEWAL_HANDOFF, Principal, Rejected, apply, replay, task

QID = 'gluing-adequacy'
REVIEW = 'review:meaningful-progress'
REVIEW_COMMIT = 'f' * 40
SOURCE = 'checkpoint:5'
SOURCE_COMMIT = 'c' * 40
NEXT = 'plan:gluing-adequacy:round-2'
SOURCE_REF = {'commit':'b' * 40, 'path':'lab/factory/commands/renew-fixture.json',
              'branch':'research/commands-w2', 'github_actor':'fixture'}


def renewal_facts(at='2026-11-17T00:05:00Z', *, split=True, **kw):
    f = facts(at, **kw)
    if split:
        f.control['planner_publication_policy'] = 'atomic-finalize-v1'
    return f


def program():
    s = initial()
    task(s, TID)['kind'] = 'synthesis'
    s['questions'][0].update(research_units_consumed=6, consecutive_no_leverage=0)
    for n in range(6):
        s['tasks'].append(dict(id=f'checkpoint:{n}', kind='research',
            question_id=QID, round=1, status='completed', owner=None,
            authored_by=['W1'], dedupe_key=f'checkpoint:{n}',
            result={'commit':SOURCE_COMMIT, 'review_status':'narrow'}))
    s['tasks'].append(dict(id=REVIEW, kind='review', question_id=QID,
        status='completed', owner=None, authored_by=['W3'],
        target_task=SOURCE, target_commit=SOURCE_COMMIT,
        completed_at='2026-11-16T23:00:00Z', dedupe_key=REVIEW,
        result={'commit':REVIEW_COMMIT, 'target_commit':SOURCE_COMMIT,
                'decision_leverage':'meaningful', 'scientific_verdict':'narrow'}))
    return s


def claimed_program(*, split=True):
    s = program()
    return apply(s, command(s, 'claim', run_id=RUN), W2,
        renewal_facts('2026-11-17T00:00:00Z', split=split,
                      lease_token='fixture-token'))[0]


def descendant(kind='plan'):
    return dict(id=NEXT, kind=kind, question_id=QID, origin='continuation',
        lineage_reason='Narrow review identifies the unresolved mechanism to test.',
        parent_task_ids=[SOURCE, REVIEW],
        parent_result_commits=[SOURCE_COMMIT, REVIEW_COMMIT],
        dedupe_key='round-2-explicit-next-checkpoint',
        task='Plan the next falsifier for the same admitted question.',
        success='A frozen next checkpoint with a discriminating observation.',
        stop='Return for synthesis if this route cannot separate the alternatives.',
        packet_ref={'branch':COORD, 'commit':COMMIT, 'path':PACKET})


def renewal(s, *, atomic=True, kind='plan'):
    c = owned_command(s, 'decision', 'renew-fixture')
    c['data'] = dict(action='renew', review_task_id=REVIEW,
                     artifact=deepcopy(REF), finalize=True)
    if atomic:
        c['data'].update(renewal_handoff=ATOMIC_RENEWAL_HANDOFF,
                         tasks=[descendant(kind)])
    return c


class RenewalHandoffs(unittest.TestCase):
    def test_historical_atomic_renewal_retains_original_dead_end_and_replay(self):
        s = claimed_program(); c = renewal(s, atomic=False)
        nonfinal = deepcopy(c); nonfinal['data'].pop('finalize')
        with self.assertRaisesRegex(Rejected, 'finish in one atomic command'):
            apply(s, nonfinal, W2, renewal_facts(artifact=deepcopy(ARTIFACT)))
        out, _ = apply(s, c, W2, renewal_facts(artifact=deepcopy(ARTIFACT)))
        self.assertEqual(out['questions'][0]['round'], 2)
        self.assertEqual(task(out, TID)['status'], 'completed')
        self.assertFalse(any(t['status'] == 'ready' for t in out['tasks']))
        enqueue = owned_command(out, 'enqueue')
        enqueue['data'] = {'tasks':[descendant()], 'artifact':REF, 'finalize':True}
        with self.assertRaisesRegex(Rejected, 'Not the running owner'):
            apply(out, enqueue, W2, renewal_facts(artifact=deepcopy(ARTIFACT)))
        self.assertEqual(replay(program(), out['_engine']['journal'],
                                out['_engine']['contexts']), out)

    def test_atomic_renewal_leaves_exact_next_round_plan_claimable(self):
        s = claimed_program(); before = deepcopy(s); c = renewal(s)
        out, receipt = apply(s, c, W2, renewal_facts(artifact=deepcopy(ARTIFACT)))
        self.assertEqual(s, before)
        self.assertEqual(receipt['response']['enqueued_task_ids'], [NEXT])
        self.assertEqual(receipt['response']['round'], 2)
        self.assertEqual(receipt['response']['renewal_handoff'], ATOMIC_RENEWAL_HANDOFF)
        self.assertEqual(out['questions'][0]['research_units_consumed'], 6)
        self.assertEqual(out['questions'][0]['renewed_from_review'], REVIEW)
        self.assertEqual(task(out, TID)['status'], 'completed')
        self.assertIsNone(out['workers']['W2']['current_task'])
        child = task(out, NEXT)
        self.assertEqual(child['round'], 2)
        self.assertEqual(child['packet_ref'], descendant()['packet_ref'])
        self.assertEqual(set(child['parent_task_ids']), {SOURCE, REVIEW, TID})
        self.assertEqual(set(child['parent_result_commits']),
                         {SOURCE_COMMIT, REVIEW_COMMIT, COMMIT})
        self.assertEqual(child['depends_on'], [TID])
        claim = command(out, 'claim', 'claim-next-plan', run_id='W3-next-plan')
        claim['task_id'] = NEXT
        next_state, _ = apply(out, claim, Principal('W3'),
            renewal_facts(lease_token='next-token'))
        self.assertEqual(task(next_state, NEXT)['status'], 'running')
        self.assertEqual(next_state['questions'][0]['research_units_consumed'], 6)

    def test_science_descendant_uses_new_round_without_increasing_six_unit_limit(self):
        s = claimed_program(); c = renewal(s, kind='research')
        out, _ = apply(s, c, W2, renewal_facts(artifact=deepcopy(ARTIFACT)))
        claim = command(out, 'claim', 'claim-next-science', run_id='W3-next-science')
        claim['task_id'] = NEXT
        next_state, _ = apply(out, claim, Principal('W3'),
            renewal_facts(lease_token='next-token'))
        self.assertEqual(task(next_state, NEXT)['status'], 'running')
        exhausted = deepcopy(out)
        for n in range(6):
            source = deepcopy(task(exhausted, f'checkpoint:{n}'))
            source.update(id=f'round-2:{n}', dedupe_key=f'round-2:{n}', round=2)
            exhausted['tasks'].append(source)
        with self.assertRaisesRegex(Rejected, 'Question round needs reviewed renewal'):
            apply(exhausted, claim, Principal('W3'), renewal_facts(lease_token='next-token'))

    def test_renewing_plan_keeps_review_lineage_despite_first_intake_origin(self):
        s = claimed_program(); task(s, TID)['kind'] = 'plan'
        out, _ = apply(s, renewal(s), W2, renewal_facts(artifact=deepcopy(ARTIFACT)))
        self.assertEqual(set(task(out, NEXT)['parent_task_ids']), {SOURCE, REVIEW, TID})
        self.assertNotIn('intake_authorization_ref', task(out, NEXT))

    def test_rejected_renewal_cannot_spend_review_or_partially_admit_children(self):
        cases = ('unknown-policy', 'null-policy', 'wrong-action', 'nonfinal',
                 'missing-tasks', 'empty-tasks', 'too-many', 'bad-child',
                 'cross-question', 'wrong-round', 'missing-review-parent',
                 'missing-review-commit', 'unreviewed-parent', 'unfinished-parent',
                 'wrong-packet', 'no-packet', 'unverified-identity', 'no-continuation',
                 'duplicate-child', 'forged-review', 'bad-second-child',
                 'no-leverage', 'no-meaningful-review', 'spent-review', 'older-review',
                 'active-work', 'paused-question', 'stopped-question', 'lab-hold')
        for case in cases:
            with self.subTest(case=case):
                s = claimed_program(); c = renewal(s); a = deepcopy(ARTIFACT)
                d = c['data']; child = d['tasks'][0]
                if case == 'unknown-policy': d['renewal_handoff'] = 'unknown-v1'
                elif case == 'null-policy': d['renewal_handoff'] = None
                elif case == 'wrong-action': d['action'] = 'stop'
                elif case == 'nonfinal': d['finalize'] = False
                elif case == 'missing-tasks': d.pop('tasks')
                elif case == 'empty-tasks': d['tasks'] = []
                elif case == 'too-many': d['tasks'] = [deepcopy(child) for _ in range(5)]
                elif case == 'bad-child': d['tasks'] = [None]
                elif case == 'cross-question': child['question_id'] = 'other'
                elif case == 'wrong-round': child['round'] = 1
                elif case == 'missing-review-parent': child['parent_task_ids'] = [SOURCE]
                elif case == 'missing-review-commit': child['parent_result_commits'] = [SOURCE_COMMIT]
                elif case == 'unreviewed-parent': task(s, SOURCE)['result']['review_status'] = 'pending'
                elif case == 'unfinished-parent': task(s, SOURCE)['status'] = 'ready'
                elif case == 'wrong-packet': child['packet_ref']['commit'] = 'd' * 40
                elif case == 'no-packet': a['packet_paths'] = []
                elif case == 'unverified-identity': a.pop('planner_identity_verified')
                elif case == 'no-continuation': a['no_continuation'] = True
                elif case == 'duplicate-child': child['dedupe_key'] = REVIEW
                elif case == 'forged-review': child['kind'] = 'review'
                elif case == 'bad-second-child':
                    other = deepcopy(child); other.update(id='second-child', dedupe_key='second-child', round=1)
                    d['tasks'].append(other)
                elif case == 'no-leverage': s['questions'][0]['consecutive_no_leverage'] = 2
                elif case == 'no-meaningful-review': task(s, REVIEW)['result']['decision_leverage'] = 'none'
                elif case == 'spent-review': s['questions'][0]['renewed_from_review'] = REVIEW
                elif case == 'older-review':
                    newer = deepcopy(task(s, REVIEW)); newer.update(id='review:newer', completed_at='2026-11-17T00:01:00Z')
                    s['tasks'].append(newer)
                elif case == 'active-work':
                    other = deepcopy(task(s, SOURCE)); other.update(id='active-science', status='running')
                    s['tasks'].append(other)
                elif case == 'paused-question': s['questions'][0]['status'] = 'paused'
                elif case == 'stopped-question': s['questions'][0]['status'] = 'stopped'
                else: s['_engine']['mode'] = 'paused'
                before = deepcopy(s)
                with self.assertRaises(Rejected):
                    apply(s, c, W2, renewal_facts(artifact=a))
                self.assertEqual(s, before)

    def test_duplicate_receipt_and_journal_replay_do_not_renew_twice(self):
        s = claimed_program(); c = renewal(s)
        out, receipt = apply(s, c, W2, renewal_facts(artifact=deepcopy(ARTIFACT)))
        again, same = apply(out, c, W2, renewal_facts())
        self.assertEqual((again, same), (out, receipt))
        self.assertEqual(replay(program(), out['_engine']['journal'],
                                out['_engine']['contexts']), out)
        changed = deepcopy(c); changed['data']['tasks'][0]['task'] = 'Altered checkpoint.'
        with self.assertRaisesRegex(Rejected, 'collision'):
            apply(out, changed, W2, renewal_facts())
        new = deepcopy(c); new.update(id='renew-again', expected_revision=out['revision'])
        with self.assertRaisesRegex(Rejected, 'Not the running owner'):
            apply(out, new, W2, renewal_facts(artifact=deepcopy(ARTIFACT)))

    def test_legacy_nonatomic_renewal_recovery_keeps_original_effect(self):
        s = claimed_program(split=False); c = renewal(s, atomic=False)
        c['data'].pop('finalize')
        stranded, _ = apply(s, c, W2, renewal_facts(split=False, artifact=deepcopy(ARTIFACT)))
        recover = command(stranded, 'recover_handoff', 'recover-renewal')
        recover['data'] = dict(source_run_id=RUN, source_generation=1,
            source_handoff_id=c['id'], artifact=deepcopy(REF))
        out, _ = apply(stranded, recover, Principal('W1'),
            renewal_facts('2026-11-17T02:00:00Z', split=False, artifact=deepcopy(ARTIFACT)))
        self.assertEqual(out['questions'], stranded['questions'])
        self.assertEqual(len(out['tasks']), len(s['tasks']))
        self.assertEqual(task(out, TID)['status'], 'completed')
        self.assertEqual(replay(program(), out['_engine']['journal'],
                                out['_engine']['contexts']), out)


class RenewalHost(unittest.TestCase):
    def test_actual_host_reads_exact_original_identity_and_packet(self):
        s = claimed_program(); c = renewal(s); api = FakeAPI(s)
        f = runner.host_facts(api, c, s, renewal_facts().control, SOURCE_REF)
        self.assertTrue(f.artifact['planner_identity_verified'])
        self.assertEqual(f.artifact['packet_paths'], [PACKET])
        self.assertEqual(f.artifact['ref'], REF)
        out, _ = apply(s, c, W2, replace(f, now='2026-11-17T00:05:00Z'))
        self.assertEqual(task(out, NEXT)['status'], 'ready')
        for missing in (PACKET, REF['result_path']):
            with self.subTest(missing=missing):
                api = FakeAPI(s); api.files.pop((COMMIT, missing))
                with self.assertRaises(Rejected):
                    runner.host_facts(api, c, s, renewal_facts().control, SOURCE_REF)
                self.assertEqual(api.files[(COORD, runner.POOL)], s)

    def test_crash_after_atomic_cas_recovers_receipt_without_reopening_owner(self):
        s = claimed_program(); c = renewal(s); api = FakeAPI(s)
        api.files[('main', 'lab/factory/CONTROL.json')] = renewal_facts().control
        api.crash_receipt = True
        with patch.object(runner, 'now', return_value='2026-11-17T00:05:00Z'):
            with self.assertRaisesRegex(RuntimeError, 'synthetic crash'):
                runner.process(api, c, 'W2', SOURCE_REF, {'enabled':True})
            stored = deepcopy(api.files[(COORD, runner.POOL)])
            self.assertEqual(stored['questions'][0]['round'], 2)
            self.assertEqual(task(stored, NEXT)['status'], 'ready')
            with patch.object(runner, 'host_facts', side_effect=AssertionError('must not reopen owner')):
                receipt = runner.process(api, c, 'W2', SOURCE_REF, {'enabled':True})
        self.assertEqual(receipt['status'], 'accepted')
        self.assertEqual(api.files[(COORD, runner.POOL)], stored)
        self.assertEqual(api.writes.count((COORD, runner.POOL)), 1)


if __name__ == '__main__': unittest.main()
