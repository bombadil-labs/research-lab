"""Scheduling lifecycle tests; no research experiments or live scheduler calls."""
from copy import deepcopy
from dataclasses import replace
from datetime import timedelta
import unittest

from test_cultivation import installed, observation, EMPTY, CURATOR, finish_pass
from test_engine import FACT, HEALTH, HUMAN, REF, cmd
from machine import apply, Rejected, task, dt, iso, replay
import cultivation as cv
from worker_handoff import resume_existing


CONTROL = deepcopy(FACT.control)
CONTROL['cultivation_recovery_wakes'] = {
    'enabled': True, 'policy': 'bounded-hourly-v1', 'worker_id': 'CURATOR',
    'automation_id': 'maintenance-job', 'hours': 1, 'max_window_hours': 3}
F = replace(FACT, control=CONTROL)


def opened():
    state = installed()
    facts = replace(F, cultivation={'snapshot': EMPTY, 'scheduler': {
        **observation(), 'own_run_id': 'protected-wake'}})
    state, receipt = apply(state, cmd(state, 'cultivation_open', None,
        {'scheduler_run_id': 'protected-wake'}), CURATOR, facts)
    return state, receipt['response']['task_id']


def deliver(state, facts=F):
    c = state['_engine']['cultivation']
    effect = deepcopy(c['pending_effect']); before = c['scheduler']['last_observation']
    state, _ = apply(state, cmd(state, 'cultivation_schedule_prepare', None,
        {'generation': effect['generation']}), CURATOR,
        replace(facts, cultivation={'snapshot': EMPTY, 'scheduler': before}))
    after = {**observation(effect['enabled'], effect['hours']), 'observed_at': facts.now}
    return apply(state, cmd(state, 'cultivation_schedule_ack', None,
        {'generation': effect['generation']}), CURATOR,
        replace(facts, cultivation={'snapshot': EMPTY, 'scheduler': after}))[0]


def claimed():
    state, tid = opened(); state = deliver(state)
    command = cmd(state, 'claim', tid)
    state, receipt = apply(state, command, CURATOR, F)
    return state, tid, command, receipt


class RecoveryWakes(unittest.TestCase):
    def test_lease_starts_only_after_exact_hourly_ack_and_can_resume_next_hour(self):
        state, tid = opened()
        self.assertIsNone(task(state, tid)['owner'])
        self.assertEqual(state['_engine']['cultivation']['pending_effect']['hours'], 1)
        with self.assertRaises(Rejected): apply(state, cmd(state, 'claim', tid), CURATOR, F)
        state = deliver(state); command = cmd(state, 'claim', tid)
        state, receipt = apply(state, command, CURATOR, F)
        self.assertEqual(task(state, tid)['owner']['claimed_at'], F.now)
        resumed = resume_existing(state, receipt, worker_id='CURATOR', command_id=command['id'],
            now=iso(dt(F.now) + timedelta(hours=1)), control=CONTROL,
            admission_enabled=True, automation_enabled=True, previous_run_terminal=True)
        self.assertEqual(resumed['run_id'], 'run')
        with self.assertRaises(Rejected):
            resume_existing(state, receipt, worker_id='CURATOR', command_id=command['id'],
                now=iso(dt(F.now) + timedelta(hours=1)), control=CONTROL,
                admission_enabled=True, automation_enabled=True, previous_run_terminal=False)

    def test_wrong_task_generation_ack_or_pause_cannot_grant_claim(self):
        original, tid = opened(); original = deliver(original)
        for mutation in ('task-generation', 'ack-generation', 'pending', 'paused'):
            state = deepcopy(original); c = state['_engine']['cultivation']
            if mutation == 'task-generation': task(state, tid)['generation'] += 1
            if mutation == 'ack-generation': c['scheduler']['generation'] += 1
            if mutation == 'pending': c['pending_effect'] = {'generation': 999}
            if mutation == 'paused': c['scheduler']['reconciliation_required'] = True
            with self.subTest(mutation=mutation), self.assertRaises(Rejected):
                apply(state, cmd(state, 'claim', tid), CURATOR, F)

    def test_unrelated_work_cannot_cancel_the_recovery_handshake(self):
        state, tid = opened(); effect = state['_engine']['cultivation']['pending_effect']
        facts = replace(F, cultivation={'snapshot': {**EMPTY, 'epoch': 'other'},
                                       'scheduler': observation()})
        with self.assertRaises(Rejected):
            apply(state, cmd(state, 'cultivation_cancel_intent', None,
                            {'generation': effect['generation']}), CURATOR, facts)
        self.assertEqual(task(deliver(state), tid)['recovery_wake']['phase'], 'armed')

    def test_completion_restores_adaptive_cadence_and_queued_early_wake_cannot_open(self):
        state, tid, _, _ = claimed()
        state, _ = finish_pass(state, tid, scheduler=observation(hours=1))
        c = state['_engine']['cultivation']
        self.assertEqual(c['pending_effect']['hours'], 6)
        self.assertEqual(task(state, tid)['recovery_wake']['return_hours'], 3)
        state = deliver(state)
        self.assertEqual(task(state, tid)['recovery_wake']['phase'], 'restored')
        facts = replace(F, now=iso(dt(F.now) + timedelta(hours=1)), cultivation={
            'snapshot': EMPTY, 'scheduler': {**observation(hours=6), 'own_run_id': 'early'}})
        with self.assertRaises(Rejected):
            apply(state, cmd(state, 'cultivation_open', None,
                {'scheduler_run_id': 'early'}), CURATOR, facts)
        facts = replace(facts, now=iso(dt(F.now) + timedelta(hours=6)))
        later, _ = apply(state, cmd(state, 'cultivation_open', None,
            {'scheduler_run_id': 'early'}), CURATOR, facts)
        self.assertEqual(later['_engine']['cultivation']['pending_effect']['hours'], 1)

    def test_failure_retry_requires_fresh_recovery_ack(self):
        state, tid, _, _ = claimed()
        facts = replace(F, artifact={'ref': REF, 'scientific_verdict': 'incomplete'})
        state, _ = apply(state, cmd(state, 'fail', tid, {'artifact': REF}), CURATOR, facts)
        self.assertEqual(state['_engine']['cultivation']['pending_effect']['hours'], 3)
        state = deliver(state)
        state, _ = apply(state, cmd(state, 'retry', tid), HEALTH,
            replace(F, terminal_run_ref='actual-terminal-run-record'))
        with self.assertRaises(Rejected): apply(state, cmd(state, 'claim', tid), CURATOR, F)
        state, _ = apply(state, cmd(state, 'cultivation_arm_recovery', tid,
            {'source_generation': task(state, tid)['generation']}), CURATOR, F)
        state = deliver(state)
        state, _ = apply(state, cmd(state, 'claim', tid), CURATOR, F)
        self.assertEqual(task(state, tid)['status'], 'running')

    def test_expired_partial_work_can_back_off_without_releasing_ownership(self):
        state, tid, _, _ = claimed(); owner = deepcopy(task(state, tid)['owner'])
        command = cmd(state, 'cultivation_recovery_backoff', tid,
                      {'source_generation': task(state, tid)['generation']})
        with self.assertRaises(Rejected): apply(state, command, CURATOR, F)
        later = replace(F, now=iso(dt(F.now) + timedelta(hours=3)))
        state, _ = apply(state, command, CURATOR, later)
        self.assertEqual(task(state, tid)['owner'], owner)
        self.assertEqual(task(state, tid)['status'], 'running')
        self.assertEqual(state['_engine']['cultivation']['pending_effect']['hours'], 3)
        state = deliver(state, later)
        self.assertEqual(task(state, tid)['recovery_wake']['phase'], 'restored')

    def test_rebased_empty_fence_preserves_admission_and_restores_original_cadence(self):
        state, tid, _, _ = claimed(); anchor = deepcopy(state)
        owner = deepcopy(task(state, tid)['owner'])
        command = cmd(state, 'cultivation_fence_empty', tid, {
            'source_generation': owner['generation'], 'source_run_id': owner['run_id']})
        later = replace(F, now=iso(dt(F.now) + timedelta(hours=3, minutes=1)), cultivation={
            'state_snapshot_commit': 'f' * 40,
            'empty_namespace': {'commit': 'f' * 40,
                'path': 'lab/factory/cultivation/runs/' + tid + '/' + owner['run_id'],
                'run_id': owner['run_id'], 'generation': owner['generation']}})
        from test_engine import W1
        state, _ = apply(state, cmd(state, 'inspect', None), W1, later)
        state, receipt = apply(state, command, CURATOR, later)
        self.assertEqual(receipt['revision_rebase']['policy'], 'guarded-maintenance-fence-v1')
        self.assertEqual(task(state, tid)['attempt_history'][-1], owner)
        self.assertEqual(task(state, tid)['status'], 'cancelled')
        self.assertEqual(state['_engine']['cultivation']['pending_effect']['hours'], 3)
        state = deliver(state, later)
        self.assertEqual(task(state, tid)['recovery_wake']['phase'], 'restored')
        journal = state['_engine']['journal'][len(anchor['_engine']['journal']):]
        self.assertEqual(replay(anchor, journal, state['_engine']['contexts']), state)

    def test_frontdesk_prompt_reconciliation_requires_rearm_not_an_hourly_shortcut(self):
        state, tid = opened(); state = deliver(state)
        facts = replace(F, user_decision={'decision_ref': 'user-change', 'automation_id': 'maintenance-job'},
            cultivation={'scheduler': {**observation(hours=1), 'prompt_sha256': 'b' * 64}})
        state, _ = apply(state, cmd(state, 'cultivation_register_scheduler', None), HUMAN, facts)
        with self.assertRaises(Rejected): apply(state, cmd(state, 'claim', tid), CURATOR, F)
        self.assertEqual(task(state, tid)['recovery_wake']['return_hours'], 3)
        state, _ = apply(state, cmd(state, 'cultivation_arm_recovery', tid,
            {'source_generation': task(state, tid)['generation']}), CURATOR, F)
        # A changed actual prompt must remain unchanged in the handshake.
        c = state['_engine']['cultivation']; self.assertEqual(c['scheduler']['last_observation']['prompt_sha256'], 'b' * 64)

    def test_manual_pause_does_not_allow_rearm(self):
        state, tid = opened()
        facts = replace(F, user_decision={'decision_ref': 'manual-pause', 'automation_id': 'maintenance-job'},
                        cultivation={'scheduler': observation(False, 3)})
        state, _ = apply(state, cmd(state, 'cultivation_register_scheduler', None), HUMAN, facts)
        with self.assertRaises(Rejected):
            apply(state, cmd(state, 'cultivation_arm_recovery', tid,
                {'source_generation': task(state, tid)['generation']}), CURATOR, F)

    def test_marker_stays_binding_when_opt_in_is_later_removed_and_replay_is_exact(self):
        state, tid = opened()
        with self.assertRaises(Rejected): apply(state, cmd(state, 'claim', tid), CURATOR, FACT)
        state = deliver(state)
        anchor = installed()
        journal = [e for e in state['_engine']['journal'] if e['revision'] > anchor['revision']]
        self.assertEqual(replay(anchor, journal, state['_engine']['contexts']), state)


if __name__ == '__main__': unittest.main()
