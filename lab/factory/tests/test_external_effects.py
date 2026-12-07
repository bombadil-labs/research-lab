"""Scheduler readback resolves exact intent without inventing delivery or writes."""
from copy import deepcopy
from dataclasses import replace
import unittest
from test_engine import state, waiting, cmd, FACT, HUMAN, W1
from machine import apply, replay, digest, Rejected
from external_effects import capture, POLICY

NOW = '2026-11-15T04:02:00Z'
REF = {'branch': 'main', 'commit': 'c' * 40,
       'path': 'lab/factory/maintenance/effect-readback/observation.json'}


def setup(policy=True):
    anchor = state()
    control = deepcopy(FACT.control)
    if policy:
        control['external_effect_policy'] = POLICY
    facts = replace(FACT, control=control, user_decision={'decision_ref': 'actual-user-authorization'})
    paused, _ = apply(anchor, cmd(anchor, 'pause', None), HUMAN, facts)
    resumed, _ = apply(paused, cmd(paused, 'resume', None), HUMAN, facts)
    effect_id = resumed['_engine']['outbox'][-1]['id']
    observation = {'schema': 'lab-scheduler-effect-observation-v1', 'effect_id': effect_id,
                   'observed_at': '2026-11-15T04:01:00Z', 'source': 'automations.peek',
                   'automations': [{'id': aid, 'is_enabled': True,
                       'schedule': 'BEGIN:VEVENT\nRRULE:FREQ=HOURLY\nEND:VEVENT',
                       'updated_at': '2026-11-15T04:00:30Z', 'prompt_sha256': 'd' * 64}
                       for aid in control['workers'].values()]}
    command = cmd(resumed, 'reconcile_external_effect', None,
                  {'version': 1, 'effect_id': effect_id, 'observation_ref': REF})
    verified = {'ref': REF, 'blob_sha': 'b' * 40, 'content_sha256': digest(observation), 'observation': observation}
    facts = replace(facts, now=NOW, control={**control, 'external_effect_policy': POLICY},
                    artifact={'external_effect_observation': verified},
                    user_decision={'effect_reconciliation_hash': digest(command['data'])})
    return anchor, resumed, command, facts


class ExternalEffectsTests(unittest.TestCase):
    def test_exact_observation_resolves_only_config_and_replays(self):
        anchor, state, command, facts = setup()
        before = deepcopy(state)
        result, receipt = apply(state, command, HUMAN, facts)
        effect = result['_engine']['outbox'][-1]
        self.assertEqual(state, before)
        self.assertEqual(effect['status'], 'verified')
        self.assertEqual(effect['resolution']['kind'], 'observed-satisfied')
        self.assertEqual(effect['resolution']['delivery_verification'], 'unknown')
        self.assertEqual(effect['resolution']['automation_ids'], FACT.control['workers'])
        self.assertEqual(result['workers'], before['workers'])
        self.assertEqual(result['tasks'], before['tasks'])
        self.assertEqual(replay(anchor, result['_engine']['journal'], result['_engine']['contexts']), result)
        again, same = apply(result, command, HUMAN, replace(FACT, now='2026-12-20T04:00:00Z'))
        self.assertEqual(again, result); self.assertEqual(same, receipt)

    def test_old_resume_scope_comes_from_original_recorded_control(self):
        anchor, state, command, facts = setup(policy=False)
        self.assertEqual(state['_engine']['outbox'][-1]['payload'], {})
        result, _ = apply(state, command, HUMAN, facts)
        self.assertEqual(result['_engine']['outbox'][-1]['resolution']['scope'], 'original-control-workers-legacy-resume')
        self.assertEqual(replay(anchor, result['_engine']['journal'], result['_engine']['contexts']), result)

    def test_unrelated_worker_or_unbound_frontdesk_evidence_cannot_resolve(self):
        _, state, command, facts = setup()
        with self.assertRaises(Rejected): apply(state, command, W1, facts)
        with self.assertRaises(Rejected): apply(state, command, HUMAN, replace(facts, user_decision={}))
        with self.assertRaises(Rejected): apply(state, command, HUMAN, replace(facts, artifact=None))

    def test_missing_disabled_wrong_identity_and_stale_readbacks_leave_intent_pending(self):
        for change in ('missing', 'disabled', 'wrong-id', 'stale', 'future'):
            _, state, command, facts = setup()
            verified = deepcopy(facts.artifact['external_effect_observation'])
            value = verified['observation']
            if change == 'missing': value['automations'].pop()
            if change == 'disabled': value['automations'][0]['is_enabled'] = False
            if change == 'wrong-id': value['automations'][0]['id'] = 'unrelated'
            if change == 'stale': value['observed_at'] = '2026-11-14T04:01:00Z'
            if change == 'future': value['observed_at'] = '2026-11-15T05:01:00Z'
            verified['content_sha256'] = digest(value)
            with self.subTest(change=change), self.assertRaises(Rejected):
                apply(state, command, HUMAN, replace(facts, artifact={'external_effect_observation': verified}))
            self.assertEqual(state['_engine']['outbox'][-1]['status'], 'pending')

    def test_later_pause_and_changed_registration_block_stale_resume(self):
        _, state, command, facts = setup()
        paused, _ = apply(state, cmd(state, 'pause', None), HUMAN, facts)
        command['expected_revision'] = paused['revision']
        with self.assertRaises(Rejected): apply(paused, command, HUMAN, facts)
        _, state, command, facts = setup()
        changed = deepcopy(facts.control); changed['workers']['W1'] = 'replacement'
        with self.assertRaises(Rejected): apply(state, command, HUMAN, replace(facts, control=changed))

    def test_host_requires_main_ancestry_and_exact_observation(self):
        _, state, command, facts = setup()
        observation = facts.artifact['external_effect_observation']['observation']
        class API:
            status = 'ahead'
            def request(self, method, path): return {'status': self.status}
            def json(self, ref, path): return deepcopy(observation), 'b' * 40
        api = API()
        self.assertEqual(capture(api, state, command, NOW)['content_sha256'], digest(observation))
        api.status = 'diverged'
        with self.assertRaises(Rejected): capture(api, state, command, NOW)

    def test_malformed_unhashable_identity_is_rejected_without_crashing_gateway(self):
        _, state, command, facts = setup()
        verified = deepcopy(facts.artifact['external_effect_observation'])
        verified['observation']['automations'][0]['id'] = []
        verified['content_sha256'] = digest(verified['observation'])
        with self.assertRaises(Rejected):
            apply(state, command, HUMAN, replace(facts, artifact={'external_effect_observation': verified}))

    def test_lost_suspend_ack_preserves_worker_ids_for_later_approval_resume(self):
        _, _, _, facts = setup()
        state = waiting()
        effect = next(e for e in state['_engine']['outbox'] if e['kind'] == 'SuspendRegisteredWorkers')
        verified = deepcopy(facts.artifact['external_effect_observation'])
        verified['observation']['effect_id'] = effect['id']
        for row in verified['observation']['automations']:
            row['is_enabled'] = False
        verified['content_sha256'] = digest(verified['observation'])
        command = cmd(state, 'reconcile_external_effect', None,
                      {'version': 1, 'effect_id': effect['id'], 'observation_ref': REF})
        facts = replace(facts, artifact={'external_effect_observation': verified},
                        user_decision={'effect_reconciliation_hash': digest(command['data'])})
        observed, _ = apply(state, command, HUMAN, facts)
        self.assertEqual(observed['approval_gate']['suspended_worker_ids'], ['W1', 'W2', 'W3'])
        commit = observed['approval_gate']['proposal_commit']
        approval = cmd(observed, 'approve', None, {'proposal_commit': commit, 'option_ids': ['B']})
        resumed, _ = apply(observed, approval, HUMAN, replace(facts,
            user_decision={'decision_ref': 'actual-user-choice', 'proposal_commit': commit, 'option_ids': ['B']}))
        effect = next(e for e in reversed(resumed['_engine']['outbox']) if e['kind'] == 'ResumeGateSuspendedWorkers')
        self.assertEqual(effect['payload']['worker_ids'], ['W1', 'W2', 'W3'])


if __name__ == '__main__':
    unittest.main()
