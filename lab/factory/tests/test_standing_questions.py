"""Standing curiosities must produce grounded proposals, never silent research grants."""
from copy import deepcopy
from dataclasses import replace
import json
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

from test_engine import CONTROL, FACT, NOW, W1, HUMAN, cmd, exhausted
from machine import apply, replay, Rejected, task
from standing_questions import (REGISTRY_PATH, REGISTRY_SCHEMA, PROPOSAL_SCHEMA,
                                capture_context, validate_registry, verify_proposal)
import runner

MAIN = '1' * 40
RESEARCH = '2' * 40
REVIEW = '3' * 40
SYNTHESIS = '4' * 40
PROPOSAL = '5' * 40
POLICY = {**CONTROL, 'on_exhaustion': {'standing_questions_path': REGISTRY_PATH}}
REGISTER = {'schema': REGISTRY_SCHEMA, 'version': 1, 'proposal_only': True, 'questions': [
    {'id': 'SQ-RH', 'status': 'open', 'title': 'Understand the proof',
     'original_words': 'Human-grokkable understanding of the RH proof',
     'question': 'Which change of representation makes this step understandable?',
     'concepts': ['proof comprehension', 'representation change'], 'sources': []},
    {'id': 'SQ-PAUSED', 'status': 'paused', 'title': 'A paused curiosity',
     'original_words': 'A paused curiosity', 'question': 'What else might help?',
     'concepts': ['explanation'], 'sources': []}]}
REF = {'branch': runner.COORD, 'commit': PROPOSAL,
       'report_path': 'lab/factory/proposals/epoch/run/PROPOSALS.md',
       'result_path': 'lab/factory/proposals/epoch/run/PROPOSALS.json'}


def evidence_state():
    state = exhausted()
    source = task(state, 'a')
    source.update(authored_by=['W1'], result={
        'commit': RESEARCH, 'report_path': 'lab/factory/work/a/run/REPORT.md',
        'review_status': 'narrow'})
    state['tasks'].append({'id': 'a-review', 'kind': 'review', 'question_id': 'q',
        'status': 'completed', 'target_task': 'a', 'target_commit': RESEARCH,
        'target_authors': ['W1'], 'authored_by': ['W2'], 'result': {
            'commit': REVIEW, 'report_path': 'lab/factory/reviews/a-review/run/REPORT.md',
            'target_commit': RESEARCH, 'scientific_verdict': 'narrow',
            'narrative_verdict': 'faithful'}})
    task(state, 's')['result'] = {
        'commit': SYNTHESIS, 'report_path': 'lab/factory/decisions/s/run/REPORT.md',
        'no_continuation': True}
    return state


class API:
    def __init__(self, state=None):
        self.head_calls = []
        self.reads = []
        self.documents = {(MAIN, REGISTRY_PATH): deepcopy(REGISTER),
                          ('main', 'lab/factory/INBOX.json'): {'seeds': []}}
        for item in (state or evidence_state())['tasks']:
            result = item.get('result', {})
            if result.get('report_path'):
                self.documents[(result['commit'], result['report_path'])] = 'Admitted evidence.'

    def head(self, branch):
        self.head_calls.append(branch)
        return MAIN

    def json(self, commit, path):
        self.reads.append((commit, path))
        return deepcopy(self.documents.get((commit, path))), 'f' * 40

    def read(self, commit, path):
        return self.json(commit, path)


def admitted(state=None):
    state = state or evidence_state()
    api = API(state)
    context = capture_context(api, POLICY)
    facts = replace(FACT, control=POLICY, ideation_context=context)
    out, receipt = apply(state, cmd(state, 'ideate', None), W1, facts)
    return api, out, receipt['response']['task_id'], facts


def proposal(ideator):
    return {'schema': PROPOSAL_SCHEMA,
        'standing_questions_ref': deepcopy(ideator['ideation_context']['registry_ref']),
        'synthesis': {
            'summary': 'The bounded model explains one step but not composition.',
            'coverage': 'Reuse the admitted terminal synthesis; include its narrowed result and review.',
            'positive_findings': ['The local correspondence survives the specified control.'],
            'negative_findings': ['The claimed global correspondence failed.'],
            'remaining_gaps': ['No worked example shows the first obstructed composition.'],
            'evidence': [
                {'task_id': 'a', 'commit': RESEARCH, 'path': 'lab/factory/work/a/run/REPORT.md'},
                {'task_id': 'a-review', 'commit': REVIEW,
                 'path': 'lab/factory/reviews/a-review/run/REPORT.md'},
                {'task_id': 's', 'commit': SYNTHESIS, 'path': 'lab/factory/decisions/s/run/REPORT.md'}]},
        'options': [{'id': 'explain-obstruction', 'question_id': 'rh-obstruction-example',
            'question': 'Can one worked counterexample explain the obstruction?',
            'first_test': 'Trace the two declared maps on one source-defined example.',
            'stop': 'Stop if the example adds no explanatory distinction.',
            'standing_question_ids': ['SQ-RH'],
            'expected_insight': 'Show where the carried information ceases to suffice.',
            'difference_from_prior_work': 'Explain the known negative in a worked example; do not repeat the global claim.',
            'graph_contribution': 'A scoped obstruction annotation; no new mathematical equivalence.',
            'evidence_task_ids': ['a', 'a-review', 's']}]}


class StandingQuestions(TestCase):
    def test_authorized_agenda_is_valid_and_preserves_the_rh_question(self):
        root = Path(__file__).resolve().parents[1]
        registry = json.loads((root / 'STANDING_QUESTIONS.json').read_text())
        validate_registry(registry)
        self.assertEqual(registry['version'], 2)
        self.assertIs(registry['proposal_only'], True)
        questions = {q['id']: q for q in registry['questions']}
        self.assertEqual(set(questions), {'SQ-RH-UNDERSTANDING', 'SQ-CAPACITY-REPRESENTATION',
            'SQ-CONSTRUCTIVE-TRANSFER', 'SQ-GROOVY-DYNAMICS', 'SQ-DISCOVERY-UTILITY'})
        self.assertEqual(questions['SQ-RH-UNDERSTANDING']['original_words'],
                         'Human-grokkable understanding of the RH proof')
        control = json.loads((root / 'CONTROL.json').read_text())
        self.assertEqual(control['on_exhaustion']['standing_questions_path'], REGISTRY_PATH)

    def test_real_agenda_reaches_ideation_and_grounds_a_non_rh_proposal(self):
        root = Path(__file__).resolve().parents[1]
        registry = json.loads((root / 'STANDING_QUESTIONS.json').read_text())
        start = evidence_state(); api = API(start)
        api.documents[(MAIN, REGISTRY_PATH)] = deepcopy(registry)
        with patch('runner.now', return_value=NOW):
            facts = runner.host_facts(api, {'type': 'ideate'}, start, POLICY, {})
        context = facts.ideation_context
        self.assertEqual(api.head_calls, ['main'])
        self.assertEqual(context['registry_ref']['commit'], MAIN)
        self.assertEqual(context['registry_version'], registry['version'])
        # Full equality covers each question's constraints and immutable source refs.
        self.assertEqual(context['questions'], registry['questions'])
        self.assertEqual(len(context['questions']), 5)
        self.assertTrue(all(q['status'] == 'open' for q in context['questions']))
        state, receipt = apply(start, cmd(start, 'ideate', None), W1, facts)
        tid = receipt['response']['task_id']
        self.assertEqual(task(state, tid)['ideation_context'], context)

        result = proposal(task(state, tid))
        result['options'][0].update(id='capacity-composition',
            question_id='capacity-representation-composition',
            question='Which retained representation preserves the composition of two operations?',
            standing_question_ids=['SQ-CAPACITY-REPRESENTATION'])
        api.documents[(PROPOSAL, REF['result_path'])] = result
        api.documents[(PROPOSAL, REF['report_path'])] = 'Grounded non-RH proposal.'
        command = cmd(state, 'propose', tid, {'artifact': REF})
        with patch('runner.now', return_value=NOW):
            verified = runner.host_facts(api, command, state, POLICY, {})
        waiting, receipt = apply(state, command, W1, verified)
        self.assertEqual(receipt['status'], 'accepted')
        self.assertEqual(waiting['_engine']['mode'], 'awaiting_approval')
        self.assertEqual(waiting['questions'], start['questions'])
        self.assertFalse(any(t['status'] == 'ready' for t in waiting['tasks']))

    def test_host_pins_main_and_only_open_questions(self):
        api = API()
        with patch('runner.now', return_value=NOW):
            facts = runner.host_facts(api, {'type': 'ideate'}, evidence_state(), POLICY, {})
        self.assertEqual(api.head_calls, ['main'])
        self.assertIn((MAIN, REGISTRY_PATH), api.reads)
        self.assertNotIn(('main', REGISTRY_PATH), api.reads)
        self.assertEqual([q['id'] for q in facts.ideation_context['questions']], ['SQ-RH'])
        self.assertEqual(facts.ideation_context['registry_ref']['commit'], MAIN)

    def test_bad_or_missing_registry_cannot_create_an_ideator(self):
        for case in ('missing', 'execution-grant', 'duplicate-id', 'moving-source', 'no-open'):
            with self.subTest(case=case):
                api = API(); registry = api.documents[(MAIN, REGISTRY_PATH)]
                if case == 'missing': api.documents[(MAIN, REGISTRY_PATH)] = None
                if case == 'execution-grant': registry['proposal_only'] = False
                if case == 'duplicate-id': registry['questions'].append(deepcopy(registry['questions'][0]))
                if case == 'moving-source': registry['questions'][0]['sources'] = [
                    {'repository': 'bombadil-labs/research-lab', 'commit': 'main', 'path': 'lab/a.md'}]
                if case == 'no-open': registry['questions'][0]['status'] = 'paused'
                with self.assertRaises(Rejected): capture_context(api, POLICY)

    def test_open_question_is_context_not_an_active_research_assignment(self):
        start = evidence_state()
        _, out, tid, _ = admitted(start)
        self.assertEqual(out['questions'], start['questions'])
        self.assertEqual(len(out['tasks']), len(start['tasks']) + 1)
        self.assertEqual(task(out, tid)['kind'], 'ideate')
        self.assertEqual(out['_engine']['outbox'], [])
        with self.assertRaises(Rejected):
            apply(start, cmd(start, 'ideate', None), W1, replace(FACT, control=POLICY))

    def test_new_question_never_bypasses_work_liveness_or_cultivation_gates(self):
        for case in ('ready-review', 'health', 'armed-followon', 'curation', 'no-continuation'):
            with self.subTest(case=case):
                state = evidence_state()
                if case == 'ready-review': task(state, 'a-review')['status'] = 'ready'
                if case == 'health': state['_engine']['health'] = 'needs_attention'
                if case == 'armed-followon': state['_engine']['deferred_followons'] = [{'status': 'armed'}]
                if case == 'curation': state['_engine']['cultivation'] = {'scheduler': {'state': 'active'}}
                if case == 'no-continuation': task(state, 's')['result']['no_continuation'] = False
                with self.assertRaises(Rejected): admitted(state)

    def test_synthesis_proposal_and_exact_approval_end_to_end(self):
        api, state, tid, facts = admitted()
        result = proposal(task(state, tid))
        api.documents[(PROPOSAL, REF['result_path'])] = result
        api.documents[(PROPOSAL, REF['report_path'])] = 'Human-readable slate.'
        command = cmd(state, 'propose', tid, {'artifact': REF})
        with patch('runner.now', return_value=NOW):
            verified = runner.host_facts(api, command, state, POLICY, {})
        waiting, receipt = apply(state, command, W1, verified)
        self.assertEqual(receipt['status'], 'accepted')
        self.assertEqual(waiting['_engine']['mode'], 'awaiting_approval')
        self.assertEqual(waiting['questions'], state['questions'])
        self.assertFalse(any(t['status'] == 'ready' for t in waiting['tasks']))
        self.assertEqual(waiting['approval_gate']['standing_synthesis']['negative_findings'],
                         result['synthesis']['negative_findings'])
        self.assertEqual([e['kind'] for e in waiting['_engine']['outbox']],
                         ['NotifyProposal', 'SuspendRegisteredWorkers'])
        decision = {'proposal_commit': PROPOSAL, 'option_ids': ['explain-obstruction'],
                    'decision_ref': 'actual-user-message'}
        approved, _ = apply(waiting, cmd(waiting, 'approve', data=decision), HUMAN,
                            replace(facts, ideation_context=None, user_decision=decision))
        plan = approved['tasks'][-1]
        self.assertEqual(plan['kind'], 'plan')
        self.assertEqual(plan['standing_question_ids'], ['SQ-RH'])
        self.assertEqual(plan['graph_contribution'], result['options'][0]['graph_contribution'])
        self.assertEqual(approved['questions'][-1]['standing_question_ids'], ['SQ-RH'])
        roundtrip = json.loads(json.dumps(approved))
        self.assertEqual(replay(evidence_state(), roundtrip['_engine']['journal'],
                                roundtrip['_engine']['contexts']), roundtrip)

    def test_incomplete_or_unbound_proposals_are_rejected(self):
        for case in ('moving-registry', 'paused-question', 'unknown-question', 'no-negative',
                     'no-coverage', 'no-delta', 'no-graph', 'unverified-option-basis', 'no-evidence'):
            with self.subTest(case=case):
                api, state, tid, _ = admitted(); ideator = task(state, tid); result = proposal(ideator)
                if case == 'moving-registry': result['standing_questions_ref']['commit'] = 'main'
                if case == 'paused-question': result['options'][0]['standing_question_ids'] = ['SQ-PAUSED']
                if case == 'unknown-question': result['options'][0]['standing_question_ids'] = ['made-up']
                if case == 'no-negative': result['synthesis']['negative_findings'] = []
                if case == 'no-coverage': result['synthesis'].pop('coverage')
                if case == 'no-delta': result['options'][0].pop('difference_from_prior_work')
                if case == 'no-graph': result['options'][0].pop('graph_contribution')
                if case == 'unverified-option-basis': result['options'][0]['evidence_task_ids'] = ['unknown']
                if case == 'no-evidence': result['synthesis']['evidence'] = []
                with self.assertRaises(Rejected): verify_proposal(api, result, ideator, state)

    def test_unadmitted_or_unreviewed_evidence_cannot_ground_a_proposal(self):
        for case in ('wrong-commit', 'wrong-path', 'missing-file', 'unadmitted', 'pending-review',
                     'reviewed-other-commit', 'self-review', 'checkpoint-contributor', 'result-contributor'):
            with self.subTest(case=case):
                api, state, tid, _ = admitted(); ideator = task(state, tid); result = proposal(ideator)
                if case == 'wrong-commit': result['synthesis']['evidence'][0]['commit'] = '9' * 40
                if case == 'wrong-path': result['synthesis']['evidence'][0]['path'] = 'lab/unrelated.md'
                if case == 'missing-file': api.documents.pop((RESEARCH, 'lab/factory/work/a/run/REPORT.md'))
                if case == 'unadmitted': task(state, 'a')['status'] = 'running'
                if case == 'pending-review': task(state, 'a-review')['status'] = 'ready'
                if case == 'reviewed-other-commit': task(state, 'a-review')['target_commit'] = '9' * 40
                if case == 'self-review': task(state, 'a-review')['authored_by'] = ['W1']
                if case == 'checkpoint-contributor': task(state, 'a')['contributor_exclusions'] = ['W2']
                if case == 'result-contributor': task(state, 'a')['result']['contributors'] = ['W2']
                with self.assertRaises(Rejected): verify_proposal(api, result, ideator, state)

    def test_negative_results_and_honest_no_graph_contribution_are_usable(self):
        api, state, tid, _ = admitted(); ideator = task(state, tid); result = proposal(ideator)
        task(state, 'a-review')['result']['scientific_verdict'] = 'fail'
        result['synthesis']['positive_findings'] = ['None in this bounded route; the negative is informative.']
        result['options'][0]['graph_contribution'] = 'None anticipated; a human explanation is the intended output.'
        self.assertIn('standing_context_hash', verify_proposal(api, result, ideator, state))

    def test_worker_cannot_bypass_verification_with_a_minimal_legacy_slate(self):
        _, state, tid, facts = admitted()
        minimal = {'ref': REF, 'option_ids': ['x'], 'options': [{'id': 'x'}]}
        with self.assertRaisesRegex(Rejected, 'Verified standing-question synthesis'):
            apply(state, cmd(state, 'propose', tid, {'artifact': REF}), W1,
                  replace(facts, ideation_context=None, proposal=minimal))

    def test_existing_ideation_keeps_legacy_contract_after_rollout(self):
        state = evidence_state()
        state, receipt = apply(state, cmd(state, 'ideate', None), W1, FACT)
        tid = receipt['response']['task_id']
        self.assertNotIn('ideation_context', state['_engine']['journal'][-1]['verified_inputs'])
        self.assertEqual(verify_proposal(API(), {'options': []}, task(state, tid), state), {})
        facts = replace(FACT, control=POLICY, proposal={'ref': REF, 'option_ids': ['x'], 'options': []})
        waiting, _ = apply(state, cmd(state, 'propose', tid, {'artifact': REF}), W1, facts)
        self.assertEqual(waiting['_engine']['mode'], 'awaiting_approval')
        self.assertEqual(replay(evidence_state(), waiting['_engine']['journal'],
                                waiting['_engine']['contexts']), waiting)

    def test_recovery_keeps_original_registry_pin(self):
        start = evidence_state(); start['_engine']['attempt_mode'] = 'v4'
        api, state, tid, facts = admitted(start)
        original = deepcopy(task(state, tid)['ideation_context'])
        fence = cmd(state, 'fence_empty_ideation', tid,
                    {'source_run_id': task(state, tid)['owner']['run_id'], 'source_generation': 1})
        owner = task(state, tid)['owner']
        from machine import Principal
        later = replace(facts, now='2026-11-15T08:00:00Z', ideation_context=None,
                        artifact={'empty_ideation_namespace': {
                            'task_id': tid, 'run_id': owner['run_id'], 'generation': 1},
                                  'observed_commit': '6' * 40})
        fenced, _ = apply(state, fence, Principal('HEALTH', 'health'), later)
        command = cmd(fenced, 'resume_ideation', tid); command['run_id'] = 'replacement'
        resumed, receipt = apply(fenced, command, Principal('W2'),
                                 replace(later, lease_token='replacement-token'))
        self.assertEqual(task(resumed, tid)['ideation_context'], original)
        self.assertEqual(receipt['response']['ideation_context'], original)
        changed = proposal(task(resumed, tid)); changed['standing_questions_ref']['commit'] = '7' * 40
        with self.assertRaises(Rejected): verify_proposal(api, changed, task(resumed, tid), resumed)
