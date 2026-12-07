"""Original proposal recovery: real verifier/reducer, synthetic Git and no live writes."""
from copy import deepcopy
from dataclasses import replace
from datetime import datetime
import hashlib
import json
from pathlib import Path
import sys
from urllib.error import HTTPError
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
import frontdesk
import proposal_recovery as recovery
import runner
from machine import (Facts, Principal, Rejected, SCIENCE, PARALLEL_PROPOSALS,
                     apply, digest, replay, task)
from standing_questions import capture_context
from test_engine import FACT, W2, HEALTH, cmd
from test_standing_questions import API as EvidenceAPI, POLICY, evidence_state, proposal
from test_outbox_reconcile_portfolio import gref

COORD, POOL = runner.COORD, runner.POOL
COMMIT, PIN, MOVED, AFTER, MAIN, ADMIN_TREE = [x * 40 for x in 'abcdef']
RUN, CLAIM_ID = 'W2-original-proposal', 'original-ideate'
TID = 'ideate:' + CLAIM_ID
PREFIX = 'lab/factory/proposals/original-epoch/' + RUN + '/'
REF = dict(branch=COORD, commit=COMMIT, report_path=PREFIX+'PROPOSALS.md',
           result_path=PREFIX+'PROPOSALS.json')
CLAIMED, WRITTEN, WHEN = ('2026-11-15T04:00:00Z', '2026-11-15T04:02:00Z',
                         '2026-11-15T08:00:00Z')
TOKEN = 'fixture-private-owner-token'
FRONT = Principal('FRONT_DESK', 'front_desk', 'main:exact-user-authorization')


def control():
    value = deepcopy(POLICY)
    value['on_exhaustion']['proposal_preparation'] = PARALLEL_PROPOSALS
    value['budgets']['max_running_maintenance_tasks'] = 1
    return value


def claimed():
    state = evidence_state()
    state['tasks'] = [t for t in state['tasks'] if t['kind'] not in SCIENCE or t['id'] == 'a']
    state['_engine']['attempt_mode'] = 'v4'
    state['_engine']['cultivation'] = {
        'config': {'project_id': 'graph-fixture'},
        'scheduler': {'state': 'running', 'generation': 84},
        'pending_effect': {'generation': 84, 'status': 'awaiting-ack'},
    }
    state['workers']['CURATOR'] = {'current_task': 'curator-original'}
    state['tasks'].append(dict(
        id='curator-original', kind='maintenance', question_id='graph-fixture',
        status='running', generation=1, attempt=1, resource_keys=['graph-maintenance'],
        authored_by=[], owner=dict(worker_id='CURATOR', run_id='curator-same-run',
            token='curator-private-token', generation=1, claimed_at=CLAIMED,
            heartbeat_at=CLAIMED, lease_expires_at='2026-11-15T12:00:00Z')))
    policy = control()
    context = capture_context(EvidenceAPI(state), policy)
    facts = replace(FACT, control=policy, now=CLAIMED, lease_token=TOKEN, ideation_context=context)
    command = cmd(state, 'ideate', None, cid=CLAIM_ID)
    command['run_id'] = RUN
    return apply(state, command, W2, facts)[0]


def command(state, cid='frontdesk:recover-proposal-fixture'):
    return dict(schema='lab-command-v1', id=cid, type='recover_proposal', task_id=TID,
                expected_revision=state['revision'],
                data=dict(version=1, source_run_id=RUN, source_generation=1, artifact=deepcopy(REF)))


def decision(command):
    return dict(decision_ref='chat:actual-recovery-authority', task_id=TID,
                source_run_id=RUN, source_generation=1,
                recovery_command_hash=digest(command['data']))


def facts(command, verified, **kw):
    return replace(FACT, now=WHEN, control=control(), proposal=verified,
                   user_decision=decision(command), **kw)


def blob(text):
    raw = text.encode('utf-8')
    return hashlib.sha1(('blob '+str(len(raw))).encode()+b'\0'+raw).hexdigest()


class API:
    """Immutable Git bytes, pinned coordination state and head-CAS publication."""
    def __init__(self, state=None):
        self.pool = deepcopy(state or claimed())
        self.pin = PIN
        self.control = control()
        self.evidence = EvidenceAPI(self.pool)
        self.files = {
            REF['report_path']: '# Original proposal\nPreserve the Ω evidence boundary.\n',
            REF['result_path']: json.dumps(proposal(task(self.pool, TID))),
        }
        self.trees = {}
        self.rebuild()
        self.metadata = dict(sha=COMMIT,
            author=dict(name='Original author', email='author@example.invalid', date=WRITTEN),
            committer=dict(name='Original committer', email='committer@example.invalid', date=WRITTEN))
        self.comparison = 'ahead'
        self.reads, self.writes, self.receipts = [], [], {}
        self.race = None
        self.crash_receipt = False
        self.auth = None

    def rebuild(self):
        entries = [dict(path=PREFIX.rstrip('/'), type='tree', mode='040000')]
        entries += [dict(path=path, type='blob', mode='100644', sha=blob(text),
                         size=len(text.encode('utf-8'))) for path, text in sorted(self.files.items())]
        self.trees = {ref: dict(truncated=False, tree=deepcopy(entries))
                      for ref in (COMMIT, PIN, MOVED, AFTER)}

    def head(self, branch):
        assert branch == COORD
        self.reads.append(('head', branch))
        return self.pin

    def request(self, method, path, body=None):
        assert method == 'GET'
        self.reads.append(('request', path))
        if path.startswith('compare/'):
            return {'status': self.comparison}
        if path == 'git/commits/'+COMMIT:
            return deepcopy(self.metadata)
        if path == 'git/ref/heads/main':
            return {'object': {'sha': MAIN}}
        if path == 'git/commits/'+MAIN:
            return {'tree': {'sha': ADMIN_TREE}}
        if path.startswith('git/trees/') and path.endswith('?recursive=1'):
            key = path[len('git/trees/'):].split('?')[0]
            if key == ADMIN_TREE and self.auth:
                return {'truncated': False, 'tree': [dict(
                    path=frontdesk.PREFIX+self.auth['id']+'.json',
                    type='blob', mode='100644', sha='7'*40)]}
            return deepcopy(self.trees[key])
        raise AssertionError(path)

    def read(self, ref, path):
        self.reads.append(('read', ref, path))
        if ref == COMMIT:
            text = self.files.get(path)
            return text, blob(text) if text is not None else None
        return self.evidence.read(ref, path)

    def json(self, ref, path):
        self.reads.append(('json', ref, path))
        if path == POOL:
            assert ref in {COORD, self.pin}
            return deepcopy(self.pool), 'pool-blob'
        if ref == 'main':
            return deepcopy({'lab/factory/CONTROL.json': self.control,
                             'lab/factory/INBOX.json': {'seeds': FACT.intake}}.get(path)), '8'*40
        if ref == COMMIT:
            text, sha = self.read(ref, path)
            return json.loads(text) if text else None, sha
        if ref == MAIN and self.auth and path == frontdesk.PREFIX+self.auth['id']+'.json':
            return deepcopy(self.auth), '7'*40
        return deepcopy(self.receipts.get(path)), 'receipt-blob' if path in self.receipts else None

    def put(self, branch, path, body, sha=None, message=None, *, expected_head=None):
        assert branch == COORD
        if path == POOL:
            assert expected_head == self.pin
            if self.race:
                case, self.race = self.race, None
                self.pin = MOVED
                if case == 'changed':
                    self.trees[MOVED]['tree'][-1]['sha'] = '0'*40
                else:
                    self.trees[MOVED]['tree'].append(dict(
                        self.trees[MOVED]['tree'][-1],
                        path='lab/factory/proposals/other-epoch/'+RUN+'/partial/NOTES.md'))
                raise HTTPError('fixture', 409, 'head moved', {}, None)
            self.writes.append((path, expected_head))
            self.pool = deepcopy(body)
            self.pin = AFTER
        else:
            if self.crash_receipt:
                self.crash_receipt = False
                raise RuntimeError('fixture crash after canonical write')
            self.receipts[path] = deepcopy(body)
            self.writes.append((path, expected_head))


def verified():
    api = API()
    c = command(api.pool)
    return api, c, recovery.capture(api, api.pool, c, PIN)


class ProposalRecovery(unittest.TestCase):
    def test_original_slate_identity_authorship_and_background_are_preserved(self):
        api, c, value = verified()
        state = api.pool
        before = deepcopy(state)
        out, receipt = apply(state, c, FRONT, facts(c, value))
        self.assertEqual(receipt['status'], 'accepted')
        old, completed = task(before, TID), task(out, TID)
        self.assertEqual(completed['status'], 'completed')
        self.assertEqual(completed['authored_by'], ['W2'])
        self.assertEqual(completed['result'], REF)
        self.assertEqual(completed['generation'], old['generation'])
        self.assertEqual(completed['attempt'], old['attempt'])
        self.assertEqual(completed['ideation_context'], old['ideation_context'])
        self.assertEqual(completed['attempt_history'][-1],
                         {**old['owner'], 'disposition': 'proposal-recovered'})
        self.assertIsNone(out['workers']['W2']['current_task'])
        self.assertEqual(completed['proposal_recovery']['recovered_by'], 'FRONT_DESK')
        self.assertEqual(out['approval_gate']['status'], 'awaiting_selection')
        self.assertEqual(out['approval_gate']['options'], value['options'])
        self.assertEqual(out['approval_gate']['approved_ids'], [])
        self.assertEqual(out['_engine']['mode'], 'running')
        self.assertEqual(out['questions'], before['questions'])
        self.assertEqual([t['id'] for t in out['tasks']], [t['id'] for t in before['tasks']])
        self.assertEqual(task(out, 'curator-original'), task(before, 'curator-original'))
        self.assertEqual(out['_engine']['cultivation'], before['_engine']['cultivation'])
        self.assertEqual(out['workers']['CURATOR'], before['workers']['CURATOR'])
        effects = out['_engine']['outbox'][len(before['_engine']['outbox']):]
        self.assertEqual([e['kind'] for e in effects], ['NotifyProposal'])
        self.assertNotIn(TOKEN, json.dumps(receipt))
        self.assertEqual(api.pool, before)
        self.assertEqual(replay(before, out['_engine']['journal'][len(before['_engine']['journal']):],
                                out['_engine']['contexts']), out)
        self.assertEqual(apply(out, c, FRONT, facts(c, None)), (out, receipt))
        changed = deepcopy(c)
        changed['data']['artifact']['commit'] = '9'*40
        with self.assertRaisesRegex(Rejected, 'collision'):
            apply(out, changed, FRONT, facts(changed, value))

    def test_authority_and_original_identity_fail_closed(self):
        for case in ('worker', 'health', 'other-admin', 'no-authority', 'decision', 'decision-hash',
                     'paused', 'disabled', 'legacy', 'early', 'recent-heartbeat', 'task',
                     'run', 'generation', 'lease-token', 'attempt-id', 'version', 'data-extra',
                     'slot', 'replaced', 'history', 'gate', 'new-slate', 'another-ideator',
                     'prior-proposal', 'receipt', 'missing-receipt', 'facts', 'stale'):
            with self.subTest(case=case):
                api, c, value = verified()
                state = api.pool
                p, f = FRONT, facts(c, value)
                owner = task(state, TID)['owner']
                if case=='worker': p=W2
                if case=='health': p=HEALTH
                if case=='other-admin': p=Principal('someone', 'front_desk', 'main:auth')
                if case=='no-authority': p=Principal('FRONT_DESK', 'front_desk')
                if case=='decision': f=replace(f, user_decision=None)
                if case=='decision-hash': f=replace(f, user_decision={**f.user_decision,'recovery_command_hash':'wrong'})
                if case=='paused': state['_engine']['mode']='paused'
                if case=='disabled': f=replace(f, control={**f.control,'enabled':False})
                if case=='legacy': task(state,TID).pop('proposal_preparation')
                if case=='early': f=replace(f,now='2026-11-15T06:59:00Z')
                if case=='recent-heartbeat': owner['heartbeat_at']='2026-11-15T07:00:00Z'
                if case=='task': c['task_id']='missing'
                if case=='run': c['data']['source_run_id']='replacement'
                if case=='generation': c['data']['source_generation']=2
                if case=='lease-token': c['lease_token']=TOKEN
                if case=='attempt-id': c['attempt_id']='attempt-replacement'
                if case=='version': c['data']['version']=True
                if case=='data-extra': c['data']['select_option']='not-authorized'
                if case=='slot': state['workers']['W2']['current_task']='other'
                if case=='replaced': owner['run_id']='replacement'
                if case=='history': task(state,TID)['attempt_history']=[{'disposition':'empty-ideation-fenced'}]
                if case=='gate': state['approval_gate']['task_id']='other'
                if case=='new-slate': state['approval_gate']['proposal_commit']='9'*40
                if case=='another-ideator':
                    state['tasks'].append(dict(task(state,TID),id='ideate:other'))
                if case=='prior-proposal':
                    state['_engine']['journal'].append({'type':'propose','command':{'task_id':TID}})
                if case=='receipt': state['_engine']['receipts'][CLAIM_ID]['response']['owner']['generation']=2
                if case=='missing-receipt': state['_engine']['receipts'].pop(CLAIM_ID)
                if case=='facts': f=replace(f,proposal=None)
                if case=='stale': c['expected_revision']-=1
                before=deepcopy(state)
                with self.assertRaises(Rejected):
                    apply(state,c,p,f)
                self.assertEqual(state,before)

    def test_current_exhaustion_and_standing_discovery_checks_remain(self):
        for case in ('new-science','intake','health','followon','standing-pin',
                     'standing-evidence','missing-evidence','discovery'):
            with self.subTest(case=case):
                api, c, value = verified()
                f=facts(c,value)
                if case=='new-science':
                    api.pool['tasks'].append(dict(id='new-science',kind='research',status='ready'))
                if case=='intake':
                    f=replace(f,intake=(*f.intake,{'id':'new-intake','intent':'research'}))
                if case=='health': api.pool['_engine']['health']='needs_attention'
                if case=='followon': api.pool['_engine']['deferred_followons']=[{'status':'armed'}]
                if case in {'new-science','intake','health','followon'}:
                    with self.assertRaises(Rejected): apply(api.pool,c,FRONT,f)
                    continue
                body=json.loads(api.files[REF['result_path']])
                if case=='standing-pin': body['standing_questions_ref']['commit']='9'*40
                if case=='standing-evidence': body['synthesis']['evidence'][0]['commit']='9'*40
                if case=='missing-evidence':
                    source=body['synthesis']['evidence'][0]
                    api.evidence.documents.pop((source['commit'],source['path']))
                if case=='discovery': body['options'][0]['discovery_candidate_ids']=['unadmitted']
                api.files[REF['result_path']]=json.dumps(body)
                api.rebuild()
                with self.assertRaises(Rejected):
                    recovery.capture(api,api.pool,c,PIN)

    def test_full_original_namespace_bytes_ancestry_and_time_window(self):
        for case in ('changed','truncated','duplicate','symlink','extra','missing-root',
                     'missing-report','missing-result','cross-epoch','bad-hash','bad-size',
                     'non-ancestor','before-claim','after-lease','naive-time','wrong-commit',
                     'wrong-ref-run','wrong-ref-file','extra-ref-field'):
            with self.subTest(case=case):
                api=API(); c=command(api.pool); entries=api.trees[PIN]['tree']
                if case=='changed': entries[-1]['sha']='0'*40
                if case=='truncated': api.trees[PIN]['truncated']=True
                if case=='duplicate': entries.append(deepcopy(entries[-1]))
                if case=='symlink': entries[-1]['mode']='120000'
                if case=='extra': entries.append(dict(entries[-1],path=PREFIX+'NOTES.md'))
                if case=='missing-root': entries.pop(0)
                if case=='missing-report': api.files.pop(REF['report_path']);api.rebuild()
                if case=='missing-result': api.files.pop(REF['result_path']);api.rebuild()
                if case=='cross-epoch':
                    entries.append(dict(entries[-1],path='lab/factory/proposals/other/'+RUN+'/partial/NOTES.md'))
                if case=='bad-hash':
                    for ref in (COMMIT,PIN): api.trees[ref]['tree'][-1]['sha']='0'*40
                if case=='bad-size':
                    for ref in (COMMIT,PIN): api.trees[ref]['tree'][-1]['size']+=1
                if case=='non-ancestor': api.comparison='diverged'
                if case=='before-claim': api.metadata['committer']['date']='2026-11-15T03:59:00Z'
                if case=='after-lease': api.metadata['committer']['date']='2026-11-15T07:01:00Z'
                if case=='naive-time': api.metadata['committer']['date']='2026-11-15T04:02:00'
                if case=='wrong-commit': api.metadata['sha']='0'*40
                if case=='wrong-ref-run':
                    c['data']['artifact']['report_path']=REF['report_path'].replace(RUN,'wrong-run')
                if case=='wrong-ref-file': c['data']['artifact']['result_path']=PREFIX+'OTHER.json'
                if case=='extra-ref-field': c['data']['artifact']['methods_path']=PREFIX+'METHODS.json'
                with self.assertRaises(Rejected):
                    recovery.capture(api,api.pool,c,PIN)
                self.assertEqual(api.writes,[])

    def test_ordinary_expired_propose_and_nonempty_fence_still_reject(self):
        api,c,value=verified()
        ordinary=cmd(api.pool,'propose',TID,{'artifact':REF})
        with self.assertRaisesRegex(Rejected,'Lease expired'):
            apply(api.pool,ordinary,W2,facts(c,value))
        fence=cmd(api.pool,'fence_empty_ideation',TID,
                  {'source_run_id':RUN,'source_generation':1})
        with self.assertRaises(Rejected):
            apply(api.pool,fence,HEALTH,replace(facts(c,value),artifact=None))

    def test_recovered_proposal_notification_reconciles_after_actual_selection(self):
        from outbox_reconcile import plan
        from test_outbox_reconcile_portfolio import PROJECTOR
        api,c,value=verified()
        f=facts(c,value)
        waiting,_=apply(api.pool,c,FRONT,f)
        effect=waiting['_engine']['outbox'][-1]
        self.assertEqual(effect['kind'],'NotifyProposal')
        self.assertNotIn(effect['id'],{x['effect_id'] for x in plan(waiting,gref(waiting))})
        approval={'proposal_commit':COMMIT,'option_ids':[value['option_ids'][0]],'decision_ref':'chat:separate-selection'}
        choose=cmd(waiting,'approve',None,approval)
        selected,_=apply(waiting,choose,FRONT,replace(f,user_decision=approval))
        graph=gref(selected)
        updates=plan(selected,graph)
        update=next(x for x in updates if x['effect_id']==effect['id'])
        self.assertEqual(update['status'],'superseded')
        self.assertEqual(update['delivery_verification'],'unknown')
        reconcile=cmd(selected,'reconcile_outbox',None,{'graph_ref':graph,'updates':updates})
        done,_=apply(selected,reconcile,PROJECTOR,replace(f,artifact={'graph_ref':graph}))
        self.assertNotIn(effect['id'],{x['effect_id'] for x in plan(done,gref(done))})


class HostIntegration(unittest.TestCase):
    def authorization(self,api):
        return dict(schema='lab-frontdesk-authorization-v1',id='recover-proposal-fixture',
                    user_words='Recover the original preserved proposal.',
                    user_decision_ref='chat:actual-user-authority',command=command(api.pool))

    def clock(self):
        class Clock:
            @staticmethod
            def now(tz): return datetime.fromisoformat(WHEN.replace('Z','+00:00'))
        return patch.object(frontdesk,'datetime',Clock)

    def test_actual_admin_record_and_embedded_receipt_recover_after_crash(self):
        api=API();api.auth=self.authorization(api);api.crash_receipt=True
        with self.clock():
            with self.assertRaisesRegex(RuntimeError,'after canonical write'):
                frontdesk.run(api)
            self.assertEqual(task(api.pool,TID)['status'],'completed')
            api.reads=[]
            receipts=frontdesk.run(api)
        self.assertEqual(receipts[0]['status'],'accepted')
        self.assertEqual(sum(path==POOL for path,_ in api.writes),1)
        self.assertFalse(any(item[0]=='read' for item in api.reads))
        self.assertFalse(any(item[:2]==('request','git/commits/'+COMMIT) for item in api.reads))
        self.assertNotIn(TOKEN,json.dumps(receipts))

    def test_head_race_rechecks_changed_and_cross_epoch_original_evidence(self):
        for race in ('changed','cross-epoch'):
            with self.subTest(race=race):
                api=API();api.auth=self.authorization(api);api.race=race
                before=deepcopy(api.pool)
                with self.clock(): receipts=frontdesk.run(api)
                self.assertEqual(receipts[0]['status'],'rejected')
                self.assertEqual(api.pool,before)
                self.assertIn(('json',PIN,POOL),api.reads)
                self.assertIn(('json',MOVED,POOL),api.reads)
                self.assertIn(('request','git/trees/'+MOVED+'?recursive=1'),api.reads)
                self.assertFalse(any(path==POOL for path,_ in api.writes))

    def test_worker_lane_cannot_use_the_admin_recovery_command(self):
        api=API();c=command(api.pool,cid='worker-forged-recovery')
        with patch.object(runner,'now',return_value=WHEN):
            receipt=runner.process(api,c,'W2',
                {'branch':'research/commands-w2','commit':'3'*40,'path':'fixture.json'},
                {'enabled':True})
        self.assertEqual(receipt['status'],'rejected')
        self.assertEqual(task(api.pool,TID)['status'],'running')
        self.assertFalse(any(path==POOL for path,_ in api.writes))


if __name__ == '__main__':
    unittest.main()

