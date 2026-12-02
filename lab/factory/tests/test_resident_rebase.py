"""Resident commands cross only proved unrelated activity.

These are deterministic engineering fixtures. No lab admission, scheduler
mutation, network access, or scientific experiment occurs here.
"""
from copy import deepcopy
from dataclasses import replace
from pathlib import Path
import sys
from unittest import TestCase

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
from machine import (Facts, Principal, Rejected, apply, digest, question,
                     replay, task, PARALLEL_PROPOSALS)
from test_engine import FACT, HUMAN, W1, W2, REF, cmd, state, finish
from test_cultivation import (CONFIG, CONFIG_REF, CURATOR, EMPTY, MREF,
                             SCHEDULER_REF, finish_pass, installed,
                             observation, request, deliver)
from test_parallel_ideation import setup, begin, propose
from test_proposal_selection import waiting, selection, A, AQ
import test_planner_handoffs as planner
from test_outbox_reconcile_portfolio import gref, PROJECTOR
from outbox_reconcile import plan


W3 = Principal('W3', 'worker')


def advance(s, facts=FACT, worker=W3):
    """A real accepted revision, also supplying a complete base journal entry."""
    return apply(s, cmd(s, 'inspect', None), worker, facts)[0]


def ready_science():
    s = installed()
    for tid in ('a', 'b', 'c'):
        task(s, tid).update(deepcopy(task(state(), tid)))
    return s


def install_on(s, facts):
    verified = replace(facts,
        user_decision={'decision_ref': 'fixture-install',
                       'automation_id': CONFIG['automation_id']},
        cultivation={'config': CONFIG, 'config_ref': CONFIG_REF,
                     'scheduler': observation()})
    return apply(s, cmd(s, 'install_cultivation', None,
                       {'config_ref': CONFIG_REF}), HUMAN, verified)[0]


def open_maintenance(s, facts=FACT):
    run = 'maintenance-wake-' + str(s['revision'])
    observed = {**observation(), 'observed_at': facts.now,
                'own_run_id': run, 'artifact_ref': SCHEDULER_REF}
    command = cmd(s, 'cultivation_open', None,
                  {'scheduler_run_id': run, 'scheduler_ref': SCHEDULER_REF})
    s, receipt = apply(s, command, CURATOR,
        replace(facts, cultivation={'snapshot': deepcopy(EMPTY),
                                    'scheduler': observed}))
    return s, receipt['response']['task_id']


def claim_maintenance(s, facts=FACT):
    s, tid = open_maintenance(s, facts)
    return apply(s, cmd(s, 'claim', tid), CURATOR,
                 replace(facts, lease_token='maintenance-fixture-token'))[0], tid


def command_and_facts(candidate):
    entry = candidate['_engine']['journal'][-1]
    context = candidate['_engine']['contexts'][entry['context_hash']]
    return deepcopy(entry['command']), Facts(
        **deepcopy(entry['verified_inputs']), control=deepcopy(context['control']),
        intake=tuple(deepcopy(context['intake'])))


def science_completion(s, tid='a', worker=W1):
    return command_and_facts(finish(s, tid, worker))


def inspected(s, tid, facts=FACT, **extra):
    # Build a valid host-read pass using the established fixture, then preserve
    # this scenario's trusted control/intake rather than introducing a change.
    for key in ('new_methods', 'amendments', 'assessments', 'review_requests'):
        extra.setdefault(key, [])
    candidate, _ = finish_pass(s, tid, outcome='inspected',
        inspection_only=not any(extra.get(key) for key in
            ('requests', 'new_methods', 'review_requests', 'assessments', 'amendments')),
        contributors=[], **extra)
    command, verified = command_and_facts(candidate)
    verified.cultivation['pass'].update(experiments_performed=False,
                                        new_derivations_performed=False)
    return apply(s, command, CURATOR, replace(verified,
        now=facts.now, control=facts.control, intake=facts.intake,
        artifact={**verified.artifact, 'method_contributors': []}))[0]


class ResidentRevisionRebase(TestCase):
    def assert_replay(self, anchor, after):
        journal = after['_engine']['journal'][len(anchor['_engine']['journal']):]
        self.assertEqual(replay(anchor, journal, after['_engine']['contexts']), after)

    def assert_rebased(self, before, command, actor, facts):
        original = deepcopy(command)
        out, receipt = apply(before, command, actor, facts)
        self.assertEqual(receipt['status'], 'accepted')
        self.assertEqual(receipt['revision_rebase']['expected_revision'],
                         original['expected_revision'])
        self.assertEqual(receipt['revision_rebase']['applied_on_revision'],
                         before['revision'])
        self.assertEqual(receipt['revision_rebase']['policy'], 'guarded-resident-v1')
        self.assertEqual(receipt['fingerprint'],
            digest({'command': original, 'principal': [actor.worker, actor.role]}))
        self.assertEqual(command, original)
        self.assertEqual(out['_engine']['journal'][-1]['command'], original)
        self.assertEqual(apply(out, command, actor, facts), (out, receipt))
        return out, receipt

    def assert_rejected_pure(self, before, command, actor, facts):
        snapshot = deepcopy(before)
        with self.assertRaises(Rejected):
            apply(before, command, actor, facts)
        self.assertEqual(before, snapshot)

    def test_claim_survives_maintenance_open_claim_heartbeat_and_inspection(self):
        anchor = ready_science()
        command = cmd(anchor, 'claim', 'a', cid='resident-after-maintenance')
        advanced, tid = claim_maintenance(anchor)
        advanced, _ = apply(advanced, cmd(advanced, 'heartbeat', tid), CURATOR, FACT)
        advanced = inspected(advanced, tid)
        out, _ = self.assert_rebased(advanced, command, W1, FACT)
        self.assertEqual(task(out, 'a')['status'], 'running')
        self.assertEqual(task(out, tid)['status'], 'completed')
        self.assert_replay(anchor, out)

    def test_claim_survives_another_resident_claim_with_capacity_remaining(self):
        anchor = advance(state())
        command = cmd(anchor, 'claim', 'b')
        advanced, _ = apply(anchor, cmd(anchor, 'claim', 'a', cid='other-claim'), W1, FACT)
        out, _ = self.assert_rebased(advanced, command, W2, FACT)
        self.assertEqual({t['id'] for t in out['tasks'] if t['status'] == 'running'},
                         {'a', 'b'})
        self.assert_replay(anchor, out)

    def test_enabled_maintenance_scheduler_prepare_and_ack_are_unrelated(self):
        anchor = ready_science()
        command = cmd(anchor, 'claim', 'a', cid='resident-after-enabled-scheduler')
        advanced, tid = claim_maintenance(anchor)
        advanced = inspected(advanced, tid)
        effect = advanced['_engine']['cultivation']['pending_effect']
        self.assertTrue(effect['enabled'])
        for kind, hours in (('cultivation_schedule_prepare', 3),
                            ('cultivation_schedule_ack', effect['hours'])):
            observed = {**observation(hours=hours), 'artifact_ref': SCHEDULER_REF}
            facts = replace(FACT, cultivation={'snapshot': deepcopy(EMPTY),
                                               'scheduler': observed})
            advanced, _ = apply(advanced, cmd(advanced, kind, None,
                {'generation': effect['generation'], 'scheduler_ref': SCHEDULER_REF}),
                CURATOR, facts)
        out, _ = self.assert_rebased(advanced, command, W1, FACT)
        self.assertIsNone(out['_engine']['cultivation']['pending_effect'])
        self.assert_replay(anchor, out)

    def test_idle_disable_prepare_and_ack_require_fresh_resident_decision(self):
        s = installed()
        # Keep the terminal synthesis; no synthetic unreviewed scientific
        # records should independently block the fresh parallel ideation.
        s['tasks'] = [t for t in s['tasks'] if t['kind'] not in {'research', 'discovery'}]
        s, tid = claim_maintenance(s)
        s, _ = finish_pass(s, tid)
        s = deliver(s)
        s, tid = claim_maintenance(s)
        s, _ = finish_pass(s, tid, scheduler=observation(hours=6))
        cultivation = s['_engine']['cultivation']
        self.assertEqual(len(cultivation['noop_runs']), 2)
        self.assertEqual({entry['mode'] for entry in cultivation['noop_runs']},
                         {'audit', 'prospect'})
        effect = cultivation['pending_effect']
        self.assertFalse(effect['enabled'])
        self.assertIsNone(effect['hours'])

        control = deepcopy(FACT.control)
        control['on_exhaustion'] = {'proposal_preparation': PARALLEL_PROPOSALS}
        facts = replace(FACT, control=control)
        anchor = advance(s, facts)
        before_prepare = cmd(anchor, 'ideate', None, cid='ideate-before-disable-prepare')
        preflight = {**observation(hours=6), 'artifact_ref': SCHEDULER_REF}
        prepared, receipt = apply(anchor,
            cmd(anchor, 'cultivation_schedule_prepare', None,
                {'generation': effect['generation'], 'scheduler_ref': SCHEDULER_REF}),
            CURATOR, replace(facts, cultivation={'snapshot': deepcopy(EMPTY),
                                               'scheduler': preflight}))
        self.assertTrue(preflight['enabled'])
        self.assertFalse(receipt['response']['enabled'])
        self.assertIsNone(receipt['response']['hours'])
        self.assert_rejected_pure(prepared, before_prepare, W1, facts)
        # Parallel ideation remains authorized when freshly considered; the
        # disabled intent must not be mistaken for an enabled scheduling event.
        fresh, _ = apply(prepared,
            cmd(prepared, 'ideate', None, cid='fresh-after-disable-prepare'), W1, facts)
        self.assertEqual(fresh['approval_gate']['status'], 'preparing_proposal')
        self.assert_replay(anchor, fresh)

        before_ack = cmd(prepared, 'ideate', None, cid='ideate-before-disable-ack')
        disabled = {**observation(enabled=False, hours=6), 'artifact_ref': SCHEDULER_REF}
        acknowledged, receipt = apply(prepared,
            cmd(prepared, 'cultivation_schedule_ack', None,
                {'generation': effect['generation'], 'scheduler_ref': SCHEDULER_REF}),
            CURATOR, replace(facts, cultivation={'snapshot': deepcopy(EMPTY),
                                               'scheduler': disabled}))
        self.assertFalse(receipt['response']['stale'])
        self.assertEqual(acknowledged['_engine']['cultivation']['scheduler']['state'],
                         'idle-exhausted')
        self.assert_rejected_pure(acknowledged, before_ack, W1, facts)
        fresh, _ = apply(acknowledged,
            cmd(acknowledged, 'ideate', None, cid='fresh-after-disable-ack'), W1, facts)
        self.assertEqual(fresh['approval_gate']['status'], 'preparing_proposal')
        self.assert_replay(anchor, fresh)

    def test_inspection_crossing_requires_explicit_host_proof_and_unchanged_evidence(self):
        for change in ('historical-no-proof', 'declared-noop', 'new-method',
                       'review-request', 'assessment', 'amendment', 'experiment'):
            with self.subTest(change=change):
                anchor, tid = claim_maintenance(ready_science())
                command = cmd(anchor, 'claim', 'a')
                if change == 'historical-no-proof':
                    advanced, _ = finish_pass(anchor, tid, outcome='inspected')
                elif change == 'declared-noop':
                    advanced, _ = finish_pass(anchor, tid, outcome='no-op')
                else:
                    changes = {
                        'new-method': {'new_methods': [MREF]},
                        'review-request': {'review_requests': [(MREF, ['W2'])]},
                        'assessment': {'assessments': [{'method_ref': MREF}]},
                        'amendment': {'amendments': [{'relation': 'corrects-summary'}]},
                        'experiment': {'requests': [request()]},
                    }
                    advanced = inspected(anchor, tid, **changes[change])
                self.assert_rejected_pure(advanced, command, W1, FACT)
                # Rejection concerns stale evidence: a newly considered exact
                # claim remains eligible, without altering the original command.
                fresh = cmd(advanced, 'claim', 'a', cid='fresh-' + change)
                self.assertEqual(apply(advanced, fresh, W1, FACT)[1]['status'], 'accepted')

    def test_maintenance_crossing_requires_matching_accepted_embedded_receipt(self):
        anchor, tid = claim_maintenance(ready_science())
        command = cmd(anchor, 'claim', 'a')
        advanced = inspected(anchor, tid)
        event = advanced['_engine']['journal'][-1]
        for field, value in (('missing', None), ('status', 'rejected'),
                             ('fingerprint', 'wrong-fingerprint'),
                             ('revision', 0), ('worker_id', 'W2')):
            with self.subTest(field=field):
                corrupt = deepcopy(advanced)
                if field == 'missing': corrupt['_engine']['receipts'].pop(event['id'])
                else: corrupt['_engine']['receipts'][event['id']][field] = value
                self.assert_rejected_pure(corrupt, command, W1, FACT)

    def test_unrelated_fence_still_requires_a_fresh_resident_command(self):
        s = state()
        s['_engine']['attempt_mode'] = 'v4'
        anchor, receipt = apply(s, cmd(s, 'claim', 'a'), W1, FACT)
        command = cmd(anchor, 'claim', 'b', cid='claim-before-fence')
        later = replace(FACT, now='2026-11-15T07:01:00Z')
        fence = cmd(anchor, 'fence_stalled', 'a',
                    {'attempt_id': receipt['response']['attempt_id']})
        advanced, _ = apply(anchor, fence, W2, later)
        self.assert_rejected_pure(advanced, command, W3, later)
        fresh = cmd(advanced, 'claim', 'b', cid='claim-after-fence')
        self.assertEqual(apply(advanced, fresh, W3, later)[1]['status'], 'accepted')

    def test_claim_revalidates_current_capacity_and_resource_locks(self):
        anchor = advance(state())
        command = cmd(anchor, 'claim', 'c', cid='capacity-contender')
        advanced, _ = apply(anchor, cmd(anchor, 'claim', 'a'), W1, FACT)
        advanced, _ = apply(advanced, cmd(advanced, 'claim', 'b'), W2, FACT)
        with self.assertRaisesRegex(Rejected, 'Research capacity'):
            apply(advanced, command, W3, FACT)
        s = state()
        task(s, 'a')['resource_keys'] = task(s, 'b')['resource_keys'] = ['shared-fixture']
        anchor = advance(s)
        command = cmd(anchor, 'claim', 'b')
        advanced, _ = apply(anchor, cmd(anchor, 'claim', 'a', cid='resource-owner'), W1, FACT)
        with self.assertRaisesRegex(Rejected, 'Resource already leased'):
            apply(advanced, command, W2, FACT)

    def test_review_claim_preserves_contributor_exclusion_and_target_commit(self):
        s = ready_science()
        s, _ = apply(s, cmd(s, 'claim', 'a'), W1, FACT)
        s = finish(s)
        tid = next(t['id'] for t in s['tasks'] if t.get('target_task') == 'a')
        anchor = advance(s)
        advanced, _ = open_maintenance(anchor)
        for actor in (W1, W2):
            command = cmd(anchor, 'claim', tid, cid='review-' + actor.worker)
            if actor == W1:
                with self.assertRaisesRegex(Rejected, 'Self review'):
                    apply(advanced, command, actor, FACT)
            else:
                out, _ = self.assert_rebased(advanced, command, actor, FACT)
                self.assertEqual(task(out, tid)['target_commit'], REF['commit'])
                self.assert_replay(anchor, out)
                wrong = deepcopy(advanced)
                task(wrong, 'a')['result']['commit'] = '9' * 40
                self.assert_rejected_pure(wrong, command, actor, FACT)

    def test_same_task_claim_and_same_actor_advance_are_not_unrelated(self):
        anchor = advance(state())
        command = cmd(anchor, 'claim', 'a', cid='losing-claim')
        won, _ = apply(anchor, cmd(anchor, 'claim', 'a', cid='winning-claim'), W2, FACT)
        self.assert_rejected_pure(won, command, W1, FACT)
        own = advance(anchor, worker=W1)
        self.assert_rejected_pure(own, command, W1, FACT)

    def test_scientific_completion_cannot_be_crossed_even_on_another_task(self):
        s = advance(state())
        anchor, _ = apply(s, cmd(s, 'claim', 'a'), W1, FACT)
        command = cmd(anchor, 'claim', 'b', cid='claim-before-new-evidence')
        advanced = finish(anchor)
        self.assert_rejected_pure(advanced, command, W2, FACT)

    def test_completion_survives_maintenance_without_changing_immutable_result(self):
        anchor = ready_science()
        anchor, _ = apply(anchor, cmd(anchor, 'claim', 'a'), W1, FACT)
        command, facts = science_completion(anchor)
        advanced, tid = claim_maintenance(anchor)
        out, _ = self.assert_rebased(advanced, command, W1, facts)
        self.assertEqual(task(out, 'a')['result']['commit'], REF['commit'])
        self.assertEqual(task(out, tid)['status'], 'running')
        self.assertEqual(sum(t.get('target_task') == 'a' for t in out['tasks']), 1)
        self.assertEqual(sum(e['kind'] == 'ProjectFindingBundle'
                             for e in out['_engine']['outbox']), 1)
        self.assert_replay(anchor, out)
        changed = deepcopy(command)
        changed['data']['artifact']['commit'] = '8' * 40
        self.assert_rejected_pure(out, changed, W1, facts)

    def test_rebased_completion_still_requires_owner_generation_lease_and_artifact(self):
        s = ready_science()
        anchor, _ = apply(s, cmd(s, 'claim', 'a'), W1, FACT)
        command, facts = science_completion(anchor)
        advanced, _ = open_maintenance(anchor)
        for change in ('token', 'generation', 'expiry', 'artifact', 'bundle', 'ref'):
            with self.subTest(change=change):
                c, f = deepcopy(command), facts
                if change == 'token': c['lease_token'] = 'wrong-owner-fixture'
                elif change == 'generation': c['generation'] += 1
                elif change == 'expiry': f = replace(f, now='2026-11-15T06:00:00Z')
                elif change == 'artifact': f = replace(f, artifact=None)
                elif change == 'bundle':
                    f = replace(f, artifact={**f.artifact, 'bundle_validated': False})
                else: c['data']['artifact']['commit'] = '8' * 40
                self.assert_rejected_pure(advanced, c, W1, f)

    def test_heartbeat_and_checkpoint_cross_curator_activity_and_replay(self):
        for kind in ('heartbeat', 'checkpoint'):
            with self.subTest(kind=kind):
                s = ready_science()
                s['_engine']['attempt_mode'] = 'v4'
                anchor, receipt = apply(s, cmd(s, 'claim', 'a'), W1, FACT)
                aid = receipt['response']['attempt_id']
                command = cmd(anchor, kind, 'a')
                command['attempt_id'] = aid
                facts = FACT
                if kind == 'checkpoint':
                    ref = {'branch': 'research/factory-work', 'commit': 'c' * 40,
                           'path': 'lab/factory/work/a/run/checkpoints/1.json'}
                    command['data'] = {'artifact': ref}
                    facts = replace(FACT, checkpoint={
                        'ref': ref, **ref, 'task_id': 'a', 'attempt_id': aid,
                        'stage': 1, 'progress_summary': 'Preserved exact partial derivation',
                        'remaining_work': 'Independent finite controls remain',
                        'contributors': ['W1']})
                advanced, _ = claim_maintenance(anchor)
                out, _ = self.assert_rebased(advanced, command, W1, facts)
                self.assert_replay(anchor, out)
                if kind == 'checkpoint':
                    self.assertEqual(len(task(out, 'a')['attempts_v4'][0]['checkpoints']), 1)

    def test_atomic_planner_enqueue_and_decision_cross_maintenance(self):
        for kind in ('enqueue', 'decision'):
            with self.subTest(kind=kind):
                s = planner.claimed()
                facts = planner.facts(artifact=deepcopy(planner.ARTIFACT))
                if kind == 'decision':
                    task(s, planner.TID)['kind'] = 'synthesis'
                    facts.artifact.update(no_continuation=True, packet_paths=[])
                s = install_on(s, facts)
                anchor = advance(s, facts, W3)
                command = planner.owned_command(anchor, kind)
                command['data'] = {'finalize': True, 'artifact': planner.REF}
                if kind == 'enqueue': command['data']['tasks'] = [deepcopy(planner.CHILD)]
                else: command['data']['action'] = 'stop'
                advanced, _ = claim_maintenance(anchor, facts)
                out, _ = self.assert_rebased(advanced, command, planner.W2, facts)
                self.assertEqual(task(out, planner.TID)['status'], 'completed')
                self.assertIsNone(out['workers']['W2']['current_task'])
                if kind == 'enqueue':
                    self.assertEqual(task(out, planner.CHILD['id'])['parent_result_commits'],
                                     [planner.COMMIT])
                else:
                    self.assertEqual(question(out, 'gluing-adequacy')['status'], 'stopped')
                    self.assertEqual(len(question(out, 'gluing-adequacy')['decisions']), 1)
                self.assert_replay(anchor, out)

    def test_atomic_planner_revalidates_packet_identity_scope_and_finalization(self):
        for change in ('packet', 'run', 'scope', 'legacy-two-step'):
            with self.subTest(change=change):
                anchor = planner.claimed()
                command = planner.owned_command(anchor, 'enqueue')
                command['data'] = {'finalize': True, 'artifact': deepcopy(planner.REF),
                                   'tasks': [deepcopy(planner.CHILD)]}
                artifact = deepcopy(planner.ARTIFACT)
                if change == 'packet': command['data']['tasks'][0]['task'] = 'Missing frozen packet'
                elif change == 'run': artifact['run_id'] = 'different-run'
                elif change == 'scope': command['data']['tasks'][0]['question_id'] = 'unapproved'
                else: command['data']['finalize'] = False
                facts = planner.facts(artifact=artifact)
                advanced = advance(anchor, facts, W1)
                self.assert_rejected_pure(advanced, command, planner.W2, facts)

    def test_parallel_ideation_and_proposal_cross_maintenance(self):
        for kind in ('ideate', 'propose'):
            with self.subTest(kind=kind):
                s, facts = setup()
                s = advance(s, facts)
                if kind == 'ideate':
                    anchor = s
                    command, verified = command_and_facts(begin(anchor, facts)[0])
                else:
                    anchor, _ = begin(s, facts)
                    command, verified = command_and_facts(propose(anchor, facts)[0])
                advanced, tid = claim_maintenance(anchor, facts)
                out, receipt = self.assert_rebased(advanced, command, W1, verified)
                self.assertEqual(out['_engine']['mode'], 'running')
                self.assertEqual(out['approval_gate']['status'],
                    'preparing_proposal' if kind == 'ideate' else 'awaiting_selection')
                obligations = (receipt['response']['background_obligations']
                    if kind == 'ideate' else out['approval_gate']['background_obligations'])
                self.assertIn(tid, [x['task_id'] for x in obligations])
                self.assertEqual(task(out, tid)['status'], 'running')
                self.assert_replay(anchor, out)

    def test_proposal_does_not_cross_new_graph_validation_experiment(self):
        s, facts = setup()
        s, tid = claim_maintenance(s, facts)
        anchor, _ = begin(s, facts)
        command, verified = command_and_facts(propose(anchor, facts)[0])
        advanced = inspected(anchor, tid, facts, requests=[request()])
        self.assertTrue(any(t['kind'] == 'research' and t['status'] == 'ready'
                            for t in advanced['tasks']))
        self.assert_rejected_pure(advanced, command, W1, verified)

    def test_proposal_rechecks_exhaustion_even_after_harmless_history(self):
        s, facts = setup()
        anchor, _ = begin(s, facts)
        command, verified = command_and_facts(propose(anchor, facts)[0])
        advanced, _ = open_maintenance(anchor, facts)
        for issue in ('unreviewed-science', 'armed-followon', 'late-evidence', 'health'):
            with self.subTest(issue=issue):
                blocked = deepcopy(advanced)
                if issue == 'unreviewed-science':
                    blocked['tasks'].append({'id': 'unreviewed-result', 'kind': 'research',
                        'question_id': 'q', 'status': 'completed', 'authored_by': ['W2'],
                        'result': {'commit': '9' * 40}})
                elif issue == 'armed-followon':
                    blocked['_engine']['deferred_followons'] = [{'status': 'armed'}]
                elif issue == 'late-evidence':
                    blocked['_engine']['outbox'].append({'kind': 'ReviewLateEvidence'})
                else: blocked['_engine']['health'] = 'needs_attention'
                self.assert_rejected_pure(blocked, command, W1, verified)

    def test_delegated_selection_crosses_maintenance_and_cannot_double_select(self):
        s, facts, _ = waiting()
        anchor = install_on(s, facts)
        command, verified = selection(anchor, facts)
        competitor, competing_facts = selection(anchor, facts, W3, cid='competing-resident')
        advanced, tid = claim_maintenance(anchor, facts)
        out, _ = self.assert_rebased(advanced, command, W2, verified)
        self.assertEqual(out['approval_gate']['approved_ids'], [A])
        self.assertEqual(sum(t.get('question_id') == AQ for t in out['tasks']), 1)
        self.assertEqual(task(out, tid)['status'], 'running')
        self.assert_rejected_pure(out, competitor, W3, competing_facts)
        self.assert_replay(anchor, out)

    def test_selection_requires_original_slate_and_current_open_standing_question(self):
        s, facts, _ = waiting()
        command, verified = selection(s, facts)
        advanced = advance(s, facts, W3)
        wrong = deepcopy(command)
        wrong['data']['proposal_commit'] = '9' * 40
        self.assert_rejected_pure(advanced, wrong, W2, verified)
        closed = deepcopy(verified.ideation_context)
        closed['questions'] = []
        self.assert_rejected_pure(advanced, command, W2,
                                 replace(verified, ideation_context=closed))

    def test_selection_can_use_fresh_registry_pin_with_same_open_question(self):
        s, facts, _ = waiting()
        command, verified = selection(s, facts)
        advanced = advance(s, facts, W3)
        current = deepcopy(verified.ideation_context)
        current['registry_ref']['commit'] = '9' * 40
        out, _ = self.assert_rebased(advanced, command, W2,
                                    replace(verified, ideation_context=current))
        self.assertEqual(out['_engine']['authorizations'][-1]['selection_registry_ref'],
                         current['registry_ref'])
        self.assert_replay(s, out)

    def test_projector_reconciliation_is_passive_for_claim_and_replay(self):
        s = ready_science()
        s, _ = apply(s, cmd(s, 'claim', 'a'), W1, FACT)
        anchor = finish(s)
        command = cmd(anchor, 'claim', 'b', cid='claim-after-projection')
        ref = gref(anchor)
        updates = plan(anchor, ref)
        self.assertTrue(updates)
        advanced, _ = apply(anchor,
            cmd(anchor, 'reconcile_outbox', None, {'graph_ref': ref, 'updates': updates}),
            PROJECTOR, replace(FACT, artifact={'graph_ref': ref}))
        out, _ = self.assert_rebased(advanced, command, W2, FACT)
        self.assert_replay(anchor, out)

    def test_history_context_hold_and_boundaries_fail_closed(self):
        anchor = advance(state())
        command = cmd(anchor, 'claim', 'a')
        for change in ('missing-base', 'gap', 'control', 'intake', 'pause-resume', 'future'):
            with self.subTest(change=change):
                facts = FACT
                if change == 'control':
                    facts = replace(FACT, control={**FACT.control, 'changed-policy': True})
                elif change == 'intake':
                    facts = replace(FACT, intake=FACT.intake + ({'id': 'new', 'intent': 'research'},))
                advanced = advance(anchor, facts, W2)
                altered = deepcopy(command)
                if change == 'missing-base': advanced['_engine']['journal'].pop(0)
                elif change == 'gap': advanced['_engine']['journal'].pop()
                elif change == 'future': altered['expected_revision'] = advanced['revision'] + 1
                elif change == 'pause-resume':
                    human = replace(FACT, user_decision={'decision_ref': 'fixture-user-pause'})
                    advanced, _ = apply(advanced, cmd(advanced, 'pause', None), HUMAN, human)
                    advanced, _ = apply(advanced, cmd(advanced, 'resume', None), HUMAN, human)
                self.assert_rejected_pure(advanced, altered, W1, facts)

    def test_window_boundary_is_bounded_without_rewriting_expected_revision(self):
        anchor = advance(state())
        command = cmd(anchor, 'claim', 'a')
        advanced = anchor
        for _ in range(32): advanced = advance(advanced, worker=W2)
        out, _ = self.assert_rebased(advanced, command, W1, FACT)
        self.assert_replay(anchor, out)
        self.assert_rejected_pure(advance(advanced, worker=W2), command, W1, FACT)

    def test_unclassified_completion_and_control_paths_remain_strict(self):
        s = state()
        s, _ = apply(s, cmd(s, 'claim', 'a'), W1, FACT)
        advanced = advance(s, worker=W2)
        for kind in ('fail', 'adopt_checkpoint', 'speculate', 'recover_complete',
                     'fence_stalled', 'effect_receipt', 'activate_followon'):
            with self.subTest(kind=kind):
                self.assert_rejected_pure(advanced, cmd(s, kind, 'a'), W1, FACT)
        anchor = advance(state())
        advanced = advance(anchor, worker=W2)
        for tid in ('p',):
            self.assert_rejected_pure(advanced, cmd(anchor, 'claim', tid), W1, FACT)
