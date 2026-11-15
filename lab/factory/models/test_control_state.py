import unittest
from copy import deepcopy
from dataclasses import replace
from control_state import Facts, Principal, Rejected, apply, initial, may_dispatch

WORKER=Principal('W1','worker'); USER=Principal('front-desk','front_desk'); HEALTH=Principal('HEALTH','health')
EMPTY=Facts(exhausted_by_synthesis=True,ideation_lease_owned=True,registered_workers=('W1','W2','W3'))
COMMIT='a'*40

def event(state,kind,data=None,id=None):
    return {'id':id or f"e{state['revision']}:{kind}",'type':kind,'expected_revision':state['revision'],'data':data or {}}

def ideating():
    s=initial();return apply(s,event(s,'ExhaustionConfirmed'),WORKER,EMPTY)[0]

def waiting():
    s=ideating();f=replace(EMPTY,verified_proposal_commits=frozenset({COMMIT}))
    return apply(s,event(s,'ProposalRecorded',{'commit':COMMIT,'option_ids':['A','B']}),WORKER,f)[0]

class ControlTests(unittest.TestCase):
    def test_idle_not_exhaustion(self):
        s=initial()
        with self.assertRaises(Rejected): apply(s,event(s,'ExhaustionConfirmed'),WORKER,Facts())
    def test_pending_work_blocks_ideation(self):
        for field in ['ready','running','pending_review','pending_synthesis','pending_intake','unresolved_operations']:
            with self.subTest(field=field):
                s=initial()
                with self.assertRaises(Rejected): apply(s,event(s,'ExhaustionConfirmed'),WORKER,replace(EMPTY,**{field:1}))
    def test_need_ideation_lease(self):
        s=initial()
        with self.assertRaises(Rejected): apply(s,event(s,'ExhaustionConfirmed'),WORKER,replace(EMPTY,ideation_lease_owned=False))
    def test_exhaustion_changes_mode(self): self.assertEqual(ideating()['mode'],'ideating')
    def test_does_not_mutate_input(self):
        s=initial();before=deepcopy(s);apply(s,event(s,'ExhaustionConfirmed'),WORKER,EMPTY);self.assertEqual(s,before)
    def test_stale_revision_rejected(self):
        s=initial();e=event(s,'ExhaustionConfirmed');e['expected_revision']=9
        with self.assertRaises(Rejected): apply(s,e,WORKER,EMPTY)
    def test_identical_retry_no_second_effects(self):
        s=ideating();e=event(s,'ProposalRecorded',{'commit':COMMIT,'option_ids':['A']});f=replace(EMPTY,verified_proposal_commits=frozenset({COMMIT}))
        s,fx=apply(s,e,WORKER,f);self.assertEqual(len(fx),2)
        again,fx=apply(s,e,WORKER,f);self.assertEqual(again,s);self.assertEqual(fx,[])
    def test_changed_retry_rejected(self):
        s=initial();e=event(s,'ExhaustionConfirmed');s,_=apply(s,e,WORKER,EMPTY);e['data']={'different':True}
        with self.assertRaises(Rejected): apply(s,e,WORKER,EMPTY)
    def test_changed_actor_under_same_id_rejected(self):
        s=initial();e=event(s,'ExhaustionConfirmed');s,_=apply(s,e,WORKER,EMPTY)
        with self.assertRaises(Rejected): apply(s,e,Principal('W2','worker'),EMPTY)
    def test_proposal_needs_artifact_readback(self):
        s=ideating()
        with self.assertRaises(Rejected): apply(s,event(s,'ProposalRecorded',{'commit':COMMIT,'option_ids':['A']}),WORKER,EMPTY)
    def test_new_work_blocks_proposal_hold(self):
        s=ideating();f=replace(EMPTY,ready=1,verified_proposal_commits=frozenset({COMMIT}))
        with self.assertRaises(Rejected): apply(s,event(s,'ProposalRecorded',{'commit':COMMIT,'option_ids':['A']}),WORKER,f)
    def test_authorized_continuation_aborts_ideation_without_user(self):
        s=ideating();s,_=apply(s,event(s,'AuthorizedWorkArrived'),WORKER,replace(EMPTY,continuation_verified=True));self.assertEqual(s['mode'],'running')
    def test_no_research_during_hold(self):
        s=waiting()
        for kind in ['research','discovery','review','synthesis','plan','ideate','publish']:
            self.assertFalse(may_dispatch(s,kind))
        self.assertTrue(may_dispatch(s,'reconcile'))
    def test_hold_not_cleared_by_health(self):
        s=waiting();s,_=apply(s,event(s,'HealthRecorded',{'health':'healthy'}),HEALTH,Facts());self.assertEqual(s['mode'],'awaiting_approval')
    def test_worker_cannot_forge_user_via_payload(self):
        s=waiting();e=event(s,'ProposalApproved',{'commit':COMMIT,'option_ids':['A'],'actor':'human'})
        with self.assertRaises(Rejected): apply(s,e,WORKER,replace(EMPTY,human_decision_ref='user-message',human_selected_ids=('A',),human_proposal_commit=COMMIT))
    def test_frontdesk_role_alone_is_not_approval(self):
        s=waiting()
        with self.assertRaises(Rejected): apply(s,event(s,'ProposalApproved',{'commit':COMMIT,'option_ids':['A']}),USER,Facts())
    def test_exact_scope_approval(self):
        s=waiting();f=replace(EMPTY,human_decision_ref='message-123',human_selected_ids=('B',),human_proposal_commit=COMMIT,gate_suspended_workers=('W1','W3'))
        s,fx=apply(s,event(s,'ProposalApproved',{'commit':COMMIT,'option_ids':['B']}),USER,f)
        self.assertEqual(s['mode'],'running');self.assertEqual(s['authorizations'][0]['option_ids'],['B']);self.assertEqual(fx[-1]['payload']['worker_ids'],['W1','W3'])
    def test_scope_expansion_rejected(self):
        s=waiting();f=replace(EMPTY,human_decision_ref='m',human_selected_ids=('A',),human_proposal_commit=COMMIT)
        with self.assertRaises(Rejected): apply(s,event(s,'ProposalApproved',{'commit':COMMIT,'option_ids':['A','B']}),USER,f)
    def test_wrong_commit_rejected(self):
        s=waiting();f=replace(EMPTY,human_decision_ref='m',human_selected_ids=('A',),human_proposal_commit='b'*40)
        with self.assertRaises(Rejected): apply(s,event(s,'ProposalApproved',{'commit':COMMIT,'option_ids':['A']}),USER,f)
    def test_generic_resume_preserves_approval_hold(self):
        s=waiting();f=replace(EMPTY,human_decision_ref='m')
        s,_=apply(s,event(s,'UserPaused'),USER,f);self.assertEqual(s['mode'],'paused')
        s,fx=apply(s,event(s,'UserResumed'),USER,f);self.assertEqual(s['mode'],'awaiting_approval');self.assertEqual(fx,[])
    def test_new_user_question_does_not_approve_slate(self):
        s=waiting();f=replace(EMPTY,human_decision_ref='m',human_request_id='new-question')
        s,fx=apply(s,event(s,'UserRequestAuthorized',{'request_id':'new-question'}),USER,f)
        self.assertEqual(s['mode'],'running');self.assertNotIn('option_ids',s['authorizations'][0]);self.assertEqual(fx[0]['kind'],'ArchiveUnselectedProposals')
    def test_user_pause_requires_explicit_resume(self):
        s=initial();f=replace(EMPTY,human_decision_ref='m',human_request_id='new')
        s,_=apply(s,event(s,'UserPaused'),USER,f)
        with self.assertRaises(Rejected): apply(s,event(s,'UserRequestAuthorized',{'request_id':'new'}),USER,f)
    def test_unknown_event_rejected(self):
        s=initial()
        with self.assertRaises(Rejected): apply(s,event(s,'AutomaticallyDeclareProof'),WORKER,EMPTY)
    def test_journal_and_intents_recorded_without_delivery_claim(self):
        s=waiting();self.assertEqual(s['proposal']['notification'],'pending');self.assertEqual(len(s['journal']),2);self.assertTrue(all(x['status']=='pending' for x in s['outbox']))
    def test_deterministic_replay_of_control_inputs(self):
        s=initial();steps=[]
        for kind,data,actor,facts in [('ExhaustionConfirmed',{},WORKER,EMPTY),('ProposalRecorded',{'commit':COMMIT,'option_ids':['A']},WORKER,replace(EMPTY,verified_proposal_commits=frozenset({COMMIT}))),('HealthRecorded',{'health':'degraded'},HEALTH,Facts())]:
            e=event(s,kind,data);steps.append((e,actor,facts));s,_=apply(s,e,actor,facts)
        replay=initial()
        for e,a,f in steps: replay,_=apply(replay,e,a,f)
        self.assertEqual(replay,s)

if __name__=='__main__': unittest.main(verbosity=2)
