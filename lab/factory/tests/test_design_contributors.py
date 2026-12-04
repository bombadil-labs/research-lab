"""Design provenance excludes reviewers without rewriting execution credit."""
from copy import deepcopy
from dataclasses import replace
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
from machine import DESIGN_CONTRIBUTOR_POLICY, Rejected, apply, replay, task
from runner import host_facts
import test_admission_v4 as v4

POLICY = {'review_contributor_policy': DESIGN_CONTRIBUTOR_POLICY}


def owned(*, version4=True, designers=None, excluded=None):
    state = v4.initial()
    state['tasks'][0]['design_contributors'] = ['W2'] if designers is None else designers
    if excluded is not None:
        state['tasks'][0]['contributor_exclusions'] = excluded
    if version4:
        state = v4.migrate(state)
    return v4.claim(state)[0]


def complete(state, *, policy=True, action='complete', worker='W1'):
    data = {'artifact': v4.result('A')}
    if action == 'recover_complete':
        data['source_attempt_id'] = 'A'
    command = v4.cmd(state, action, action + '-source', attempt_id='A',
                     generation=1, lease_token='secret-A', data=data)
    facts = v4.facts(v4.T3 if action == 'recover_complete' else v4.T0,
                     artifact=v4.artifact('A'), command_ref=POLICY if policy else {})
    return apply(state, command, v4.principal(worker), facts), command, facts


class DesignContributors(unittest.TestCase):
    def test_new_review_excludes_author_and_designer_without_reassigning_credit(self):
        for version4 in (False, True):
            with self.subTest(version4=version4):
                anchor = owned(version4=version4)
                (state, receipt), command, facts = complete(anchor)
                source = task(state, 'R1')
                review = next(t for t in state['tasks'] if t['kind'] == 'review')
                self.assertEqual(source['design_contributors'], ['W2'])
                self.assertEqual(source['contributor_exclusions'], ['W2'])
                self.assertEqual(source['authored_by'], ['W1'])
                if version4:
                    self.assertEqual(source['result']['contributors'], ['W1'])
                else:
                    self.assertNotIn('contributors', source['result'])
                self.assertEqual(review['target_authors'], ['W1', 'W2'])
                for worker in ('W1', 'W2'):
                    with self.assertRaisesRegex(Rejected, 'Self review'):
                        apply(state, v4.cmd(state, 'claim', 'review-' + worker,
                              task_id=review['id']), v4.principal(worker),
                              v4.facts(token='review-token'))
                accepted, result = apply(state, v4.cmd(state, 'claim', 'review-W3',
                    task_id=review['id']), v4.principal('W3'), v4.facts(token='review-token'))
                self.assertEqual(result['status'], 'accepted')
                self.assertEqual(task(accepted, review['id'])['owner']['worker_id'], 'W3')
                # Idempotent completion and deterministic replay retain the
                # marker and the same source/reviewer provenance.
                self.assertEqual(apply(state, command, v4.principal('W1'), facts), (state, receipt))
                tail = state['_engine']['journal'][len(anchor['_engine']['journal']):]
                self.assertEqual(replay(anchor, tail, state['_engine']['contexts']), state)

    def test_existing_exclusions_union_and_deduplicate_with_design_declaration(self):
        (state, _), _, _ = complete(owned(designers=['W2', 'W2', 'W1'], excluded=['W3', 'W2']))
        self.assertEqual(task(state, 'R1')['contributor_exclusions'], ['W1', 'W2', 'W3'])
        self.assertEqual(state['tasks'][-1]['target_authors'], ['W1', 'W2', 'W3'])
        self.assertEqual(task(state, 'R1')['authored_by'], ['W1'])

    def test_unversioned_historical_completion_and_replay_are_unchanged(self):
        anchor = owned()
        (state, _), _, _ = complete(anchor, policy=False)
        self.assertNotIn('contributor_exclusions', task(state, 'R1'))
        self.assertEqual(state['tasks'][-1]['target_authors'], ['W1'])
        tail = state['_engine']['journal'][len(anchor['_engine']['journal']):]
        self.assertEqual(replay(anchor, tail, state['_engine']['contexts']), state)

    def test_command_payload_cannot_enable_or_override_host_policy(self):
        state = owned()
        (_, _), command, facts = complete(state, policy=False)
        command['data'].update(review_contributor_policy=DESIGN_CONTRIBUTOR_POLICY,
                               design_contributors=['W3'])
        legacy, _ = apply(state, command, v4.principal('W1'), facts)
        self.assertNotIn('contributor_exclusions', task(legacy, 'R1'))
        current, _ = apply(state, command, v4.principal('W1'), replace(facts, command_ref=POLICY))
        self.assertEqual(task(current, 'R1')['contributor_exclusions'], ['W2'])

    def test_recover_complete_preserves_designer_and_original_execution_author(self):
        state = owned()
        fence = v4.cmd(state, 'fence_stalled', 'fence-source', data={'attempt_id': 'A'})
        state, _ = apply(state, fence, v4.principal('W3'), v4.facts(v4.T3))
        anchor = deepcopy(state)
        (state, _), _, _ = complete(state, action='recover_complete', worker='W3')
        self.assertEqual(task(state, 'R1')['authored_by'], ['W1'])
        self.assertEqual(task(state, 'R1')['result']['contributors'], ['W1'])
        self.assertEqual(task(state, 'R1')['contributor_exclusions'], ['W2'])
        self.assertEqual(state['tasks'][-1]['target_authors'], ['W1', 'W2'])
        tail = state['_engine']['journal'][len(anchor['_engine']['journal']):]
        self.assertEqual(replay(anchor, tail, state['_engine']['contexts']), state)

    def test_malformed_design_declarations_fail_closed_without_mutating_source(self):
        for value in (None, 'W2', {}, 2, [None], [''], [' '], [' W2'], ['W2 '], [['W2']]):
            with self.subTest(value=value):
                state = owned()
                task(state, 'R1')['design_contributors'] = value
                before = deepcopy(state)
                with self.assertRaisesRegex(Rejected, 'Design contributors must be a list'):
                    complete(state)
                self.assertEqual(state, before)

    def test_malformed_existing_exclusions_are_not_reinterpreted_as_identities(self):
        state = owned(excluded='W3')
        with self.assertRaisesRegex(Rejected, 'Contributor exclusions must be a list'):
            complete(state)

    def test_no_design_declaration_does_not_invent_planner_authorship(self):
        state = owned()
        task(state, 'R1').pop('design_contributors')
        task(state, 'R1')['parent_task_ids'] = ['planner-by-W2']
        (state, _), _, _ = complete(state)
        self.assertNotIn('contributor_exclusions', task(state, 'R1'))
        self.assertEqual(state['tasks'][-1]['target_authors'], ['W1'])

    def test_existing_review_and_grant_records_are_not_modified(self):
        state = owned()
        (state, _), _, _ = complete(state, policy=False)
        before = deepcopy(state)
        # A subsequent new policy-tagged read/inspection does not reinterpret
        # already completed sources or retrofit existing review admissions.
        after, _ = apply(state, v4.cmd(state, 'inspect', 'later-inspect'),
                         v4.principal('W2'), v4.facts(command_ref=POLICY))
        self.assertEqual(after['tasks'], before['tasks'])
        self.assertEqual(after['workers'], before['workers'])


class DesignContributorHost(unittest.TestCase):
    def test_fresh_science_completions_record_host_policy_not_command_policy(self):
        class API:
            def json(self, ref, path):
                if (ref, path) == ('main', 'lab/factory/INBOX.json'):
                    return {'seeds': [{'id': 'Q1', 'intent': 'research'}]}, 'f' * 40
                raise AssertionError('Unexpected host read')

        state = owned()
        source = {'branch': 'research/commands-w1', 'worker': 'W1',
                  'commit': 'f' * 40, 'path': 'lab/factory/commands/fixture.json'}
        for action in ('complete', 'recover_complete', 'fail'):
            with self.subTest(action=action):
                data = {'artifact': v4.result('A'), 'source_attempt_id': 'A',
                        'review_contributor_policy': 'caller-forged-policy'}
                command = v4.cmd(state, action, action + '-fixture', attempt_id='A', data=data)
                with patch('runner.verified_artifact', return_value=v4.artifact('A')):
                    facts = host_facts(API(), command, state, v4.control(), source)
                if action in {'complete', 'recover_complete'}:
                    self.assertEqual(facts.command_ref['review_contributor_policy'], DESIGN_CONTRIBUTOR_POLICY)
                else:
                    self.assertNotIn('review_contributor_policy', facts.command_ref)
                self.assertNotIn('review_contributor_policy', source)


if __name__ == '__main__':
    unittest.main()
