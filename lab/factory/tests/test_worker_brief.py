from copy import deepcopy
from dataclasses import replace
from unittest import TestCase
from unittest.mock import Mock
from test_parallel_ideation import setup, begin
from worker_brief import screen, inventory_matches, REGISTRY_PATH
from pathlib import Path
import json


class Mailboxes(TestCase):
    def setUp(self):
        self.s, self.f = setup()
        self.s['approval_gate'] = {'status':'approved'}
        self.f.control['on_exhaustion']['standing_questions_path'] = REGISTRY_PATH
        self.registry = json.loads((Path(__file__).parents[1]/'STANDING_QUESTIONS.json').read_text())

    def test_parallel_preparation_is_read_only(self):
        before = deepcopy(self.s)
        rows = screen(self.s, self.f, self.registry)
        self.assertEqual(rows['W1'].route, 'EXPLORE')
        self.assertEqual(self.s, before)
        self.assertNotIn('token', repr(rows))
        del self.f.control['on_exhaustion']['standing_questions_path']
        prepared, _ = begin(self.s, self.f)
        routes = screen(prepared, self.f, self.registry)
        self.assertEqual(routes['W1'].route, 'RESUME')
        self.assertEqual(routes['W2'].route, 'IDLE')
        later = replace(self.f, now='2099-01-01T00:00:00Z')
        self.assertEqual(screen(prepared, later, self.registry)['W1'].route, 'RECOVER')

    def test_stop_conditions(self):
        for key, value in [('health','needs_attention'), ('mode','paused'),
                           ('deferred_followons',[{'status':'armed'}]),
                           ('outbox',[{'kind':'ReviewLateEvidence'}])]:
            s = deepcopy(self.s)
            s['_engine'][key] = value
            self.assertEqual(screen(s, self.f, self.registry)['W1'].route, 'BLOCKED')
        intake = replace(self.f, intake=({'id':'new', 'intent':'research'},))
        self.assertEqual(screen(self.s, intake, self.registry)['W1'].route, 'BLOCKED')
        self.f.control['enabled'] = False
        self.assertEqual(screen(self.s, self.f, self.registry)['W1'].route, 'BLOCKED')

    def test_inventory_requires_all_trees(self):
        api = Mock()
        api.head.return_value = 'a'*40
        pins = json.loads((Path(__file__).parents[3]/'ops/RESEARCH_INVENTORY.json').read_text())
        api.json.return_value = pins, None
        entries = [dict(type='dir',name=k,sha=v) for a in pins['anchors'].values()
                   for k,v in a['trees'].items()]
        api.request.return_value = entries
        def check(rev):
            return inventory_matches(api, 'b'*40, 'c'*40, rev)
        self.assertTrue(check(pins['revision']))
        self.assertFalse(check(pins['revision']+1))
        entries[-1]['sha'] = 'd'*40
        self.assertFalse(check(pins['revision']))
        entries.pop()
        self.assertFalse(check(pins['revision']))
