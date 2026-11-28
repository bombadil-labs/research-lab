"""Standing delegation selects frozen slates; conditional work waits for review."""
from copy import deepcopy
from dataclasses import replace
from pathlib import Path
import sys
from unittest import TestCase
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
from machine import (apply, task, question, replay, Rejected, Principal, SCIENCE,
                     PARALLEL_PROPOSALS, BOUNDED_FOLLOWON, exhaustible)
from test_engine import FACT, W1, W2, HUMAN, cmd
from test_standing_questions import (API, REGISTER, MAIN, REGISTRY_PATH, REF,
                                     POLICY, evidence_state, proposal)
from standing_questions import capture_context, verify_proposal
import runner

A, B = 'RELAY26-A', 'RELAY26-B'
AQ, BQ = 'relay-a-source-audit', 'relay-b-quantifier-audit'
W3 = Principal('W3', 'worker')
AUTHORITY = 'chat:standing-bounded-proposal-selection'
REASON = 'Choose the smaller source audit because it resolves the first documented explanatory gap.'


def waiting():
    state = evidence_state()
    state['tasks'] = [t for t in state['tasks'] if t['kind'] not in SCIENCE or t['id'] == 'a']
    state['questions'][0]['status'] = 'stopped'
    control = deepcopy(POLICY)
    control['on_exhaustion']['proposal_preparation'] = PARALLEL_PROPOSALS
    control['proposal_selection'] = {'version': 1, 'enabled': True,
        'decision_ref': AUTHORITY, 'authorized_workers': ['W1', 'W2', 'W3']}
    api = API(state)
    facts = replace(FACT, control=control, ideation_context=capture_context(api, control))
    state, receipt = apply(state, cmd(state, 'ideate', None), W1, facts)
    ideator = task(state, receipt['response']['task_id'])
    slate = proposal(ideator)
    slate['options'][0].update(id=A, question_id=AQ)
    other = deepcopy(slate['options'][0])
    other.update(id=B, question_id=BQ, question='Can the exact quantifier relay be explained?',
                 first_test='Audit one source-pinned quantifier relay and stop on missing source access.')
    slate['options'].append(other)
    verified = verify_proposal(api, slate, ideator, state)
    state, _ = apply(state, cmd(state, 'propose', ideator['id'], {'artifact': REF}), W1,
        replace(facts, proposal={'ref': REF, 'option_ids': [A, B],
                                'options': slate['options'], **verified}))
    return state, facts, api


def selection(state, facts, worker=W2, *, option=A, cid='select-frozen-slate', extra=None):
    data = {'proposal_commit': REF['commit'], 'option_ids': [option], 'selection_reason': REASON}
    data.update(extra or {})
    command = cmd(state, 'select_proposal', None, data, cid=cid)
    source = {'branch': 'research/commands-' + worker.worker.lower(), 'commit': '6' * 40,
              'path': 'lab/factory/commands/2026-11-28/' + cid + '.json'}
    return command, replace(facts, command_ref=source)


def approved_a():
    state, facts, api = waiting()
    decision = {'decision_ref': 'chat:explicit-A', 'proposal_commit': REF['commit'], 'option_ids': [A]}
    state, _ = apply(state, cmd(state, 'approve', None,
        {'proposal_commit': REF['commit'], 'option_ids': [A]}), HUMAN,
        replace(facts, user_decision=decision))
    return state, facts, api


def arm(state, facts):
    data = {'proposal_commit': REF['commit'], 'option_id': B,
            'after_question_id': AQ, 'followon_policy': BOUNDED_FOLLOWON,
            'selection_reason': 'Retain the complementary frozen quantifier audit after the first reviewed source audit.'}
    decision = {'decision_ref': AUTHORITY, 'proposal_commit': REF['commit'],
                'option_ids': [B], 'after_question_id': AQ, 'followon_policy': BOUNDED_FOLLOWON}
    return apply(state, cmd(state, 'arm_followon', None, data), HUMAN,
                 replace(facts, user_decision=decision))


def close_a(state):
    state = deepcopy(state)
    question(state, AQ)['status'] = 'stopped'
    for item in state['tasks']:
        if item.get('question_id') == AQ:
            item.update(status='completed', owner=None, completed_at='2026-11-28T04:50:00Z',
                        result={'commit': '9' * 40, 'no_continuation': False})
    state['tasks'] += [
        {'id': 'audit-a', 'kind': 'research', 'question_id': AQ, 'status': 'completed',
         'authored_by': ['W1'], 'completed_at': '2026-11-28T05:00:00Z',
         'result': {'commit': 'a' * 40, 'report_path': 'lab/factory/work/audit-a/REPORT.md'}},
        {'id': 'audit-a-review', 'kind': 'review', 'question_id': AQ, 'status': 'completed',
         'authored_by': ['W2'], 'target_task': 'audit-a', 'target_commit': 'a' * 40,
         'completed_at': '2026-11-28T05:10:00Z',
         'result': {'commit': 'b' * 40, 'target_commit': 'a' * 40, 'scientific_verdict': 'narrow'}},
        {'id': 'audit-a-synthesis', 'kind': 'synthesis', 'question_id': AQ, 'status': 'completed',
         'authored_by': ['W3'], 'depends_on': ['audit-a-review'],
         'completed_at': '2026-11-28T05:15:00Z',
         'result': {'commit': 'c' * 40, 'no_continuation': True}}
    ]
    return state


def activate(state, facts, **extra):
    data = {'proposal_commit': REF['commit'], 'option_id': B, **extra}
    return apply(state, cmd(state, 'activate_followon', None, data), W3, facts)


class DelegatedSelection(TestCase):
    def test_exact_frozen_plan_and_truthful_delegation_provenance(self):
        state, facts, _ = waiting()
        baseline = deepcopy(state)
        command, facts = selection(state, facts)
        out, receipt = apply(state, command, W2, facts)
        option = state['approval_gate']['options'][0]
        plan = next(t for t in out['tasks'] if t.get('question_id') == AQ)
        self.assertEqual((plan['kind'], plan['status']), ('plan', 'ready'))
        self.assertEqual((plan['task'], plan['success'], plan['stop']),
                         (option['question'], option['first_test'], option['stop']))
        self.assertEqual(plan['frozen_option'], option)
        self.assertEqual(plan['origin'], 'delegated-proposal-selection')
        self.assertEqual(plan['standing_questions_ref'], state['approval_gate']['standing_questions_ref'])
        self.assertNotIn(BQ, [q['id'] for q in out['questions']])
        self.assertEqual(receipt['response']['selected_by'], 'W2')
        grant = out['_engine']['authorizations'][-1]
        self.assertEqual((grant['decision_ref'], grant['kind']), (AUTHORITY, 'delegated-proposal-selection'))
        self.assertEqual(grant['selection_registry_ref'], facts.ideation_context['registry_ref'])
        self.assertIn('NotifyDelegatedSelection', [e['kind'] for e in out['_engine']['outbox']])
        self.assertEqual(replay(baseline, out['_engine']['journal'][len(baseline['_engine']['journal']):],
                                out['_engine']['contexts']), out)
        self.assertEqual(apply(out, command, W2, facts), (out, receipt))

    def test_competing_selection_cannot_create_second_question(self):
        state, facts, _ = waiting()
        first, ff = selection(state, facts)
        competing, cf = selection(state, facts, W3, option=B, cid='competing-choice')
        out, _ = apply(state, first, W2, ff)
        with self.assertRaisesRegex(Rejected, 'Stale expected revision'):
            apply(out, competing, W3, cf)
        competing['expected_revision'] = out['revision']
        with self.assertRaisesRegex(Rejected, 'live new-research selection gate'):
            apply(out, competing, W3, cf)

    def test_policy_roles_source_lane_and_single_frozen_option_are_required(self):
        for case in ('disabled', 'absent', 'version', 'health', 'curator', 'visitor',
                     'wrong-lane', 'wrong-commit', 'multiple', 'unknown-option', 'scope-injection'):
            with self.subTest(case=case):
                state, facts, _ = waiting()
                actor = W2
                if case == 'disabled': facts.control['proposal_selection']['enabled'] = False
                if case == 'absent': facts.control.pop('proposal_selection')
                if case == 'version': facts.control['proposal_selection']['version'] = 2
                if case == 'health': actor = Principal('HEALTH', 'health')
                if case == 'curator': actor = Principal('CURATOR', 'maintenance')
                if case == 'visitor': actor = Principal('VISITOR-test', 'worker')
                command, facts = selection(state, facts, actor)
                if case == 'wrong-lane': facts.command_ref['branch'] = 'research/commands-w1'
                if case == 'wrong-commit': command['data']['proposal_commit'] = '0' * 40
                if case == 'multiple': command['data']['option_ids'] = [A, B]
                if case == 'unknown-option': command['data']['option_ids'] = ['not-in-slate']
                if case == 'scope-injection': command['data']['first_test'] = 'Run a new experiment'
                with self.assertRaises(Rejected): apply(state, command, actor, facts)

    def test_source_slate_and_current_open_register_are_both_required(self):
        for case in ('no-completed-source', 'registry-pin', 'no-synthesis', 'closed-current-question'):
            with self.subTest(case=case):
                state, facts, _ = waiting()
                if case == 'no-completed-source':
                    next(t for t in state['tasks'] if t['kind'] == 'ideate')['status'] = 'cancelled'
                if case == 'registry-pin': state['approval_gate']['standing_questions_ref']['commit'] = '8' * 40
                if case == 'no-synthesis': state['approval_gate'].pop('standing_synthesis')
                if case == 'closed-current-question':
                    facts = replace(facts, ideation_context=deepcopy(facts.ideation_context))
                    facts.ideation_context['questions'][0]['id'] = 'different-open-question'
                command, facts = selection(state, facts)
                with self.assertRaises(Rejected): apply(state, command, W2, facts)

    def test_pause_disabled_health_science_intake_and_budget_gates_remain(self):
        for case in ('paused', 'disabled-lab', 'health', 'science', 'intake', 'capacity'):
            with self.subTest(case=case):
                state, facts, _ = waiting()
                if case == 'paused': state['_engine']['mode'] = 'paused'
                if case == 'disabled-lab': facts.control['enabled'] = False
                if case == 'health': state['_engine']['health'] = 'needs_attention'
                if case == 'science': state['tasks'].append({'id': 'pending', 'kind': 'research', 'status': 'ready'})
                if case == 'intake': facts = replace(facts, intake=({'id': 'new', 'intent': 'research'},))
                if case == 'capacity':
                    state['questions'] += [{'id': 'busy-' + str(i), 'status': 'ready'} for i in range(4)]
                command, facts = selection(state, facts)
                with self.assertRaises(Rejected): apply(state, command, W2, facts)
        state, facts, _ = waiting()
        state['questions'] += [{'id': 'closed-' + str(i), 'status': 'completed'} for i in range(4)]
        command, facts = selection(state, facts)
        self.assertEqual(apply(state, command, W2, facts)[1]['status'], 'accepted')

    def test_host_reads_fresh_register_and_planner_can_enqueue_frozen_first_unit(self):
        state, facts, api = waiting()
        command, facts = selection(state, facts)
        api.head_calls.clear()
        with patch('runner.now', return_value=FACT.now):
            verified = runner.host_facts(api, command, state, facts.control, facts.command_ref)
        self.assertEqual(api.head_calls, ['main'])
        self.assertEqual(verified.ideation_context['registry_ref']['commit'], MAIN)
        out, _ = apply(state, command, W2, verified)
        plan = next(t for t in out['tasks'] if t.get('question_id') == AQ)
        out, _ = apply(out, cmd(out, 'claim', plan['id']), W3, facts)
        child = {'id': 'bounded-first-audit', 'kind': 'research', 'question_id': AQ,
                 'origin': 'continuation', 'lineage_reason': 'Execute only the frozen first source audit.',
                 'dedupe_key': 'bounded-audit', 'task': plan['success'],
                 'success': 'Report the exact source trace or an honest source-access stop.', 'stop': plan['stop']}
        out, _ = apply(out, cmd(out, 'enqueue', plan['id'], {'tasks': [child]}), W3, facts)
        self.assertIn(plan['id'], task(out, child['id'])['depends_on'])

    def test_selection_outbox_uses_actual_authorization_without_claiming_delivery(self):
        from outbox_reconcile import plan
        from test_outbox_reconcile_portfolio import gref
        state, facts, _ = waiting()
        command, facts = selection(state, facts)
        state, _ = apply(state, command, W2, facts)
        updates = {u['effect_id']: u for u in plan(state, gref(state))}
        for effect in state['_engine']['outbox']:
            if effect['kind'] == 'NotifyProposal':
                self.assertEqual(updates[effect['id']]['status'], 'superseded')
                self.assertEqual(updates[effect['id']]['delivery_verification'], 'unknown')
            if effect['kind'] == 'ActivateApprovedOptions':
                self.assertEqual(updates[effect['id']]['status'], 'verified')
            if effect['kind'] == 'NotifyDelegatedSelection':
                self.assertNotIn(effect['id'], updates)

    def test_archived_ideator_hydrates_for_selection_and_preserves_new_provenance(self):
        from state_store import pack, unpack
        state, facts, _ = waiting()
        manifest, objects = pack(state)
        self.assertTrue(any(t.get('_archive') and t['kind'] == 'ideate' for t in manifest['tasks']))
        hydrated = unpack(manifest, objects.get)
        command, facts = selection(hydrated, facts)
        out, _ = apply(hydrated, command, W2, facts)
        manifest, objects = pack(out)
        self.assertEqual(unpack(manifest, objects.get), out)


class BoundedFollowon(TestCase):
    def test_arm_defers_b_and_reviewed_negative_a_activates_exact_generic_plan(self):
        from state_store import pack, unpack
        state, facts, _ = approved_a()
        baseline = deepcopy(state)
        state, _ = arm(state, facts)
        self.assertEqual(replay(baseline, state['_engine']['journal'][len(baseline['_engine']['journal']):],
                                state['_engine']['contexts']), state)
        record = state['_engine']['deferred_followons'][-1]
        self.assertEqual(record['followon_policy'], BOUNDED_FOLLOWON)
        self.assertNotIn(BQ, [q['id'] for q in state['questions']])
        with self.assertRaises(Rejected): activate(state, facts)
        with self.assertRaises(Rejected): exhaustible(state, facts, parallel=True)
        state = close_a(state)
        manifest, objects = pack(state)
        state = unpack(manifest, objects.get)
        baseline = deepcopy(state)
        out, _ = activate(state, facts)
        plan = next(t for t in out['tasks'] if t.get('question_id') == BQ)
        option = record['option']
        self.assertEqual((plan['task'], plan['success'], plan['stop']),
                         (option['question'], option['first_test'], option['stop']))
        self.assertNotIn('Mori', plan['task'] + plan['success'])
        self.assertEqual(plan['origin'], 'bounded-proposal-followon')
        self.assertEqual(plan['standing_questions_ref'], record['standing_questions_ref'])
        self.assertEqual(plan['expected_insight'], option['expected_insight'])
        self.assertEqual(plan['prerequisite_handoff']['reviewed_task_ids'], ['audit-a-review'])
        self.assertEqual(out['_engine']['authorizations'][-1]['kind'], 'bounded-conditional-followon')
        self.assertEqual(replay(baseline, out['_engine']['journal'][len(baseline['_engine']['journal']):],
                                out['_engine']['contexts']), out)
        manifest, objects = pack(out)
        self.assertEqual(unpack(manifest, objects.get), out)

    def test_wrong_prerequisite_or_missing_exact_conditional_authority_cannot_arm(self):
        state, facts, _ = approved_a()
        for case in ('different-slate', 'different-question', 'missing-policy-binding', 'worker'):
            with self.subTest(case=case):
                data = {'proposal_commit': REF['commit'], 'option_id': B, 'after_question_id': AQ,
                        'followon_policy': BOUNDED_FOLLOWON, 'selection_reason': REASON}
                decision = {'decision_ref': AUTHORITY, 'proposal_commit': REF['commit'], 'option_ids': [B],
                            'after_question_id': AQ, 'followon_policy': BOUNDED_FOLLOWON}
                invalid = deepcopy(state)
                if case == 'different-slate': invalid['_engine']['authorizations'][-1]['proposal_commit'] = 'e' * 40
                if case == 'different-question': data['after_question_id'] = decision['after_question_id'] = 'q'
                if case == 'missing-policy-binding': decision.pop('followon_policy')
                with self.assertRaises(Rejected):
                    apply(invalid, cmd(invalid, 'arm_followon', None, data), W2 if case == 'worker' else HUMAN,
                          replace(facts, user_decision=decision))

    def test_exact_review_latest_synthesis_and_unresolved_scientific_debt_block_b(self):
        state, facts, _ = approved_a()
        state, _ = arm(state, facts)
        closed = close_a(state)
        for case in ('self-review', 'wrong-target-task', 'wrong-target-result', 'invalid-review-verdict',
                     'newer-review', 'newer-nonterminal-synthesis', 'no-review-dependency',
                     'late-evidence', 'decomposition', 'plan-only', 'paused', 'disabled', 'health'):
            with self.subTest(case=case):
                changed = deepcopy(closed)
                current_facts = facts
                review = task(changed, 'audit-a-review')
                if case == 'self-review': review['authored_by'] = ['W1']
                if case == 'wrong-target-task': review['target_task'] = 'a'
                if case == 'wrong-target-result': review['result']['target_commit'] = 'e' * 40
                if case == 'invalid-review-verdict': review['result']['scientific_verdict'] = 'unverified'
                if case == 'newer-review': review['completed_at'] = '2026-11-28T05:20:00Z'
                if case == 'newer-nonterminal-synthesis':
                    later = deepcopy(task(changed, 'audit-a-synthesis'))
                    later.update(id='later-synthesis', completed_at='2026-11-28T05:30:00Z')
                    later['result']['no_continuation'] = False
                    changed['tasks'].append(later)
                if case == 'no-review-dependency': task(changed, 'audit-a-synthesis')['depends_on'] = []
                if case in {'late-evidence', 'decomposition'}:
                    changed['_engine']['outbox'].append({'kind': 'ReviewLateEvidence' if case == 'late-evidence' else 'DecompositionNeeded',
                                                        'payload': {'task_id': 'audit-a'}})
                if case == 'plan-only': changed['tasks'] = [t for t in changed['tasks'] if t['id'] != 'audit-a']
                if case == 'paused': changed['_engine']['mode'] = 'paused'
                if case == 'disabled': current_facts = replace(facts, control={**facts.control, 'enabled': False})
                if case == 'health': changed['_engine']['health'] = 'needs_attention'
                with self.assertRaises(Rejected): activate(changed, current_facts)
        closed['_engine']['outbox'].append({'kind': 'ReviewLateEvidence', 'payload': {'task_id': 'unrelated'}})
        # A faithful reviewed stop is legitimate negative evidence, not a review bypass.
        task(closed, 'audit-a-review')['result']['scientific_verdict'] = 'blocked'
        self.assertEqual(activate(closed, facts)[1]['status'], 'accepted')

    def test_composite_slate_identity_and_capacity_protect_activation(self):
        state, facts, _ = approved_a()
        state, _ = arm(state, facts)
        state = close_a(state)
        for data in ({'option_id': B}, {'option_id': B, 'proposal_commit': 'e' * 40}):
            with self.assertRaises(Rejected):
                apply(state, cmd(state, 'activate_followon', None, data), W3, facts)
        older = deepcopy(state['_engine']['deferred_followons'][0])
        older.update(proposal_commit='e' * 40, status='activated')
        state['_engine']['deferred_followons'].insert(0, older)
        self.assertEqual(activate(state, facts)[1]['status'], 'accepted')
        state['questions'] += [{'id': 'busy-' + str(i), 'status': 'ready'} for i in range(4)]
        with self.assertRaisesRegex(Rejected, 'Active question capacity'): activate(state, facts)

    def test_frontdesk_host_binds_new_policy_prerequisite_without_changing_legacy_contract(self):
        from test_frontdesk import AdminAPI
        from frontdesk import run, COORD, POOL
        state, facts, _ = approved_a()
        data = {'proposal_commit': REF['commit'], 'option_id': B, 'after_question_id': AQ,
                'followon_policy': BOUNDED_FOLLOWON, 'selection_reason': REASON}
        auth = {'schema': 'lab-frontdesk-authorization-v1', 'id': 'arm-bounded-b',
                'user_decision_ref': AUTHORITY, 'user_words': 'Choose bounded proposals and continue automatically.',
                'command': {'schema': 'lab-command-v1', 'id': 'frontdesk:arm-bounded-b',
                            'type': 'arm_followon', 'expected_revision': state['revision'], 'data': data}}
        api = AdminAPI(auth)
        api.data[(COORD, POOL)] = state
        api.data[('main', 'lab/factory/CONTROL.json')] = facts.control
        self.assertEqual(run(api)[0]['status'], 'accepted')
        record = api.data[(COORD, POOL)]['_engine']['deferred_followons'][0]
        self.assertEqual(record['after_question_id'], AQ)
        self.assertEqual(record['followon_policy'], BOUNDED_FOLLOWON)
