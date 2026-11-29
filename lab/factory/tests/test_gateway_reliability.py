"""Retries, verified archive cache, poison-input isolation and diagnostic safety."""
from copy import deepcopy
from io import StringIO
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engine'))
import runner
from machine import canonical,digest,Rejected
from state_store import pack,PREFIX
from test_segmented_storage import fixture,FakeGit


class ReadRetries(unittest.TestCase):
    def test_get_honors_short_rate_limit_reset(self):
        error=HTTPError('private-url',403,'secret body',{'X-RateLimit-Remaining':'0','X-RateLimit-Reset':'102'},None)
        api=runner.API('secret-token')
        with patch('runner.time.time',return_value=100),patch('runner.time.sleep') as sleep,\
             patch('runner.urlopen',side_effect=[error,StringIO('{"ok":true}')]) as request:
            self.assertEqual(api.request('GET','git/refs'),{'ok':True})
        sleep.assert_called_once_with(2)
        self.assertEqual(request.call_count,2)
        self.assertEqual(api.read_retries,1)

    def test_permission_and_long_reset_do_not_spin(self):
        for headers in ({},{'X-RateLimit-Remaining':'0','X-RateLimit-Reset':'1000'}):
            with self.subTest(headers=headers),patch('runner.time.time',return_value=100),\
                 patch('runner.time.sleep') as sleep,patch('runner.urlopen',side_effect=HTTPError('secret',403,'secret',headers,None)) as request:
                with self.assertRaises(HTTPError):runner.API('secret').request('GET','contents/x')
                self.assertEqual(request.call_count,1);sleep.assert_not_called()

    def test_write_is_never_retried_after_ambiguous_failure(self):
        with patch('runner.time.sleep') as sleep,patch('runner.urlopen',side_effect=HTTPError('secret',503,'secret',{},None)) as request:
            with self.assertRaises(HTTPError):runner.API('secret').request('POST','git/commits',{'message':'secret'})
            self.assertEqual(request.call_count,1);sleep.assert_not_called()

    def test_transient_get_retry_is_bounded(self):
        with patch('runner.time.sleep') as sleep,patch('runner.urlopen',side_effect=HTTPError('secret',503,'secret',{},None)) as request:
            with self.assertRaises(HTTPError):runner.API('secret').request('GET','contents/x')
            self.assertEqual(request.call_count,3)
            self.assertEqual([x.args[0] for x in sleep.call_args_list],[1,2])


class VerifiedCache(unittest.TestCase):
    def test_cache_eliminates_reads_but_keeps_full_validation(self):
        state=fixture();manifest,objects=pack(state)
        with tempfile.TemporaryDirectory() as directory:
            for path,value in objects.items():
                target=Path(directory)/path.removeprefix(PREFIX)
                target.parent.mkdir(parents=True,exist_ok=True)
                target.write_text(canonical(value))
            api=runner.API('secret');api.archive_cache_dir=directory
            with patch.object(api,'read',side_effect=AssertionError('Unexpected REST archive read')):
                self.assertEqual(api.hydrate(manifest,'a'*40),state)
            self.assertEqual(api.archive_cache_hits,len(objects))
            bad=deepcopy(manifest);bad['_storage']['logical_digest']='0'*64
            with self.assertRaises(Rejected):api.hydrate(bad,'a'*40)

    def test_corrupt_cached_object_fetches_exact_pinned_reference(self):
        state=fixture();manifest,objects=pack(state)
        with tempfile.TemporaryDirectory() as directory:
            for path,value in objects.items():
                target=Path(directory)/path.removeprefix(PREFIX)
                target.parent.mkdir(parents=True,exist_ok=True);target.write_text(canonical(value))
            broken=next(iter(objects));(Path(directory)/broken.removeprefix(PREFIX)).write_text('{}')
            api=runner.API('secret');api.archive_cache_dir=directory
            with patch.object(api,'read',side_effect=lambda ref,path:(canonical(objects[path]),'b'*40)) as read:
                self.assertEqual(api.hydrate(manifest,'a'*40),state)
            read.assert_called_once_with('a'*40,broken)

    def test_fencing_cas_rejects_new_artifact_even_when_pool_blob_is_same(self):
        api=FakeGit(fixture());pinned=api.tip;state,sha=api.json(pinned,runner.POOL)
        new=api.new_id();api.commits[new]=deepcopy(api.commits[pinned]);api.tip=new
        api.calls=[]
        with self.assertRaises(HTTPError) as raised:
            api.put(runner.COORD,runner.POOL,state,sha,expected_head=pinned)
        self.assertEqual(raised.exception.code,409)
        self.assertFalse(any(method in {'POST','PATCH','PUT'} for method,_,_ in api.calls))

    def test_fence_cas_retry_repeats_state_and_namespace_observation(self):
        class FenceAPI:
            def __init__(self):self.number=0;self.writes=[]
            def head(self,branch):
                self.number+=1;return ('a' if self.number==1 else 'b')*40
            def json(self,ref,path):
                if path==runner.POOL:return {'_engine':{'receipts':{}},'snapshot':ref},'c'*40
                if path=='lab/factory/CONTROL.json':return {'enabled':True},'d'*40
                return None,None
            def put(self,branch,path,data,sha=None,message='',expected_head=None):
                self.writes.append((path,expected_head))
                if path==runner.POOL and expected_head=='a'*40:
                    raise HTTPError('POOL',409,'snapshot changed',None,None)
                return {'content':{'sha':'e'*40}}
        api=FenceAPI()
        command={'id':'fence','type':'cultivation_fence_empty'}
        def admit(state,command,principal,facts):
            return {**state,'changed':True},{'id':'fence','status':'accepted'}
        with patch('runner.host_facts',return_value=object()) as observe,patch('runner.apply',side_effect=admit):
            receipt=runner.process(api,command,'CURATOR',{'commit':'f'*40,'path':'fence.json'},{'enabled':True})
        self.assertEqual(receipt['status'],'accepted')
        self.assertEqual([c.kwargs['coordination_commit'] for c in observe.call_args_list],['a'*40,'b'*40])
        self.assertEqual([c.args[2]['snapshot'] for c in observe.call_args_list],['a'*40,'b'*40])
        self.assertEqual([head for path,head in api.writes if path==runner.POOL],['a'*40,'b'*40])


class Inbox:
    def __init__(self,commands):
        self.commands=commands;self.data={};self.writes=[]
    def request(self,method,path,body=None):
        if path.startswith('git/ref/'):return {'object':{'sha':'a'*40}}
        if path.startswith('git/trees/'):
            return {'tree':[{'path':'lab/factory/commands/'+cid+'.json','type':'blob','mode':'100644',
                             'sha':runner.API.blob_sha(raw)} for cid,raw in self.commands.items()]}
        raise AssertionError(path)
    def read(self,ref,path):
        raw=self.commands[Path(path).stem];return raw,runner.API.blob_sha(raw)
    def json(self,ref,path):
        if path=='lab/factory/CONTROL.json':return {},'c'*40
        if path==runner.POOL:return deepcopy(self.data.get(path,{'_engine':{'receipts':{}}})),'c'*40
        return deepcopy(self.data.get(path)),'c'*40
    def put(self,branch,path,value,sha=None,message=''):
        self.data[path]=deepcopy(value);self.writes.append(path)
        return {'content':{'sha':'c'*40}}


class InboxIsolation(unittest.TestCase):
    def valid(self,cid):
        return {'schema':'lab-command-v1','id':cid,'type':'inspect','data':{},'expected_revision':1}

    def test_taskless_command_preserves_optional_null_identities(self):
        command={**self.valid('taskless'),'task_id':None,'run_id':None,
                 'attempt_id':None,'lease_token':None,'generation':None}
        runner.validate_command_envelope(command,'taskless')

    def test_new_validation_never_overwrites_old_embedded_acceptance(self):
        # The old gateway bounded character count; the new UTF-8 byte bound
        # cannot retrospectively reject this already accepted exact command.
        command=self.valid('old-accepted');command['data']={'text':'é'*60000}
        api=Inbox({'old-accepted':canonical(command)})
        accepted={'id':'old-accepted','status':'accepted',
                  'fingerprint':digest({'command':command,'principal':['W1','worker']})}
        api.data[runner.POOL]={'_engine':{'receipts':{'old-accepted':accepted}}}
        with tempfile.TemporaryDirectory() as d,patch('visitors.command_lanes',return_value={'research/commands-w1':'W1'}),\
             patch('runner.process',return_value=accepted) as process:
            diag=runner.Diagnostics(Path(d)/'diag.json')
            got=runner.scan_inbox(api,{'enabled':True},diag)
            process.assert_called_once()
            self.assertEqual(got,[{'worker':'W1','id':'old-accepted','status':'accepted'}])
            self.assertEqual(api.data['lab/factory/receipts/INDEX.json']['commands']['W1/old-accepted']['status'],'accepted')
            self.assertNotIn('lab/factory/receipts/W1/old-accepted.json',api.writes)

    def test_bad_envelope_does_not_block_valid_input(self):
        bad=self.valid('a-bad');bad['data']=None
        api=Inbox({'a-bad':canonical(bad),'z-valid':canonical(self.valid('z-valid'))})
        with tempfile.TemporaryDirectory() as d,patch('visitors.command_lanes',return_value={'research/commands-w1':'W1'}),\
             patch('runner.process',return_value={'status':'accepted'}) as process:
            diag=runner.Diagnostics(Path(d)/'diag.json')
            got=runner.scan_inbox(api,{'enabled':True},diag)
            self.assertEqual(got,[{'worker':'W1','id':'z-valid','status':'accepted'}])
            self.assertEqual(process.call_count,1)
            self.assertEqual(api.data['lab/factory/receipts/W1/a-bad.json']['status'],'rejected')
            index=api.data['lab/factory/receipts/INDEX.json']['commands']
            self.assertEqual(index['W1/a-bad']['status'],'quarantined')
            self.assertEqual(index['W1/z-valid']['status'],'accepted')

    def test_invalid_json_is_durably_quarantined_without_leaking_contents(self):
        api=Inbox({'bad':'{SECRET-TOKEN','z-valid':canonical(self.valid('z-valid'))})
        with tempfile.TemporaryDirectory() as d,patch('visitors.command_lanes',return_value={'research/commands-w1':'W1'}),\
             patch('runner.process',return_value={'status':'accepted'}):
            diag=runner.Diagnostics(Path(d)/'diag.json');runner.scan_inbox(api,{'enabled':True},diag)
            self.assertNotIn('SECRET-TOKEN',diag.path.read_text())
            self.assertEqual(api.data['lab/factory/receipts/INDEX.json']['commands']['W1/bad']['status'],'quarantined')

    def test_malformed_completion_cannot_starve_another_lane(self):
        class TwoLaneInbox(Inbox):
            def request(self,method,path,body=None):
                if path.startswith('git/ref/'):
                    return {'object':{'sha':('a' if path.endswith('commands-w1') else 'b')*40}}
                result=super().request(method,path,body)
                wanted='bad' if 'a'*40 in path else 'valid'
                result['tree']=[i for i in result['tree'] if Path(i['path']).stem==wanted]
                return result
        for artifact in (None,{'branch':'research/factory-work','commit':1,'report_path':[],'result_path':'lab/x'}):
            with self.subTest(artifact=artifact):
                bad=self.valid('bad');bad['type']='complete'
                if artifact is not None:bad['data']={'artifact':artifact}
                api=TwoLaneInbox({'bad':canonical(bad),'valid':canonical(self.valid('valid'))})
                with tempfile.TemporaryDirectory() as d,patch('visitors.command_lanes',return_value={
                         'research/commands-w1':'W1','research/commands-w2':'W2'}),\
                     patch('runner.process',return_value={'status':'accepted'}) as process:
                    diag=runner.Diagnostics(Path(d)/'diag.json')
                    got=runner.scan_inbox(api,{'enabled':True},diag)
                    self.assertEqual(got,[{'worker':'W2','id':'valid','status':'accepted'}])
                    self.assertEqual(process.call_count,1)
                    self.assertEqual(api.data['lab/factory/receipts/W1/bad.json']['status'],'rejected')

    def test_api_failure_preserves_pending_input_not_quarantine(self):
        api=Inbox({'pending':canonical(self.valid('pending'))})
        with tempfile.TemporaryDirectory() as d,patch('visitors.command_lanes',return_value={'research/commands-w1':'W1'}),\
             patch.object(api,'read',side_effect=HTTPError('secret',403,'secret',{},None)):
            diag=runner.Diagnostics(Path(d)/'diag.json')
            with self.assertRaises(HTTPError):runner.scan_inbox(api,{'enabled':True},diag)
            self.assertFalse(api.writes)

    def test_modified_consumed_input_does_not_overwrite_prior_or_starve_next(self):
        api=Inbox({'old':canonical(self.valid('old')),'z-valid':canonical(self.valid('z-valid'))})
        prior={'blob_sha':'f'*40,'status':'accepted','source':{}}
        api.data['lab/factory/receipts/INDEX.json']={'schema':'lab-receipt-index-v1','commands':{'W1/old':prior}}
        with tempfile.TemporaryDirectory() as d,patch('visitors.command_lanes',return_value={'research/commands-w1':'W1'}),\
             patch('runner.process',return_value={'status':'accepted'}) as process:
            diag=runner.Diagnostics(Path(d)/'diag.json');runner.scan_inbox(api,{'enabled':True},diag)
            self.assertEqual(process.call_count,1)
            self.assertEqual(api.data['lab/factory/receipts/INDEX.json']['commands']['W1/old'],prior)
            self.assertEqual(len(diag.data['failures']),1)


class DiagnosticSafety(unittest.TestCase):
    def test_failure_summary_excludes_secrets_and_error_message(self):
        error=HTTPError('https://SECRET-TOKEN',403,'SECRET-LEASE',
                        {'Authorization':'SECRET-TOKEN','X-RateLimit-Remaining':'0','X-RateLimit-Reset':'200'},None)
        with tempfile.TemporaryDirectory() as d:
            diag=runner.Diagnostics(Path(d)/'diag.json');diag.stage('durable-inbox');diag.fail(error)
            diag.finish(None,'failed');saved=diag.path.read_text()
            self.assertNotIn('SECRET',saved)
            self.assertEqual(diag.data['failures'][0]['kind'],'rate_limit')
            self.assertEqual(diag.data['failures'][0]['rate_reset_epoch'],200)


if __name__=='__main__':unittest.main()
