"""Bounded decomposition guards. No worker may self-authorize a replacement."""
import json
import sys
import unittest
from pathlib import Path
from copy import deepcopy

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'engine'))
from machine import Facts, Rejected, digest, task
from ent26_resolution import resolve


class EntResolution(unittest.TestCase):
    def setUp(self):
        auth = json.loads((ROOT/'authorizations/decompose-ent26-20261218-v1.json').read_text())
        self.command = auth['command']
        self.facts = Facts('2026-12-18T13:00:00Z', {'enabled': True},
                           user_decision={'decision_ref': auth['user_decision_ref']},
                           command_ref={'branch': 'main'})
        q = 'ent26-hidden-distinctions'
        pins = ['641d91fb5069e6283254065ee94edc9022ee7dc7',
                '38085db8f5725216db2166ba5f90fdac3167c851',
                'a4d7f09cd8a18248f51de2344cdd05899a92de59']
        attempts = [dict(worker_id=w, state='fenced', checkpoints=[
            dict(commit=pin, contributors=[w]) for pin in cp])
            for w, cp in zip(['W3', 'W1', 'W2'], [[], pins[:1], pins[1:]])]
        self.parent = dict(id='ENT26-A1', status='blocked', decomposition_requested=True,
                           question_id=q, kind='research', attempts_v4=attempts,
                           parent_task_ids=['plan'], packet_ref={'commit':'x'},
                           round=1, origin='continuation', priority=30, resource_keys=[],
                           method_policy_version=2, parent_result_commits=['x'], stop='review')
        self.command['data']['parent_digest'] = digest(self.parent)
        self.effect = dict(id='W3-fence-ENT26-A1-r2319-20261217:0', kind='DecompositionNeeded',
                           payload={'task_id':'ENT26-A1'}, status='pending')
        self.state = dict(tasks=[self.parent, dict(id='plan', kind='plan', status='completed',
                          question_id=q, result={'commit':'x'})],
                          questions=[dict(id=q, status='ready', research_units_consumed=0,
                          round=1, program_id='ENT26-observer-time')],
                          _engine=dict(mode='running', outbox=[self.effect]))

    def run_resolution(self):
        resolve(self.state, self.command, self.facts,
                lambda planner, items: self.state['tasks'].extend(items))

    def test_preserves_attempts_and_exclusions(self):
        attempts = deepcopy(self.parent['attempts_v4'])
        self.run_resolution()
        self.assertEqual(self.parent['attempts_v4'], attempts)
        self.assertEqual(self.parent['status'], 'cancelled')
        child = task(self.state, 'ENT26-A1-closeout')
        self.assertEqual(child['authored_by'], ['W1', 'W2'])
        self.assertEqual(child['contributor_exclusions'], ['W1','W2','W3'])
        self.assertEqual(child['stop'], self.parent['stop'])
        self.assertEqual(self.effect['status'], 'superseded')
        with self.assertRaises(Rejected):
            self.run_resolution()

    def test_reject_change_hold_or_resolved_effect(self):
        for obj, field, value in [(self.parent,'owner','W2'), (self.effect,'status','verified'),
                                  (self.state['questions'][0],'status','hold'),
                                  (self.facts.command_ref,'branch','worker')]:
            old = obj.get(field)
            obj[field] = value
            with self.assertRaises(Rejected):
                self.run_resolution()
            if old is None:
                obj.pop(field)
            else:
                obj[field] = old
