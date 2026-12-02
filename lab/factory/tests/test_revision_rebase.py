"""Guarded rebase regressions. Operational fixtures, not scientific evidence."""
from copy import deepcopy
from dataclasses import replace
from unittest import TestCase

from machine import apply, task, replay, Rejected, digest, Facts, Principal
from test_engine import FACT, W1, W2, HUMAN, cmd, state, finish
from test_cultivation import (CURATOR, installed, open_claim, finish_pass,
                              observation, EMPTY, SCHEDULER_REF, MREF)
from test_parallel_ideation import setup, begin, propose
from test_outbox_reconcile_portfolio import gref, PROJECTOR
from outbox_reconcile import plan
import cultivation as cv


def advance(s, facts=FACT, actor=W1, cid='unrelated-inspect'):
    return apply(s, cmd(s, 'inspect', None, cid=cid), actor, facts)[0]


def open_command(s, facts=FACT):
    c = cmd(s, 'cultivation_open', None, {'scheduler_run_id':'actual-wake',
            'scheduler_ref':SCHEDULER_REF}, cid='rebase-open')
    f = replace(facts, cultivation={'snapshot':deepcopy(EMPTY),
        'scheduler':{**observation(), 'own_run_id':'actual-wake',
                     'artifact_ref':SCHEDULER_REF}})
    return c,f


def completion(s, tid):
    # Reuse the existing valid completion fixture to construct exactly the
    # original command and host facts, without committing its candidate state.
    candidate,_ = finish_pass(s, tid, outcome='inspected')
    entry = candidate['_engine']['journal'][-1]
    ctx = candidate['_engine']['contexts'][entry['context_hash']]
    return entry['command'], Facts(**entry['verified_inputs'],
                                  control=ctx['control'], intake=tuple(ctx['intake']))


def schedule_command(s, typ, **changes):
    effect = s['_engine']['cultivation']['pending_effect']
    c = cmd(s, typ, None, {'generation':effect['generation'],
                           'scheduler_ref':SCHEDULER_REF})
    obs = {**observation(), 'artifact_ref':SCHEDULER_REF, **changes}
    return c, replace(FACT, cultivation={'snapshot':deepcopy(EMPTY), 'scheduler':obs})


class GuardedRevisionRebase(TestCase):
    def assert_replay(self, anchor, after):
        journal = after['_engine']['journal'][len(anchor['_engine']['journal']):]
        self.assertEqual(replay(anchor, journal, after['_engine']['contexts']), after)

    def test_open_claim_complete_after_unrelated_worker_advances(self):
        anchor = installed()
        c,f = open_command(anchor)
        advanced = advance(anchor)
        s,r = apply(advanced,c,CURATOR,f)
        self.assertEqual(r['revision_rebase']['expected_revision'],anchor['revision'])
        self.assertEqual(r['revision_rebase']['applied_on_revision'],advanced['revision'])
        self.assertEqual(r['revision_rebase']['policy'],'guarded-operation-v1')
        self.assertEqual(r['fingerprint'],digest({'command':c,'principal':['CURATOR','maintenance']}))
        self.assertEqual(apply(s,c,CURATOR,FACT),(s,r))
        changed = {**c,'data':{**c['data'],'scheduler_run_id':'other'}}
        with self.assertRaises(Rejected):
            apply(s,changed,CURATOR,f)
        tid = r['response']['task_id']
        claim = cmd(s,'claim',tid)
        s = advance(s,cid='before-maintenance-claim')
        s,r = apply(s,claim,CURATOR,FACT)
        self.assertIn('revision_rebase',r)
        c,f = completion(s,tid)
        s = advance(s,cid='before-maintenance-complete')
        s,r = apply(s,c,CURATOR,f)
        self.assertIn('revision_rebase',r)
        self.assertEqual(task(s,tid)['status'],'completed')
        self.assert_replay(anchor,s)

    def test_parallel_proposal_does_not_block_cultivation_open(self):
        s,f = setup()
        s,_ = begin(s,f)
        c,cf = open_command(s,f)
        advanced,_ = propose(s,f)
        out,r = apply(advanced,c,CURATOR,cf)
        self.assertIn('revision_rebase',r)
        self.assertEqual(out['approval_gate']['status'],'awaiting_selection')
        self.assert_replay(s,out)

    def test_real_projector_reconciliation_does_not_block_open(self):
        s = installed()
        # Fixture adds a real pending scientific result, before the replay anchor.
        task(s,'a').update(deepcopy(task(state(),'a')))
        s,_ = apply(s,cmd(s,'claim','a'),W1,FACT)
        s = finish(s,'a',W1)
        c,f = open_command(s)
        ref = gref(s)
        updates = plan(s,ref)
        self.assertTrue(updates)
        project = cmd(s,'reconcile_outbox',None,{'graph_ref':ref,'updates':updates})
        advanced,_ = apply(s,project,PROJECTOR,replace(FACT,artifact={'graph_ref':ref}))
        out,r = apply(advanced,c,CURATOR,f)
        self.assertIn('revision_rebase',r)
        self.assert_replay(s,out)

    def test_enabled_schedule_prepare_and_matching_ack_after_worker_advance(self):
        s = installed()
        cv.schedule_intent(s,3,'inspected',EMPTY['epoch'],FACT.now)
        anchor = deepcopy(s)
        c,f = schedule_command(s,'cultivation_schedule_prepare')
        advanced = advance(s)
        s,r = apply(advanced,c,CURATOR,f)
        self.assertIn('revision_rebase',r)
        self.assertEqual(s['_engine']['cultivation']['pending_effect']['status'],'prepared')
        c,f = schedule_command(s,'cultivation_schedule_ack_matching')
        s = advance(s,cid='before-schedule-ack')
        s,r = apply(s,c,CURATOR,f)
        self.assertIn('revision_rebase',r)
        self.assertFalse(r['response']['external_mutation'])
        self.assertIsNone(s['_engine']['cultivation']['pending_effect'])
        self.assert_replay(anchor,s)

    def test_actual_cadence_change_ack_rebases_only_after_preparation(self):
        s = installed()
        cv.schedule_intent(s,6,'waiting-for-research',EMPTY['epoch'],FACT.now)
        anchor = deepcopy(s)
        c,f = schedule_command(s,'cultivation_schedule_prepare')
        advanced = advance(s)
        s,r = apply(advanced,c,CURATOR,f)
        self.assertIn('revision_rebase',r)
        c,f = schedule_command(s,'cultivation_schedule_ack',**observation(hours=6))
        advanced = advance(s,cid='before-changed-cadence-ack')
        wrong = replace(f,cultivation={**f.cultivation,
            'scheduler':{**f.cultivation['scheduler'],'hours':3}})
        with self.assertRaises(Rejected):
            apply(advanced,c,CURATOR,wrong)
        out,r = apply(advanced,c,CURATOR,f)
        self.assertIn('revision_rebase',r)
        self.assertEqual(out['_engine']['cultivation']['scheduler']['last_observation']['hours'],6)
        self.assertIsNone(out['_engine']['cultivation']['pending_effect'])
        self.assert_replay(anchor,out)

    def test_disabled_effect_stays_strict_even_after_unrelated_advance(self):
        s = installed()
        cv.schedule_intent(s,None,'idle-exhausted',EMPTY['epoch'],FACT.now)
        c,f = schedule_command(s,'cultivation_schedule_prepare')
        with self.assertRaisesRegex(Rejected,'changed or non-enabled'):
            apply(advance(s),c,CURATOR,f)

    def test_worker_claim_can_advance_during_maintenance_open(self):
        s = installed()
        task(s,'a').update(deepcopy(task(state(),'a')))
        c,f = open_command(s)
        advanced,_ = apply(s,cmd(s,'claim','a'),W1,FACT)
        out,r = apply(advanced,c,CURATOR,f)
        self.assertIn('revision_rebase',r)
        self.assertEqual(task(out,'a')['status'],'running')
        self.assert_replay(s,out)

    def test_stale_scheduler_readback_generation_and_config_fail_closed(self):
        s = installed()
        cv.schedule_intent(s,3,'inspected',EMPTY['epoch'],FACT.now)
        advanced = advance(s)
        for changes in ({'observed_at':'2026-11-15T03:00:00Z'},
                        {'enabled':False}, {'prompt_sha256':'b'*64}):
            c,f = schedule_command(s,'cultivation_schedule_prepare',**changes)
            with self.subTest(changes=changes), self.assertRaises(Rejected):
                apply(advanced,c,CURATOR,f)
        c,f = schedule_command(s,'cultivation_schedule_prepare')
        c['data']['generation'] += 1
        with self.assertRaises(Rejected):
            apply(advanced,c,CURATOR,f)
        c,f = schedule_command(s,'cultivation_schedule_prepare')
        modified=deepcopy(advanced)
        modified['_engine']['cultivation']['pending_effect']['status']='prepared'
        with self.assertRaises(Rejected):
            apply(modified,c,CURATOR,f)

    def test_hold_control_history_and_same_actor_fail_closed(self):
        s = installed()
        c,f = open_command(s)
        held,_ = apply(s,cmd(s,'pause',None),HUMAN,
                        replace(FACT,user_decision={'decision_ref':'actual-user'}))
        resumed,_ = apply(held,cmd(held,'resume',None),HUMAN,
                           replace(FACT,user_decision={'decision_ref':'actual-user'}))
        with self.assertRaises(Rejected):
            apply(resumed,c,CURATOR,f)
        changed = replace(FACT,control={**FACT.control,'unrelated_new_control':True})
        with self.assertRaises(Rejected):
            apply(advance(s,changed),c,CURATOR,f)
        incomplete = advance(s)
        incomplete['_engine']['journal'].pop()
        with self.assertRaises(Rejected):
            apply(incomplete,c,CURATOR,f)
        own,_ = apply(s,c,CURATOR,f)
        duplicate = {**c,'id':'new-id-same-wake'}
        with self.assertRaises(Rejected):
            apply(own,duplicate,CURATOR,f)

    def test_owner_and_artifact_guards_still_apply(self):
        s,tid = open_claim(installed())
        c,f = completion(s,tid)
        advanced = advance(s)
        for changed in ({**c,'generation':c['generation']+1},
                        {**c,'lease_token':'not-owner'}):
            with self.assertRaises(Rejected):
                apply(advanced,changed,CURATOR,f)
        with self.assertRaises(Rejected):
            apply(advanced,c,CURATOR,replace(f,artifact=None))
        with self.assertRaises(Rejected):
            apply(advanced,c,CURATOR,replace(f,now='2026-11-15T06:00:00Z'))
        f.cultivation['pass']['outcome']='no-op'
        with self.assertRaises(Rejected):
            apply(advanced,c,CURATOR,f)

    def test_ordinary_owner_heartbeat_and_stale_claim_capacity_guard(self):
        s = state()
        s,_ = apply(s,cmd(s,'claim','a'),W1,FACT)
        c = cmd(s,'heartbeat','a')
        stale_claim = cmd(s,'claim','c',cid='stale-ordinary-claim')
        advanced,_ = apply(s,cmd(s,'claim','b'),W2,FACT)
        out,r = apply(advanced,c,W1,FACT)
        self.assertIn('revision_rebase',r)
        self.assertEqual(r['revision_rebase']['policy'],'guarded-operation-v1')
        self.assert_replay(s,out)
        with self.assertRaisesRegex(Rejected, 'Research capacity'):
            apply(advanced,stale_claim,Principal('W3','worker'),FACT)
