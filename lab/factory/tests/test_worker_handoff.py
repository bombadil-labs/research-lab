"""Delayed receipts, safe continuation, and separately bounded maintenance."""
from copy import deepcopy
from dataclasses import replace
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
from machine import apply, task, Principal, Rejected, replay, capacity, live_owners
from worker_handoff import wait_for_receipt, resume_existing, admission_summary
from test_engine import state, cmd, FACT, W1, W2, HEALTH
from test_cultivation import installed, open_claim, CURATOR, EMPTY, observation
import cultivation as cv


class Clock:
    def __init__(self):
        self.now = 0
        self.waits = []
        self.reads = []

    def sleep(self, seconds):
        self.waits.append(seconds)
        self.now += seconds


class ReceiptTiming(unittest.TestCase):
    def poll(self, available, status='accepted'):
        clock = Clock()
        def read():
            clock.reads.append(clock.now)
            if clock.now >= available:
                return {'schema': 'lab-command-receipt-v1', 'status': status}
        result = wait_for_receipt(read, monotonic=lambda: clock.now, sleep=clock.sleep)
        return clock, result

    def test_actual_delay_would_survive_three_fast_checks(self):
        for seconds in (29, 37, 64, 170, 299):
            with self.subTest(seconds=seconds):
                clock, receipt = self.poll(seconds)
                self.assertEqual(receipt['status'], 'accepted')
                self.assertIn(clock.now, (30, 120, 300))
                self.assertLessEqual(len(clock.reads), 3)
                self.assertLessEqual(max(clock.waits), 60)

    def test_absence_stays_pending_after_three_paced_reads(self):
        clock, receipt = self.poll(301)
        self.assertIsNone(receipt)
        self.assertEqual(clock.reads, [30, 120, 300])

    def test_rejection_ends_wait_without_retrying_command(self):
        clock, receipt = self.poll(35, 'rejected')
        self.assertEqual(receipt['status'], 'rejected')
        self.assertEqual(clock.reads, [30, 120])

    def test_read_failure_is_not_missing_receipt(self):
        clock = Clock()
        def broken():
            raise RuntimeError('rate limited')
        with self.assertRaisesRegex(RuntimeError, 'rate limited'):
            wait_for_receipt(broken, monotonic=lambda: clock.now, sleep=clock.sleep)

    def test_display_separates_only_explicitly_granted_visitors(self):
        from test_visitors import swarm_setup,swarm_admit
        pool,facts=swarm_setup()
        pool,_=swarm_admit(pool,facts,1)
        self.assertEqual(admission_summary(pool)['ordinary'],1)
        view=admission_summary(pool,facts.control)
        self.assertEqual((view['ordinary'],view['visitor'],view['maintenance']),(0,1,0))


def ordinary_claim(kind='plan', v4=False):
    s = state()
    t = cv.new_task('handoff', kind, question_id='q')
    s['tasks'].append(t)
    if v4:
        s['_engine']['attempt_mode'] = 'v4'
    command = cmd(s, 'claim', t['id'], cid='own-claim')
    command['run_id'] = 'original-run'
    return apply(s, command, W1, FACT)


def resume(s, r, **overrides):
    args = dict(worker_id=r['worker_id'], command_id=r['id'],
                now='2026-11-15T04:50:00Z', control=FACT.control,
                admission_enabled=True, automation_enabled=True,
                previous_run_terminal=True)
    args.update(overrides)
    return resume_existing(s, r, **args)


class SafeContinuation(unittest.TestCase):
    def test_plan_preserves_original_identity_and_has_no_side_effect(self):
        s, r = ordinary_claim()
        before = deepcopy((s, r))
        result = resume(s, r)
        self.assertEqual(result['run_id'], 'original-run')
        self.assertFalse(result['new_attempt'])
        self.assertFalse(result['new_scientific_unit'])
        self.assertFalse(result['heartbeat_before_work'])
        self.assertNotIn('token', str(result))
        self.assertEqual((s, r), before)

    def test_near_expiry_requires_accepted_heartbeat(self):
        s, r = ordinary_claim()
        self.assertTrue(resume(s, r, now='2026-11-15T05:05:00Z')['heartbeat_before_work'])
        # An ordinary heartbeat renews the same admission, not an attempt.
        old = deepcopy(task(s, 'handoff'))
        s, _ = apply(s, cmd(s, 'heartbeat', 'handoff'), W1,
                     replace(FACT, now='2026-11-15T05:05:00Z'))
        new = task(s, 'handoff')
        for key in ('run_id', 'token', 'generation'):
            self.assertEqual(new['owner'][key], old['owner'][key])
        self.assertEqual(new['attempt'], old['attempt'])
        self.assertEqual(new['authored_by'], old['authored_by'])

    def test_maintenance_continues_original_pass_without_opening_another(self):
        s, tid = open_claim(installed())
        r = next(r for r in s['_engine']['receipts'].values()
                 if r.get('type') == 'claim' and r.get('worker_id') == 'CURATOR')
        before = deepcopy(s)
        self.assertEqual(resume(s, r)['task_id'], tid)
        self.assertEqual(s, before)

    def test_v4_preserves_attempt_checkpoint_and_contributor_identity(self):
        s, r = ordinary_claim('research', True)
        t = task(s, 'handoff')
        t['attempts_v4'][0]['adopted_checkpoints'] = [{'contributors': ['W2']}]
        before = deepcopy(s)
        result = resume(s, r)
        self.assertEqual(result['attempt_id'], r['response']['attempt_id'])
        self.assertEqual(s, before)
        self.assertEqual(t['attempts_v4'][0]['progress_at'], FACT.now)

    def test_paused_disabled_unknown_runtime_or_expired_cannot_resume(self):
        s, r = ordinary_claim()
        for args in ({'admission_enabled': False}, {'automation_enabled': False},
                     {'control': {**FACT.control, 'enabled': False}},
                     {'previous_run_terminal': False},
                     {'previous_run_terminal': None},
                     {'now': '2026-11-15T05:30:00Z'}):
            with self.subTest(args=args), self.assertRaises(Rejected):
                resume(s, r, **args)
        for mode in ('paused', 'awaiting_approval', 'ideating'):
            bad = deepcopy(s); bad['_engine']['mode'] = mode
            with self.assertRaises(Rejected):
                resume(bad, r)

    def test_wrong_receipt_owner_run_generation_token_or_terminal_task_rejected(self):
        s, r = ordinary_claim()
        for field, value in [('worker_id', 'W2'), ('run_id', 'new-run'),
                             ('generation', 9), ('token', 'wrong')]:
            bad = deepcopy(r); bad['response']['owner'][field] = value
            with self.subTest(field=field), self.assertRaises(Rejected):
                resume(s, bad)
        for mutate in (lambda x: x.update(status='rejected'),
                       lambda x: x.update(id='different-command'),
                       lambda x: x.update(worker_id='W2')):
            bad = deepcopy(r); mutate(bad)
            with self.assertRaises(Rejected):
                resume(s, bad, worker_id='W1', command_id=r['id'])
        bad = deepcopy(s); task(bad, 'handoff')['status'] = 'completed'
        with self.assertRaises(Rejected):
            resume(bad, r)

    def test_fenced_attempt_and_winner_do_not_resume(self):
        s, r = ordinary_claim('research', True)
        for state in ('fenced', 'interrupted', 'completed'):
            bad = deepcopy(s); task(bad, 'handoff')['attempts_v4'][0]['state'] = state
            with self.assertRaises(Rejected):
                resume(bad, r)
        bad = deepcopy(s); task(bad, 'handoff')['winning_attempt_id'] = 'other'
        with self.assertRaises(Rejected):
            resume(bad, r)

    def test_claim_and_heartbeat_are_not_reported_as_running_work(self):
        s, r = ordinary_claim()
        view = admission_summary(s)
        self.assertEqual(view['ordinary'], 1)
        self.assertEqual(view['with_accepted_checkpoints'], 0)
        self.assertEqual(view['admissions'][0]['runtime_status'], 'not-established-by-admission')
        self.assertNotIn('token', str(view))


def separate_fact():
    control = deepcopy(FACT.control)
    control['budgets']['max_running_maintenance_tasks'] = 1
    return replace(FACT, control=control)


def queued():
    s = installed()
    for tid, kind in [('x', 'research'), ('y', 'research'), ('z', 'plan'), ('h', 'reconcile')]:
        s['tasks'].append(cv.new_task(tid, kind))
    f = replace(separate_fact(), cultivation={'snapshot': EMPTY,
                 'scheduler': {**observation(), 'own_run_id': 'queue-run'}})
    s, r = apply(s, cmd(s, 'cultivation_open', None, {'scheduler_run_id': 'queue-run'}), CURATOR, f)
    return s, r['response']['task_id']


class SeparatePools(unittest.TestCase):
    def claim(self, s, tid, who, fact=None):
        return apply(s, cmd(s, 'claim', tid), who, fact or separate_fact())[0]

    def test_three_ordinary_plus_one_maintenance_in_both_orders(self):
        for first in (True, False):
            s, tid = queued()
            if first:
                s = self.claim(s, tid, CURATOR)
            for task_id, worker in [('x', W1), ('y', W2), ('z', Principal('W3'))]:
                s = self.claim(s, task_id, worker)
            if not first:
                s = self.claim(s, tid, CURATOR)
            self.assertEqual(len(live_owners(s)), 4)
            self.assertEqual(capacity(s, task(s, tid), separate_fact().control), (1, 1, 'maintenance'))
            self.assertEqual(capacity(s, task(s, 'x'), separate_fact().control), (3, 3, 'ordinary'))
            with self.assertRaisesRegex(Rejected, 'Pool capacity: ordinary'):
                self.claim(s, 'h', HEALTH)

    def test_maintenance_cap_and_role_cannot_be_bypassed(self):
        s, tid = queued(); s = self.claim(s, tid, CURATOR)
        s['tasks'].append(cv.new_task('other-maintenance', 'maintenance'))
        with self.assertRaisesRegex(Rejected, 'Pool capacity: maintenance'):
            self.claim(s, 'other-maintenance', CURATOR)
        with self.assertRaises(Rejected):
            self.claim(s, 'other-maintenance', W1)
        with self.assertRaises(Rejected):
            self.claim(s, 'x', CURATOR)

    def test_graph_validation_experiments_still_count_as_science(self):
        s, tid = queued(); s = self.claim(s, tid, CURATOR)
        s = self.claim(self.claim(s, 'x', W1), 'y', W2)
        s['tasks'].append(cv.new_task('third-graph-experiment', 'research'))
        with self.assertRaisesRegex(Rejected, 'Research capacity'):
            self.claim(s, 'third-graph-experiment', Principal('W3'))

    def test_legacy_control_retains_shared_cap_and_replay(self):
        start, tid = queued(); s = self.claim(start, tid, CURATOR, FACT)
        s = self.claim(self.claim(s, 'x', W1, FACT), 'y', W2, FACT)
        with self.assertRaisesRegex(Rejected, 'Pool capacity: shared'):
            self.claim(s, 'z', Principal('W3'), FACT)
        tail = s['_engine']['journal'][len(start['_engine']['journal']):]
        self.assertEqual(replay(start, tail, s['_engine']['contexts']), s)

    def test_v4_speculation_uses_ordinary_pool_not_maintenance_slot(self):
        s, tid = queued(); s['_engine']['attempt_mode'] = 'v4'
        s = self.claim(s, tid, CURATOR)
        s = self.claim(self.claim(s, 'x', W1), 'z', W2)
        c = cmd(s, 'speculate', 'x', cid='spec-replacement')
        c['run_id'] = 'new-speculative-run'
        f = replace(separate_fact(), now='2026-11-15T07:01:00Z', lease_token='other-host-token')
        s, _ = apply(s, c, Principal('W3'), f)
        self.assertEqual(capacity(s, task(s, 'x'), f.control), (3, 3, 'ordinary'))
        self.assertEqual(capacity(s, task(s, tid), f.control), (1, 1, 'maintenance'))

    def test_both_pools_respect_disabled_and_paused(self):
        s, tid = queued()
        for task_id, worker in [('x', W1), (tid, CURATOR)]:
            paused = deepcopy(s); paused['_engine']['mode'] = 'paused'
            with self.assertRaises(Rejected):
                self.claim(paused, task_id, worker)
            f = separate_fact()
            with self.assertRaises(Rejected):
                self.claim(s, task_id, worker, replace(f, control={**f.control, 'enabled': False}))


if __name__ == '__main__':
    unittest.main()
