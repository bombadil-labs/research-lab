import copy
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engine'))
from machine import Rejected,digest
from runner import process,COORD,POOL
from test_engine import state,CONTROL,SEED,cmd

class FakeAPI:
    def __init__(self):
        self.data={(COORD,POOL):state(),('main','lab/factory/CONTROL.json'):CONTROL,
                   ('main','lab/factory/INBOX.json'):{'seeds':[SEED]}}
        self.revisions={k:0 for k in self.data};self.crash_receipt_once=False
    def json(self,ref,path):
        key=(ref,path);return copy.deepcopy(self.data.get(key)),str(self.revisions.get(key,0))
    def put(self,branch,path,data,sha=None,message=''):
        key=(branch,path)
        if 'receipts/' in path and self.crash_receipt_once:
            self.crash_receipt_once=False;raise RuntimeError('Injected crash after atomic state commit')
        if sha is not None and sha!=str(self.revisions.get(key,0)):raise RuntimeError('Unexpected CAS conflict in test')
        self.data[key]=copy.deepcopy(data);self.revisions[key]=self.revisions.get(key,0)+1
        return {'commit':{'sha':'a'*40}}

class AdapterTests(unittest.TestCase):
    def test_receipt_after_committed_transition(self):
        api=FakeAPI();c=cmd(api.data[(COORD,POOL)],'claim');r=process(api,c,'W1',{'commit':'a'*40,'path':'lab/factory/commands/x.json'},{'enabled':True})
        self.assertEqual(r['status'],'accepted');self.assertEqual(api.data[(COORD,POOL)]['tasks'][0]['status'],'running')
    def test_crash_recovers_without_second_claim(self):
        api=FakeAPI();api.crash_receipt_once=True;c=cmd(api.data[(COORD,POOL)],'claim')
        with self.assertRaises(RuntimeError):process(api,c,'W1',{'commit':'a'*40,'path':'x'},{'enabled':True})
        count=api.data[(COORD,POOL)]['tasks'][0]['attempt']
        r=process(api,c,'W1',{'commit':'b'*40,'path':'x'},{'enabled':True})
        self.assertEqual(r['status'],'accepted');self.assertEqual(api.data[(COORD,POOL)]['tasks'][0]['attempt'],count)
    def test_worker_admin_command_rejected(self):
        api=FakeAPI();c=cmd(api.data[(COORD,POOL)],'approve',data={'option_ids':['A']})
        r=process(api,c,'W1',{'commit':'a'*40,'path':'x'},{'enabled':True})
        self.assertEqual(r['status'],'rejected');self.assertEqual(api.data[(COORD,POOL)]['revision'],7)
    def test_mutated_inbox_id_rejected(self):
        api=FakeAPI();c=cmd(api.data[(COORD,POOL)],'claim');source={'commit':'a'*40,'path':'x'}
        process(api,c,'W1',source,{'enabled':True});c['task_id']='b'
        with self.assertRaises(Rejected):process(api,c,'W1',source,{'enabled':True})
    def test_disabled_gateway_does_not_mutate_queue(self):
        api=FakeAPI();s=copy.deepcopy(api.data[(COORD,POOL)])
        r=process(api,cmd(s,'claim'),'W1',{'commit':'a'*40,'path':'x'},{'enabled':False})
        self.assertEqual(r['status'],'rejected');self.assertEqual(api.data[(COORD,POOL)],s)

if __name__=='__main__':unittest.main(verbosity=2)
