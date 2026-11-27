"""Proposal preparation must neither starve on housekeeping nor grant science."""
from copy import deepcopy
from dataclasses import replace
from unittest import TestCase

from test_engine import FACT, HUMAN, W1, W2, HEALTH, cmd
from test_cultivation import installed, open_claim, CURATOR, MREF
from machine import (apply, task, Rejected, replay, Principal, SCIENCE,
                     PARALLEL_PROPOSALS, exhaustible)
import cultivation as cv

W3 = Principal('W3', 'worker')
REF = {'branch':'research/project-coordination', 'commit':'f'*40,
       'report_path':'lab/factory/proposals/next/run/PROPOSALS.md',
       'result_path':'lab/factory/proposals/next/run/PROPOSALS.json'}
PROPOSAL = {'ref':REF, 'option_ids':['NEXT'], 'options':[
    {'id':'NEXT', 'question_id':'next-question', 'question':'A bounded new question',
     'first_test':'One frozen discriminating check', 'stop':'Stop on no leverage'}]}


def setup():
    state = installed()
    # This fixture has terminal synthesis but no scientific results; individual
    # tests add exact result/review pairs to exercise the science boundary.
    state['tasks'] = [t for t in state['tasks'] if t['kind'] not in SCIENCE]
    control = deepcopy(FACT.control)
    control['on_exhaustion'] = {'proposal_preparation':PARALLEL_PROPOSALS}
    control['budgets']['max_running_maintenance_tasks'] = 1
    facts = replace(FACT, control=control)
    state['tasks'].append(cv.new_task('method-pending', 'review',
        status='needs_recovery', nonexperimental=True, target_methods=[MREF],
        target_commit=MREF['commit'], target_authors=['W2']))
    return state, facts


def begin(state, facts, worker=W1):
    return apply(state, cmd(state, 'ideate', None), worker, facts)


def propose(state, facts, worker=W1):
    tid = state['approval_gate']['task_id']
    return apply(state, cmd(state, 'propose', tid, {'artifact':REF}), worker,
                 replace(facts, proposal=PROPOSAL))


class ParallelIdeation(TestCase):
    def test_background_progress_and_visible_obligations(self):
        state, facts = setup()
        state, maintenance = open_claim(state)
        anchor = deepcopy(state)
        prepared, receipt = begin(state, facts)
        self.assertEqual(prepared['_engine']['mode'], 'running')
        self.assertEqual(prepared['approval_gate']['status'], 'preparing_proposal')
        self.assertEqual({x['task_id'] for x in receipt['response']['background_obligations']},
                         {'method-pending', maintenance})
        self.assertEqual(task(prepared, maintenance), task(state, maintenance))
        self.assertEqual(task(prepared, 'method-pending')['status'], 'needs_recovery')
        waiting, _ = propose(prepared, facts)
        self.assertEqual(waiting['_engine']['mode'], 'running')
        self.assertEqual(waiting['approval_gate']['status'], 'awaiting_selection')
        self.assertEqual(waiting['approval_gate']['scope'], 'new-research')
        added_effects = waiting['_engine']['outbox'][len(anchor['_engine']['outbox']):]
        self.assertEqual([e['kind'] for e in added_effects], ['NotifyProposal'])
        self.assertEqual(replay(anchor,
            waiting['_engine']['journal'][len(anchor['_engine']['journal']):],
            waiting['_engine']['contexts']), waiting)
        # Background work keeps its actual lease and can make progress.
        after, _ = apply(waiting, cmd(waiting, 'heartbeat', maintenance), CURATOR, facts)
        self.assertEqual(task(after, maintenance)['status'], 'running')

    def test_legacy_gate_remains_strict_without_opt_in(self):
        state, _ = setup()
        with self.assertRaisesRegex(Rejected, 'cultivation must finish'):
            begin(state, FACT)

    def test_singleton_persists_through_preparation_and_selection(self):
        state, facts = setup()
        state, _ = begin(state, facts)
        for snapshot in (state, propose(state, facts)[0]):
            with self.assertRaisesRegex(Rejected, 'slate already exists'):
                begin(snapshot, facts, W3)

    def test_nonbackground_obligations_still_block_admission(self):
        for kind in ('research', 'discovery', 'synthesis', 'plan', 'review', 'reconcile'):
            with self.subTest(kind=kind):
                state, facts = setup()
                state['tasks'].append(cv.new_task('unfinished', kind, status='needs_recovery'))
                with self.assertRaisesRegex(Rejected, 'not exhaustion'):
                    begin(state, facts)
        for mutation in ('experimental-method-review', 'ordinary-source-review', 'wrong-project'):
            with self.subTest(mutation=mutation):
                state, facts = setup()
                review = task(state, 'method-pending')
                if mutation == 'experimental-method-review': review['nonexperimental'] = False
                if mutation == 'ordinary-source-review': review['target_task'] = 'real-science'
                if mutation == 'wrong-project': review['question_id'] = 'q'
                with self.assertRaisesRegex(Rejected, 'not exhaustion'):
                    begin(state, facts)

    def test_science_needs_exact_independent_review(self):
        state, facts = setup()
        science = cv.new_task('actual-science', 'research', status='completed',
            authored_by=['W1'], result={'commit':'a'*40, 'contributors':['W1']})
        state['tasks'].append(science)
        with self.assertRaisesRegex(Rejected, 'Unreviewed scientific'):
            begin(state, facts)
        review = cv.new_task('actual-review', 'review', status='completed',
            authored_by=['W2'], target_task=science['id'], target_commit='a'*40,
            result={'commit':'b'*40, 'target_commit':'a'*40,
                    'contributors':['W2'], 'scientific_verdict':'narrow'})
        state['tasks'].append(review)
        self.assertEqual(begin(state, facts)[1]['status'], 'accepted')
        for field, value in (('target_commit', 'c'*40), ('authored_by', ['W1'])):
            invalid = deepcopy(state)
            task(invalid, review['id'])[field] = value
            with self.assertRaisesRegex(Rejected, 'Unreviewed scientific'):
                begin(invalid, facts)

    def test_intake_followons_and_scientific_uncertainty_still_block(self):
        for case in ('intake', 'followon', 'health', 'late-evidence'):
            with self.subTest(case=case):
                state, facts = setup()
                if case == 'intake':
                    facts = replace(facts, intake=({'id':'new-intake', 'intent':'research'},))
                if case == 'followon': state['_engine']['deferred_followons'] = [{'status':'armed'}]
                if case == 'health': state['_engine']['health'] = 'needs_attention'
                if case == 'late-evidence': state['_engine']['outbox'].append({'kind':'ReviewLateEvidence'})
                with self.assertRaises(Rejected): begin(state, facts)

    def test_new_science_blocks_finalization_and_manual_pause_prevails(self):
        state, facts = setup()
        state, _ = begin(state, facts)
        for case in ('new-science', 'paused', 'disabled'):
            with self.subTest(case=case):
                changed = deepcopy(state)
                changed_facts = facts
                if case == 'new-science': changed['tasks'].append(cv.new_task('new-science', 'research'))
                if case == 'paused': changed['_engine']['mode'] = 'paused'
                if case == 'disabled': changed_facts = replace(facts, control={**facts.control, 'enabled':False})
                before = deepcopy(changed)
                with self.assertRaises(Rejected): propose(changed, changed_facts)
                self.assertEqual(before, changed)

    def test_pending_slate_grants_no_science_and_exact_user_selection_is_required(self):
        state, facts = setup()
        state, _ = begin(state, facts)
        state, _ = propose(state, facts)
        self.assertNotIn('next-question', [q['id'] for q in state['questions']])
        decision = {'decision_ref':'actual-user-message', 'proposal_commit':REF['commit'],
                    'option_ids':['NEXT']}
        command = cmd(state, 'approve', None,
                      {'proposal_commit':REF['commit'], 'option_ids':['NEXT']})
        for actor, user_decision in ((W1, decision), (HUMAN, {**decision, 'proposal_commit':'a'*40}),
                                     (HUMAN, {**decision, 'option_ids':['OTHER']})):
            with self.assertRaises(Rejected):
                apply(state, command, actor, replace(facts, user_decision=user_decision))
        approved, _ = apply(state, command, HUMAN, replace(facts, user_decision=decision))
        self.assertEqual(approved['approval_gate']['status'], 'approved')
        self.assertEqual([t['kind'] for t in approved['tasks'] if t.get('question_id')=='next-question'],
                         ['plan'])
        self.assertEqual(task(approved, 'method-pending')['status'], 'needs_recovery')

    def test_authorized_graph_work_can_run_while_new_agenda_awaits_selection(self):
        state, facts = setup()
        state, _ = begin(state, facts)
        state, _ = propose(state, facts)
        state['tasks'].append(cv.new_task('existing-graph-check', 'research'))
        running, _ = apply(state, cmd(state, 'claim', 'existing-graph-check'), W3, facts)
        self.assertEqual(task(running, 'existing-graph-check')['status'], 'running')
        self.assertEqual(running['approval_gate']['status'], 'awaiting_selection')

    def test_empty_ideator_recovery_keeps_same_gate_with_background_review(self):
        state, facts = setup()
        state['_engine']['attempt_mode'] = 'v4'
        state, receipt = begin(state, facts)
        tid = receipt['response']['task_id']
        owner = task(state, tid)['owner']
        command = cmd(state, 'fence_empty_ideation', tid,
            {'source_run_id':owner['run_id'], 'source_generation':owner['generation']})
        late = replace(facts, now='2026-11-15T08:00:00Z', artifact={
            'empty_ideation_namespace':{'task_id':tid, 'run_id':owner['run_id'], 'generation':1},
            'observed_commit':'e'*40})
        fenced, _ = apply(state, command, HEALTH, late)
        self.assertEqual(fenced['approval_gate']['status'], 'preparing_proposal')
        retry = cmd(fenced, 'resume_ideation', tid)
        retry['run_id'] = 'fresh-proposal-attempt'
        resumed, _ = apply(fenced, retry, W3, replace(late, lease_token='new-owner'))
        self.assertEqual(resumed['_engine']['mode'], 'running')
        self.assertEqual(resumed['approval_gate']['task_id'], tid)
        self.assertEqual(task(resumed, tid)['owner']['worker_id'], 'W3')
        self.assertEqual(len([t for t in resumed['tasks'] if t['kind']=='ideate']), 1)
        self.assertEqual(replay(state,
            resumed['_engine']['journal'][len(state['_engine']['journal']):],
            resumed['_engine']['contexts']), resumed)

    def test_original_admission_contract_survives_configuration_change(self):
        state, facts = setup()
        state, _ = begin(state, facts)
        result, _ = propose(state, replace(facts, control=FACT.control))
        self.assertEqual(result['_engine']['mode'], 'running')
        self.assertEqual(result['approval_gate']['status'], 'awaiting_selection')

    def test_new_synthesis_can_finish_without_publication_deadlock(self):
        from machine import resources
        state, facts = setup()
        state, receipt = begin(state, facts)
        self.assertEqual(resources(task(state, receipt['response']['task_id'])), {'ideation'})
        state['tasks'].append(cv.new_task('new-graph-synthesis', 'synthesis'))
        state, _ = apply(state, cmd(state, 'claim', 'new-graph-synthesis'), W3, facts)
        self.assertEqual(task(state, 'new-graph-synthesis')['status'], 'running')
        with self.assertRaisesRegex(Rejected, 'not exhaustion'): propose(state, facts)
        artifact = {'ref':REF, 'evidence_class':'reviewed-synthesis', 'no_continuation':True}
        state, _ = apply(state, cmd(state, 'complete', 'new-graph-synthesis', {'artifact':REF}),
                         W3, replace(facts, artifact=artifact))
        waiting, _ = propose(state, facts)
        self.assertEqual(waiting['approval_gate']['status'], 'awaiting_selection')

    def test_only_explicit_preimport_review_link_can_supply_missing_legacy_field(self):
        from standing_questions import independent_review
        state, facts = setup()
        state['_engine']['anchor'] = {'blob':'e'*40, 'imported_at':'2026-11-15T04:10:47Z'}
        science = cv.new_task('old-science', 'research', status='completed',
            authored_by=['W2'], completed_at='2026-11-14T23:56:33Z',
            result={'commit':'a'*40, 'review_task':'old-review'})
        review = cv.new_task('old-review', 'review', status='completed',
            authored_by=['W3'], target_authors=['W2'], target_task=science['id'],
            target_commit='a'*40, completed_at='2026-11-15T01:26:00Z',
            result={'commit':'b'*40, 'scientific_verdict':'narrow'})
        state['tasks'] += [science, review]
        self.assertFalse(independent_review(science, review))
        self.assertTrue(independent_review(science, review, state))
        self.assertEqual(begin(state, facts)[1]['status'], 'accepted')
        for case in ('post-import', 'conflicting-result', 'null-result', 'conflicting-task',
                     'self-review', 'missing-source-link', 'missing-anchor'):
            with self.subTest(case=case):
                invalid = deepcopy(state)
                target = task(invalid, 'old-review')
                if case == 'post-import': target['completed_at'] = '2026-11-15T05:00:00Z'
                if case == 'conflicting-result': target['result']['target_commit'] = 'c'*40
                if case == 'null-result': target['result']['target_commit'] = None
                if case == 'conflicting-task': target['target_commit'] = 'c'*40
                if case == 'self-review': target['authored_by'] = ['W2']
                if case == 'missing-source-link': del task(invalid, 'old-science')['result']['review_task']
                if case == 'missing-anchor': invalid['_engine']['anchor'] = {}
                with self.assertRaisesRegex(Rejected, 'Unreviewed scientific'):
                    begin(invalid, facts)

    def test_fresh_visitor_admission_continues_during_preparation_and_selection(self):
        from test_visitors import swarm_setup, swarm_admit
        for published in (False, True):
            with self.subTest(published=published):
                state, facts = setup()
                visitor_state, visitor_facts = swarm_setup()
                control = deepcopy(facts.control)
                control['visitor_policy'] = visitor_facts.control['visitor_policy']
                control['budgets']['max_running_visitor_tasks'] = 3
                facts = replace(facts, control=control)
                state['_engine']['attempt_mode'] = 'v4'
                target = deepcopy(task(visitor_state, 'review-1'))
                target.update(question_id='graph-validation', nonexperimental=True)
                state['tasks'].append(target)
                state, _ = begin(state, facts)
                if published: state, _ = propose(state, facts)
                admitted, receipt = swarm_admit(state, facts, 1)
                self.assertEqual(receipt['status'], 'accepted')
                self.assertEqual(task(admitted, target['id'])['status'], 'running')
                self.assertEqual(admitted['_engine']['mode'], 'running')

    def test_archive_roundtrip_preserves_policy_and_proposal_obligations(self):
        from state_store import pack, unpack
        state, facts = setup()
        state, _ = begin(state, facts)
        state, _ = propose(state, facts)
        manifest, objects = pack(state)
        hydrated = unpack(manifest, lambda path:objects[path])
        self.assertEqual(hydrated, state)
        ideator = next(t for t in hydrated['tasks'] if t['kind']=='ideate')
        self.assertEqual(ideator['proposal_preparation'], PARALLEL_PROPOSALS)
        self.assertEqual(hydrated['approval_gate']['background_obligations'][0]['task_id'],
                         'method-pending')

    def test_notification_is_superseded_by_exact_selection_without_mode_change(self):
        from outbox_reconcile import plan
        from test_outbox_reconcile_portfolio import gref
        state, facts = setup()
        state, _ = begin(state, facts)
        state, _ = propose(state, facts)
        notification = next(e['id'] for e in state['_engine']['outbox'] if e['kind']=='NotifyProposal')
        self.assertNotIn(notification, [x['effect_id'] for x in plan(state, gref(state))])
        decision = {'decision_ref':'actual-user-message', 'proposal_commit':REF['commit'],
                    'option_ids':['NEXT']}
        state, _ = apply(state, cmd(state, 'approve', None,
            {'proposal_commit':REF['commit'], 'option_ids':['NEXT']}), HUMAN,
            replace(facts, user_decision=decision))
        update = next(x for x in plan(state, gref(state)) if x['effect_id']==notification)
        self.assertEqual(update['status'], 'superseded')
        self.assertEqual(update['delivery_verification'], 'unknown')
        self.assertEqual(state['_engine']['mode'], 'running')

    def test_projection_exposes_pending_selection_without_claiming_lab_pause(self):
        from runner import refresh_views, COORD
        state, facts = setup()
        state, _ = begin(state, facts)
        for t in state['tasks']:
            if t.get('kind')=='synthesis':t['result']['report_path']='lab/factory/old-synthesis.md'
        class API:
            def __init__(self):
                self.files = {('main','lab/factory/CONTROL.json'):facts.control,
                              (COORD,'lab/factory/STATE.json'):{'schema':'display'}}
            def json(self, branch, path):return deepcopy(self.files.get((branch,path))), 'old-sha'
            def put(self, branch, path, data, sha=None, message=''):
                self.files[(branch,path)] = deepcopy(data)
        api = API()
        refresh_views(api, state)
        display = api.files[(COORD,'lab/factory/STATE.json')]
        self.assertEqual(display['status'], 'running')
        self.assertIn('Preparing one proposal', display['summary'])
        state, _ = propose(state, facts)
        refresh_views(api, state)
        display = api.files[(COORD,'lab/factory/STATE.json')]
        self.assertEqual(display['proposal_gate']['status'], 'awaiting_selection')
        self.assertIn('NEXT', display['summary'])
        self.assertIn('continue', display['summary'])
        state['_engine']['mode'] = 'paused'
        refresh_views(api, state)
        display = api.files[(COORD,'lab/factory/STATE.json')]
        self.assertEqual(display['status'], 'paused')
        self.assertIn('paused by the user', display['summary'])
        self.assertNotIn('visitors continue', display['summary'])
        self.assertEqual(display['proposal_gate']['status'], 'awaiting_selection')
