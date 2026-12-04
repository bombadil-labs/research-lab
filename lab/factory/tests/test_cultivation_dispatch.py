"""Bounded graph dispatch follows fresh work and actual scheduler phase.

All executions, observations and artifacts here are deterministic engineering
fixtures. No external scheduler or scientific experiment is invoked.
"""
from copy import deepcopy
from dataclasses import replace
from datetime import timedelta
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
import cultivation as cv
import cultivation_host as host
from machine import Rejected, apply, dt, iso, replay, task
from test_engine import FACT, HUMAN, W1, REF, cmd
from test_cultivation import installed, observation, EMPTY, CURATOR, finish_pass
from test_cultivation_progress import catalog, use_record
from test_recovery_wakes import CONTROL as RECOVERY_CONTROL
from test_methods import methods


START = '2026-12-03T09:25:00Z'
DONE = '2026-12-03T09:32:01Z'
NEXT = '2026-12-03T20:25:00Z'
CONTROL = deepcopy(RECOVERY_CONTROL)
DISPATCH = {'version': 1, 'enabled': True, 'mode': 'backlog-first',
            'worker_id': 'CURATOR', 'automation_id': 'maintenance-job',
            'decision_ref': 'fixture-user-reactive-cultivation'}
CONTROL['cultivation_dispatch'] = DISPATCH
F = replace(FACT, control=CONTROL, now=START)
OBSREF = {'repository': methods.REPO, 'commit': 'd' * 40,
          'path': 'lab/factory/cultivation/observations/dispatch-fixture.json'}


def observed(now=START, hours=12, *, run_id=None, next_run_at=None,
             scheduled_at=None, enabled=True):
    result = observation(enabled=enabled, hours=hours)
    result.update(observed_at=now, updated_at=now, artifact_ref=deepcopy(OBSREF),
        receipt_ref='fixture-actual-scheduler-readback:' + now,
        schedule='BEGIN:VEVENT\nDTSTART;TZID=America/New_York:20261125T152500\n'
                 'RRULE:FREQ=HOURLY;INTERVAL=' + str(hours or 12) + '\nEND:VEVENT')
    if run_id is not None:
        result['own_run_id'] = run_id
    if next_run_at is not None:
        result['next_run_at'] = next_run_at
    if scheduled_at is not None:
        result.update(own_run_scheduled_at=scheduled_at, own_run_phase_id=run_id)
    return result


def configured(f=F):
    state = installed()
    facts = replace(f, now=START,
        user_decision={'decision_ref': 'fixture-scheduler-registration',
                       'automation_id': 'maintenance-job'},
        cultivation={'scheduler': observed(next_run_at=NEXT)})
    return apply(state, cmd(state, 'cultivation_register_scheduler', None), HUMAN, facts)[0]


def fresh_view(state):
    return cv.snapshot(catalog(), state, state['_engine']['cultivation']['config'])


def open_command(state, now, view, *, f=F, run_id=None, scheduler=None):
    run_id = run_id or 'actual-run-' + str(state['revision'])
    current = state['_engine']['cultivation']['scheduler']['last_observation']
    scheduler = scheduler or observed(now, current['hours'], run_id=run_id)
    facts = replace(f, now=now, cultivation={'snapshot': deepcopy(view), 'scheduler': scheduler})
    return cmd(state, 'cultivation_open', None,
               {'scheduler_run_id': run_id, 'scheduler_ref': OBSREF}), facts


def opened(state=None, *, now=START, view=EMPTY, f=F, run_id=None):
    state = configured(f) if state is None else state
    command, facts = open_command(state, now, view, f=f, run_id=run_id)
    state, receipt = apply(state, command, CURATOR, facts)
    return state, receipt['response']['task_id']


def deliver(state, *, now=START, view=EMPTY, f=F, next_run_at=None,
            matching=False):
    c = state['_engine']['cultivation']
    effect = deepcopy(c['pending_effect'])
    before = deepcopy(c['scheduler']['last_observation'])
    before.update(observed_at=now, artifact_ref=deepcopy(OBSREF))
    if matching:
        before['next_run_at'] = next_run_at
        command = cmd(state, 'cultivation_schedule_ack_matching', None,
                      {'generation': effect['generation'], 'scheduler_ref': OBSREF})
        return apply(state, command, CURATOR,
            replace(f, now=now, cultivation={'snapshot': deepcopy(view), 'scheduler': before}))[0]
    command = cmd(state, 'cultivation_schedule_prepare', None,
                  {'generation': effect['generation'], 'scheduler_ref': OBSREF})
    state, _ = apply(state, command, CURATOR,
        replace(f, now=now, cultivation={'snapshot': deepcopy(view), 'scheduler': before}))
    after = observed(now, effect['hours'], enabled=effect['enabled'], next_run_at=next_run_at)
    command = cmd(state, 'cultivation_schedule_ack', None,
                  {'generation': effect['generation'], 'scheduler_ref': OBSREF})
    return apply(state, command, CURATOR,
        replace(f, now=now, cultivation={'snapshot': deepcopy(view), 'scheduler': after}))[0]


def claimed(state=None, *, view=EMPTY, f=F):
    state, tid = opened(state, view=view, f=f)
    state = deliver(state, view=view, f=f)
    state, _ = apply(state, cmd(state, 'claim', tid), CURATOR, f)
    return state, tid


def completed(*, state=None, view=EMPTY, f=F, next_run_at=NEXT):
    state, tid = claimed(state, view=view, f=f)
    dispositions = [{'item_id': row['id'], 'status': 'disposed',
                     'reason': 'Bounded existing-evidence inspection completed.'}
                    for row in task(state, tid)['inventory']]
    with patch('test_cultivation.FACT', replace(f, now=DONE)):
        state, _ = finish_pass(state, tid, view=view, dispositions=dispositions,
                              outcome='inspected', scheduler=observed(DONE, 1))
    state = deliver(state, now=DONE, view=view, f=f, next_run_at=next_run_at)
    return state, tid


class CultivationDispatch(unittest.TestCase):
    def assert_replay(self, before, after):
        tail = after['_engine']['journal'][len(before['_engine']['journal']):]
        self.assertEqual(replay(before, tail, after['_engine']['contexts']), after)

    def assert_rejected(self, state, command, facts, who=CURATOR):
        before = deepcopy(state)
        with self.assertRaises(Rejected):
            apply(state, command, who, facts)
        self.assertEqual(state, before)

    def test_completed_pass_aligns_normal_gate_to_actual_restored_tick(self):
        anchor = configured()
        state, tid = completed(state=anchor)
        c = state['_engine']['cultivation']
        self.assertEqual(c['scheduler']['last_observation']['hours'], 12)
        self.assertEqual(c['next_pass_not_before'], NEXT)
        self.assertEqual(c['next_pass_gate']['kind'], 'normal')
        self.assertEqual(c['next_pass_gate']['task_id'], tid)
        self.assertEqual(c['next_pass_gate']['effect_generation'], c['scheduler']['generation'])
        self.assertEqual(c['next_pass_gate']['not_before'], NEXT)
        early, facts = open_command(state, '2026-12-03T10:25:00Z', EMPTY, run_id='queued-hourly')
        self.assert_rejected(state, early, facts)
        command, facts = open_command(state, NEXT, EMPTY, run_id='actual-normal-tick')
        state, receipt = apply(state, command, CURATOR, facts)
        self.assertEqual(receipt['status'], 'accepted')
        self.assertEqual(task(state, receipt['response']['task_id'])['status'], 'ready')
        self.assert_replay(anchor, state)

    def test_missing_or_past_phase_keeps_conservative_completion_deadline(self):
        expected = iso(dt(DONE) + timedelta(hours=12))
        for phase in (None, 'invalid', START, DONE):
            with self.subTest(phase=phase):
                state, _ = completed(next_run_at=phase)
                self.assertEqual(state['_engine']['cultivation']['next_pass_not_before'], expected)
                command, facts = open_command(state, NEXT, EMPTY)
                self.assert_rejected(state, command, facts)

    def test_same_enabled_hourly_schedule_can_acknowledge_actual_phase_without_update(self):
        anchor = configured()
        view = fresh_view(anchor)
        state, tid = claimed(anchor, view=view)
        dispositions = [{'item_id': row['id'], 'status': 'disposed', 'reason': 'Inspected exact source.'}
                        for row in task(state, tid)['inventory']]
        with patch('test_cultivation.FACT', replace(F, now=DONE)):
            state, _ = finish_pass(state, tid, view=view, dispositions=dispositions,
                                  outcome='inspected', scheduler=observed(DONE, 1))
        self.assertEqual(state['_engine']['cultivation']['pending_effect']['hours'], 1)
        next_tick = '2026-12-03T10:25:00Z'
        state = deliver(state, now=DONE, view=view, next_run_at=next_tick, matching=True)
        c = state['_engine']['cultivation']
        self.assertEqual(c['next_pass_not_before'], next_tick)
        self.assertFalse(c['schedule_history'][-1]['external_mutation'])
        self.assertEqual(task(state, tid)['recovery_wake']['phase'], 'restored')
        self.assert_replay(anchor, state)

    def test_matching_actual_scheduled_run_has_only_bounded_early_jitter(self):
        state, _ = completed()
        for seconds, accepted in ((301, False), (300, True), (1, True), (0, True)):
            with self.subTest(seconds=seconds):
                now = iso(dt(NEXT) - timedelta(seconds=seconds))
                obs = observed(now, 12, run_id='actual-phase-run', scheduled_at=NEXT)
                command, facts = open_command(state, now, EMPTY,
                    run_id='actual-phase-run', scheduler=obs)
                if accepted:
                    after, receipt = apply(state, command, CURATOR, facts)
                    self.assertEqual(receipt['status'], 'accepted')
                    self.assertEqual(after['revision'], state['revision'] + 1)
                else:
                    self.assert_rejected(state, command, facts)

    def test_early_jitter_cannot_borrow_another_run_or_old_schedule_generation(self):
        state, _ = completed()
        now = iso(dt(NEXT) - timedelta(seconds=60))
        for change in ('missing-id', 'wrong-id', 'earlier-phase', 'no-phase', 'generation'):
            copy = deepcopy(state)
            obs = observed(now, 12, run_id='this-run', scheduled_at=NEXT)
            if change == 'missing-id':
                obs.pop('own_run_phase_id')
            elif change == 'wrong-id':
                obs['own_run_phase_id'] = 'other-run'
            elif change == 'earlier-phase':
                obs['own_run_scheduled_at'] = iso(dt(NEXT) - timedelta(hours=1))
            elif change == 'no-phase':
                obs.pop('own_run_scheduled_at')
            else:
                copy['_engine']['cultivation']['scheduler']['generation'] += 1
            command, facts = open_command(copy, now, EMPTY, run_id='this-run', scheduler=obs)
            command['data'].update(own_run_phase_id='this-run', own_run_scheduled_at=NEXT)
            self.assert_rejected(copy, command, facts)

    def test_fresh_eligible_inventory_bypasses_only_normal_delay(self):
        state, _ = completed()
        view = fresh_view(state)
        self.assertTrue(cv.eligible_items(view, state['_engine']['cultivation']['dispositions']))
        anchor = deepcopy(state)
        command, facts = open_command(state, '2026-12-03T10:25:00Z', view, run_id='new-work-wake')
        state, receipt = apply(state, command, CURATOR, facts)
        admitted = task(state, receipt['response']['task_id'])
        self.assertTrue(admitted['nonexperimental'])
        self.assertEqual(len(admitted['inventory']), 2)
        self.assertEqual(admitted['target_methods'], [row['method_ref'] for row in admitted['inventory']])
        self.assertEqual(state['_engine']['cultivation']['config']['batch_size'], 2)
        self.assertFalse(state['_engine']['cultivation']['config']['experiments_allowed'])
        self.assertEqual(apply(state, command, CURATOR, facts), (state, receipt))
        self.assert_replay(anchor, state)

    def test_unrelated_epoch_or_blocked_inventory_does_not_count_as_ready_work(self):
        state, _ = completed()
        for status in ('empty', 'pending-review', 'blocked', 'waiting-for-research'):
            view = fresh_view(state)
            view.update(epoch='new-semantic-epoch', evidence_epoch='new-evidence-epoch')
            if status == 'empty':
                view['items'] = []
            else:
                for row in view['items']:
                    row['status'] = status
            command, facts = open_command(state, '2026-12-03T10:25:00Z', view)
            self.assert_rejected(state, command, facts)

    def test_matching_dispositions_do_not_make_cached_rows_new_backlog(self):
        state = configured()
        view = fresh_view(state)
        for status in ('disposed', 'blocked', 'waiting-for-research', 'pending-review'):
            dispositions = {row['id']: {'item_id': row['id'], 'status': status,
                'evidence_epoch': view['evidence_epoch'],
                'inspection_fingerprint': row['inspection_fingerprint']} for row in view['items']}
            self.assertEqual(cv.eligible_items(view, dispositions), [], status)
            changed = deepcopy(view)
            changed['items'][0]['inspection_fingerprint'] = 'new-exact-linked-evidence'
            self.assertEqual(cv.eligible_items(changed, dispositions), [changed['items'][0]], status)

    def test_unchanged_deferred_rows_slow_immediately_and_exact_new_use_reopens_one(self):
        for status in ('blocked', 'waiting-for-research', 'pending-review'):
            with self.subTest(status=status):
                anchor = configured()
                first_tick = '2026-12-03T10:25:00Z'
                second_done = '2026-12-03T10:32:01Z'
                normal_tick = '2026-12-03T11:25:00Z'
                state, _ = completed(state=anchor, view=fresh_view(anchor), next_run_at=first_tick)
                self.assertEqual(state['_engine']['cultivation']['passes'][-1]['hours'], 1)
                view = fresh_view(state)
                state, tid = opened(state, now=first_tick, view=view)
                state = deliver(state, now=first_tick, view=view, matching=True, next_run_at=normal_tick)
                state, _ = apply(state, cmd(state, 'claim', tid), CURATOR, replace(F, now=first_tick))
                dispositions = [{'item_id': row['id'], 'status': status,
                    'reason': 'Exact supporting evidence or independent assessment is still pending.'}
                    for row in task(state, tid)['inventory']]
                with patch('test_cultivation.FACT', replace(F, now=second_done)):
                    state, _ = finish_pass(state, tid, view=view, dispositions=dispositions,
                                          outcome='waiting-for-research', scheduler=observed(second_done, 1))
                c = state['_engine']['cultivation']
                self.assertEqual(c['passes'][-1]['hours'], 3)
                self.assertEqual(c['noop_runs'], [])
                state = deliver(state, now=second_done, view=view, next_run_at=normal_tick)
                waiting = fresh_view(state)
                self.assertTrue(waiting['items'])
                self.assertEqual(cv.eligible_items(waiting, state['_engine']['cultivation']['dispositions']), [])
                command, facts = open_command(state, '2026-12-03T10:45:00Z', waiting)
                self.assert_rejected(state, command, facts)
                # The actual projected use changes only its exact method's
                # fingerprint; unrelated pending methods stay deferred.
                renewed = cv.snapshot(catalog(use_record()), state,
                                      state['_engine']['cultivation']['config'])
                productive = cv.eligible_items(renewed, state['_engine']['cultivation']['dispositions'])
                self.assertTrue(productive)
                self.assertEqual({row['method_ref']['method_id'] for row in productive}, {'summary-collision'})
                command, facts = open_command(state, '2026-12-03T10:45:00Z', renewed,
                                              run_id='exact-new-evidence')
                state, receipt = apply(state, command, CURATOR, facts)
                self.assertEqual(receipt['status'], 'accepted')
                self.assert_replay(anchor, state)

    def test_new_pass_consumes_old_normal_permission_before_unprotected_failure(self):
        state, _ = completed()
        anchor = deepcopy(state)
        deadline = state['_engine']['cultivation']['next_pass_not_before']
        control = deepcopy(CONTROL)
        control['cultivation_recovery_wakes']['enabled'] = False
        f = replace(F, control=control)
        start = '2026-12-03T10:25:00Z'
        view = fresh_view(state)
        state, tid = opened(state, now=start, view=view, f=f)
        c = state['_engine']['cultivation']
        self.assertNotIn('next_pass_gate', c)
        self.assertEqual(c['next_pass_not_before'], deadline)
        self.assertIsNone(c['pending_effect'])
        state, _ = apply(state, cmd(state, 'claim', tid), CURATOR, replace(f, now=start))
        owner = task(state, tid)['owner']
        fence_at = iso(dt(start) + timedelta(hours=3, minutes=1))
        facts = replace(f, now=fence_at, cultivation={'empty_namespace': {
            'commit': 'f' * 40, 'path': 'lab/factory/cultivation/runs/' + tid + '/' + owner['run_id'],
            'run_id': owner['run_id'], 'generation': owner['generation']}})
        state, _ = apply(state, cmd(state, 'cultivation_fence_empty', tid,
            {'source_generation': owner['generation']}), CURATOR, facts)
        self.assertEqual(task(state, tid)['status'], 'cancelled')
        self.assertNotIn('next_pass_gate', state['_engine']['cultivation'])
        command, facts = open_command(state, fence_at, fresh_view(state), f=f,
                                      run_id='cannot-reuse-older-success')
        self.assert_rejected(state, command, facts)
        self.assert_replay(anchor, state)

    def test_empty_fencing_preserves_absolute_backoff_even_with_fresh_backlog(self):
        state, tid = claimed()
        fence_at = iso(dt(START) + timedelta(hours=3, minutes=1))
        owner = task(state, tid)['owner']
        facts = replace(F, now=fence_at, cultivation={'empty_namespace': {
            'commit': 'f' * 40, 'path': 'lab/factory/cultivation/runs/' + tid + '/' + owner['run_id'],
            'run_id': owner['run_id'], 'generation': owner['generation']}})
        state, _ = apply(state, cmd(state, 'cultivation_fence_empty', tid,
            {'source_generation': owner['generation']}), CURATOR, facts)
        state = deliver(state, now=fence_at, next_run_at=NEXT)
        c = state['_engine']['cultivation']
        self.assertEqual(c['next_pass_gate']['kind'], 'recovery-backoff')
        self.assertEqual(c['next_pass_not_before'], iso(dt(fence_at) + timedelta(hours=12)))
        self.assertEqual(task(state, tid)['status'], 'cancelled')
        view = fresh_view(state)
        command, facts = open_command(state, NEXT, view,
            scheduler=observed(NEXT, 12, run_id='backlog-after-failure', scheduled_at=NEXT),
            run_id='backlog-after-failure')
        self.assert_rejected(state, command, facts)

    def test_new_policy_drains_remaining_inventory_hourly_without_expanding_batch(self):
        for enabled, expected in ((True, 1), (False, 3)):
            control = deepcopy(CONTROL)
            control['cultivation_dispatch']['enabled'] = enabled
            f = replace(F, control=control)
            anchor = configured(f)
            view = fresh_view(anchor)
            state, tid = completed(state=anchor, view=view, f=f,
                                   next_run_at='2026-12-03T10:25:00Z')
            c = state['_engine']['cultivation']
            self.assertEqual(len(task(state, tid)['inventory']), 2)
            self.assertEqual(c['passes'][-1]['remaining_eligible'], 2)
            self.assertEqual(c['passes'][-1]['hours'], expected)
            self.assertEqual(c['epoch_units'], 1)
            self.assertEqual(c['epoch_candidates'], 0)
            self.assertFalse(c['passes'][-1]['experiment_tasks'])
            self.assert_replay(anchor, state)

    def test_pending_handshake_unfinished_pass_pause_and_wrong_identity_still_block(self):
        state, _ = completed()
        view = fresh_view(state)
        command, facts = open_command(state, '2026-12-03T10:25:00Z', view)
        self.assert_rejected(state, command, facts, W1)
        paused, _ = apply(state, cmd(state, 'pause', None), HUMAN,
            replace(F, user_decision={'decision_ref': 'fixture-explicit-hold'}))
        command, facts = open_command(paused, '2026-12-03T10:25:00Z', view)
        self.assert_rejected(paused, command, facts)
        opened_state, _ = opened(state, now='2026-12-03T10:25:00Z', view=view)
        command, facts = open_command(opened_state, '2026-12-03T11:25:00Z', view)
        self.assert_rejected(opened_state, command, facts)

    def test_legacy_contexts_keep_completion_plus_hours_and_identical_replay(self):
        f = replace(F, control=deepcopy(RECOVERY_CONTROL))
        anchor = configured(f)
        state, _ = completed(state=anchor, f=f)
        c = state['_engine']['cultivation']
        self.assertEqual(c['next_pass_not_before'], iso(dt(DONE) + timedelta(hours=12)))
        self.assertNotIn('next_pass_gate', c)
        command, facts = open_command(state, NEXT, EMPTY, f=f)
        self.assert_rejected(state, command, facts)
        self.assert_replay(anchor, state)


class ObservationAPI:
    def __init__(self, value):
        self.value = deepcopy(value)

    def request(self, *args):
        return {'status': 'identical'}

    def json(self, *args):
        return deepcopy(self.value), 'e' * 40


def raw_observation():
    value = observed(DONE, 12, run_id='actual-run')
    value['adapter_readback'] = {
        'id': value['automation_id'], 'is_enabled': value['enabled'],
        'schedule': value['schedule'], 'default_timezone': value['timezone'],
        'timing_mode': value['timing_mode'], 'updated_at': value['updated_at'],
        'next_run_time': NEXT,
        'run_details': {'last_run': {'id': 'actual-run', 'scheduled_for': DONE}}}
    return value


class SchedulerPhaseFacts(unittest.TestCase):
    def read(self, value):
        return host.scheduler_observation(ObservationAPI(value), OBSREF, DONE,
                                          expected_id='maintenance-job')

    def test_consistent_actual_readback_derives_next_tick_and_exact_run_phase(self):
        verified = self.read(raw_observation())
        self.assertEqual(verified['next_run_at'], NEXT)
        self.assertEqual(verified['own_run_scheduled_at'], DONE)
        self.assertEqual(verified['own_run_phase_id'], 'actual-run')
        self.assertEqual(verified['artifact_ref'], OBSREF)

    def test_claimed_normalized_phase_is_not_a_substitute_for_adapter_evidence(self):
        value = observed(DONE, 12, run_id='actual-run', next_run_at=NEXT, scheduled_at=DONE)
        verified = self.read(value)
        for key in ('next_run_at', 'own_run_scheduled_at', 'own_run_phase_id'):
            self.assertNotIn(key, verified)

    def test_mismatched_adapter_configuration_cannot_supply_phase_authority(self):
        for field, bad in [('id', 'other-automation'), ('is_enabled', False),
                           ('schedule', 'different-phase'), ('default_timezone', 'UTC'),
                           ('timing_mode', 'different-mode'), ('updated_at', START)]:
            value = raw_observation()
            value.update(next_run_at=NEXT, own_run_scheduled_at=DONE, own_run_phase_id='actual-run')
            value['adapter_readback'][field] = bad
            verified = self.read(value)
            for key in ('next_run_at', 'own_run_scheduled_at', 'own_run_phase_id'):
                self.assertNotIn(key, verified, field)

    def test_bad_or_nonfuture_next_tick_never_changes_other_valid_observation(self):
        for value in (None, 'invalid', DONE, START, '2026-12-03T20:25:00'):
            raw = raw_observation()
            raw['adapter_readback']['next_run_time'] = value
            verified = self.read(raw)
            self.assertNotIn('next_run_at', verified)
            self.assertEqual(verified['hours'], 12)

    def test_run_phase_must_match_the_actual_own_run_and_have_a_timezone(self):
        for bad in ({'id': 'other-run', 'scheduled_for': DONE},
                    {'id': 'actual-run', 'scheduled_for': 'invalid'},
                    {'id': 'actual-run', 'scheduled_for': '2026-12-03T09:32:01'},
                    None):
            raw = raw_observation()
            raw['adapter_readback']['run_details']['last_run'] = bad
            verified = self.read(raw)
            self.assertEqual(verified['next_run_at'], NEXT)
            self.assertNotIn('own_run_phase_id', verified)
            self.assertNotIn('own_run_scheduled_at', verified)


if __name__ == '__main__':
    unittest.main()
