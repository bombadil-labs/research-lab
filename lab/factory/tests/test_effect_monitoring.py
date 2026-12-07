"""Uncertain external effects remain observable without invented delivery."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engine'))
from effect_audit import inspect
from outbox_reconcile import plan, EFFECT_POLICY
from test_outbox_reconcile_portfolio import empty, gref

NOW='2026-12-07T18:00:00Z'


def effects():
    state=empty()
    engine=state['_engine']
    for n,kind in enumerate(('select_proposal','resume','pause','select_proposal')):
        event={'id':'event-'+str(n),'type':kind,'revision':n,
               'from':'running','to':'paused' if kind=='pause' else 'running',
               'recorded_at':'2026-12-07T17:00:00Z'}
        engine['journal'].append(event)
        engine['receipts'][event['id']]={'status':'accepted'}
    payload={'decision_ref':'standing-authority','proposal_commit':'a'*40,
             'option_ids':['A']}
    engine['outbox']=[
        {'id':'event-0:0','kind':'NotifyDelegatedSelection','payload':payload,'status':'pending'},
        {'id':'event-1:0','kind':'ResumeUserPausedWorkers','payload':{},'status':'pending'},
    ]
    engine['authorizations']=[
        {**payload,'kind':'delegated-proposal-selection','selection_command_id':'event-0',
         'question_ids':['closed-q']},
        {'kind':'delegated-proposal-selection','selection_command_id':'event-3'},
    ]
    state['questions']=[{'id':'closed-q','status':'stopped'}]
    state['tasks']=[{'id':'closed-plan','question_id':'closed-q','status':'completed'}]
    return state


class EffectRetirement(unittest.TestCase):
    def test_closed_selection_and_historical_resume_retire_without_delivery(self):
        state=effects();before=deepcopy(state)
        updates=plan(state,gref(state),effect_policy=EFFECT_POLICY)
        self.assertEqual({u['effect_id'] for u in updates},{'event-0:0','event-1:0'})
        self.assertTrue(all(u['status']=='superseded' and u['delivery_verification']=='unknown'
                            for u in updates))
        self.assertEqual(updates[0]['evidence']['question_ids'],['closed-q'])
        self.assertEqual(state,before)

    def test_historical_policy_is_unchanged_for_exact_journal_replay(self):
        state=effects()
        self.assertEqual(plan(state,gref(state)),[])

    def test_current_or_uncertain_selection_is_not_discarded(self):
        for mutate in (
            lambda s:s['questions'][0].update(status='ready'),
            lambda s:s['questions'][0].update(status='paused'),
            lambda s:s['tasks'][0].update(status='running'),
            lambda s:s['_engine']['authorizations'].pop(),
            lambda s:s['_engine']['receipts']['event-3'].update(status='rejected'),
            lambda s:s['_engine']['authorizations'][0].update(proposal_commit='b'*40),
            lambda s:s['_engine']['authorizations'][0].update(question_ids=['missing-q']),
        ):
            state=effects();mutate(state)
            updates=plan(state,gref(state),effect_policy=EFFECT_POLICY)
            self.assertNotIn('event-0:0',{u['effect_id'] for u in updates})

    def test_latest_resume_and_unaccepted_pause_do_not_become_satisfied(self):
        state=effects()
        state['_engine']['receipts']['event-2']['status']='rejected'
        self.assertNotIn('event-1:0',{u['effect_id'] for u in
            plan(state,gref(state),effect_policy=EFFECT_POLICY)})


class EffectAudit(unittest.TestCase):
    def test_pending_prepared_schedule_and_legacy_effects_are_named(self):
        state=effects()
        state['_engine']['cultivation']={'pending_effect':{
            'generation':86,'status':'prepared','created_at':'2026-12-07T17:30:00Z',
            'before':{'prompt':'PROMPT-SECRET','token':'TOKEN-SECRET'}},
            'scheduler':{'reconciliation_required':True}}
        state['_engine']['outbox'][0]['payload']['lease_token']='LEASE-SECRET'
        before=deepcopy(state)
        report=inspect(state,NOW)
        self.assertEqual(report['issue_count'],4)
        self.assertEqual(report['issues'][0]['generation'],86)
        self.assertEqual(report['issues'][0]['age_seconds'],1800)
        self.assertEqual(report['pending_effect_counts']['NotifyDelegatedSelection'],1)
        self.assertNotIn('SECRET',json.dumps(report))
        self.assertEqual(state,before)

    def test_terminal_effect_is_not_reopened_and_missing_clock_is_unknown(self):
        state=effects()
        state['_engine']['outbox'][0]['status']='superseded'
        state['_engine']['journal'][1]['recorded_at']='not-a-clock'
        report=inspect(state,NOW)
        self.assertEqual(report['issue_count'],1)
        self.assertIsNone(report['issues'][0]['age_seconds'])
        self.assertEqual(report['issues'][0]['delivery_verification'],'unknown')


if __name__=='__main__':unittest.main()
