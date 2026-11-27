"""Standing recovery broadens exact review coverage without granting science."""
from copy import deepcopy
from dataclasses import replace
import unittest

from machine import apply, task, Rejected, replay
from test_visitors import (setup, admit, command, principal, V, R, SHA,
                           swarm_setup, swarm_admit)
from test_visitor_host import SpawnAPI
from visitor_host import verify_spawn


def standing(f):
    f.control['visitor_policy']['standing_authorization'] = {
        'enabled': True, 'delegated_provisioners': ['FRONT_DESK', 'W1', 'W2', 'W3', 'HEALTH', 'CURATOR']}
    return f


def result_review(st, f):
    source = task(st, 'R1')
    source.update(status='completed', result={'commit': SHA}, authored_by=['W2'])
    t = task(st, R)
    t.pop('target_methods')
    t.update(target_task='R1', depends_on=['R1'])
    cfg = f.control['visitor_policy']
    for rec in (cfg['assignments'][V], cfg['review_exclusions'][R]):
        rec.pop('target_methods')
        rec.update(review_kind='result', target_task='R1')


class StandingVisitorTests(unittest.TestCase):
    def test_exact_scientific_result_review_requires_new_authority(self):
        st, f = setup(); result_review(st, f)
        with self.assertRaisesRegex(Rejected, 'standing user authorization'):
            admit(st, f)
        standing(f)
        out, rc = admit(st, f)
        self.assertEqual(rc['status'], 'accepted')
        self.assertEqual(task(out, R)['status'], 'running')
        self.assertEqual(task(out, 'R1'), task(st, 'R1'))
        tail = out['_engine']['journal'][len(st['_engine']['journal']):]
        self.assertEqual(replay(st, tail, out['_engine']['contexts']), out)

    def test_result_grant_cannot_switch_result_or_source_task(self):
        for field, value in [('target_commit', 'e' * 40), ('target_task', 'other'),
                             ('review_kind', 'research')]:
            st, f = setup(); result_review(st, f); standing(f)
            f.control['visitor_policy']['assignments'][V][field] = value
            with self.assertRaises(Rejected): admit(st, f)

    def test_recorded_unavailable_reviewer_preserves_actual_exclusions(self):
        st, f = setup(); standing(f)
        cfg = f.control['visitor_policy']
        cfg['review_exclusions'][R]['excluded_residents'] = ['W2']
        cfg['review_blocks'] = {R: {**deepcopy(cfg['review_exclusions'][R]),
                                   'reason': 'reviewer-unavailable'}}
        with self.assertRaisesRegex(Rejected, 'independence conflict'):
            apply(st, command(st), principal('W2'), f)
        out, rc = admit(st, f)
        self.assertEqual(rc['status'], 'accepted')
        self.assertEqual(out['workers'][V]['current_task'], R)
        cfg['standing_authorization']['enabled'] = False
        with self.assertRaises(Rejected): admit(st, f)

    def test_blocker_must_match_exact_target_and_have_evidence(self):
        for field, value in [('target_commit', 'e' * 40), ('evidence_ref', None),
                             ('reason', 'want-more-workers')]:
            st, f = setup(); standing(f); cfg = f.control['visitor_policy']
            cfg['review_exclusions'][R]['excluded_residents'] = ['W2']
            cfg['review_blocks'] = {R: {**deepcopy(cfg['review_exclusions'][R]),
                                       'reason': 'reviewer-unavailable'}}
            cfg['review_blocks'][R][field] = value
            with self.assertRaises(Rejected): admit(st, f)

    def test_interrupted_review_requires_real_accepted_attempt(self):
        st, f = setup(); standing(f); cfg = f.control['visitor_policy']
        cfg['review_exclusions'][R]['excluded_residents'] = ['W2']
        cfg['review_blocks'] = {R: {**deepcopy(cfg['review_exclusions'][R]),
                                   'reason': 'interrupted-review'}}
        task(st, R)['status'] = 'needs_recovery'
        with self.assertRaisesRegex(Rejected, 'accepted recovery evidence'):
            apply(st, command(st, 'speculate'), principal(V), f)
        task(st, R)['status'] = 'ready'
        started, claim = apply(st, command(st, cid='resident-first', run='resident-run'), principal('W3'), f)
        attempt = claim['response']['attempt_id']; owner = claim['response']['owner']
        interrupted, _ = apply(started, command(started, 'interrupt', 'resident-interrupted',
            run='resident-run', attempt_id=attempt, generation=owner['generation'],
            lease_token=owner['token'], data={'evidence_ref': 'actual-interruption'}), principal('W3'), f)
        out, rc = apply(interrupted, command(interrupted, 'speculate'), principal(V), f)
        self.assertEqual(rc['status'], 'accepted')
        self.assertEqual(len(task(out, R)['attempts_v4']), 2)
        with self.assertRaisesRegex(Rejected, 'live review'):
            apply(started, command(started, 'speculate'), principal(V), f)


class DelegatedSpawnTests(unittest.TestCase):
    def test_real_provisioner_is_bound_to_trusted_main_observation(self):
        api = SpawnAPI(); standing(api.facts)
        api.grant['provisioned_by'] = 'W1'
        api.observed['recorded_by'] = 'W1'
        observed = verify_spawn(api, api.facts.control, api.worker, api.facts.now)
        self.assertTrue(observed['verified'])
        api.observed['recorded_by'] = 'FRONT_DESK'
        with self.assertRaisesRegex(Rejected, 'trusted collaboration'):
            verify_spawn(api, api.facts.control, api.worker, api.facts.now)

    def test_undelegated_or_revoked_provisioner_cannot_create_grant(self):
        for actor in ('W1', 'SCOUT', 'VISITOR-old'):
            api = SpawnAPI(); api.grant['provisioned_by'] = actor
            api.observed['recorded_by'] = actor
            if actor != 'W1': standing(api.facts)
            with self.assertRaisesRegex(Rejected, 'standing user authority'):
                verify_spawn(api, api.facts.control, api.worker, api.facts.now)


if __name__ == '__main__': unittest.main()
