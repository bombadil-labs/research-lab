"""Gateway projector receipt verification: immutable tree index, exact fallback."""
import hashlib
import json
import sys
from copy import deepcopy
from pathlib import Path
from unittest import TestCase

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engine'))
from machine import digest, Rejected
from projector_receipts import publish,receipts,INDEX,SCHEMA,POLICY,PREFIX

COORD='research/project-coordination'
HEAD='a'*40
CID='gateway-reconcile-outbox-r29-test'


def blob_sha(value):
    raw=(json.dumps(value,indent=2)+'\n').encode()
    return hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()


def state():
    cmd={'schema':'lab-command-v1','id':CID,'type':'reconcile_outbox',
         'expected_revision':29,'data':{'updates':[]}}
    event={'id':CID,'role':'projector','type':'reconcile_outbox',
           'command':cmd,'command_ref':{'kind':'trusted-projector-readback'}}
    receipt={'schema':'lab-command-receipt-v1','id':CID,'fingerprint':'f'*64,
             'status':'accepted','type':'reconcile_outbox','worker_id':'GATEWAY',
             'revision':30,'recorded_at':'2026-11-20T00:00:00Z','response':{}}
    return {'_engine':{'journal':[event],'receipts':{CID:receipt}}}


class API:
    def __init__(self):
        self.data={}
        self.index=None
        self.reads=[]
        self.writes=[]
        self.malformed_tree=False
        self.duplicate=False
        self.fail_index=False
    def head(self,branch):
        assert branch==COORD
        return HEAD
    def request(self,verb,path):
        assert verb=='GET' and path=='git/trees/'+HEAD+'?recursive=1'
        items=[{'path':p,'sha':blob_sha(v),'type':'blob','mode':'100644'}
               for p,v in self.data.items()]
        if self.duplicate and items:items.append(deepcopy(items[0]))
        return {'truncated':self.malformed_tree,'tree':items}
    def json(self,branch,path):
        assert branch in {HEAD,COORD}
        self.reads.append(path)
        if path==INDEX:
            return deepcopy(self.index),(blob_sha(self.index) if self.index else None)
        result=self.data.get(path)
        return deepcopy(result),(blob_sha(result) if result else None)
    def put(self,branch,path,body,sha=None,message=None):
        assert branch==COORD
        self.writes.append(path)
        if path==INDEX:
            if self.fail_index:raise RuntimeError('crash after all receipt files')
            assert sha==(blob_sha(self.index) if self.index else None)
            self.index=deepcopy(body)
        else:
            assert self.data.get(path) is None
            self.data[path]=deepcopy(body)
        return {'content':{'sha':blob_sha(body)}}


class ProjectorReceiptIndex(TestCase):
    def test_cold_verify_then_hit_without_historical_reads(self):
        s=state(); api=API()
        cid,path,expected=next(receipts(s))
        api.data[path]=deepcopy(expected)
        first=publish(api,s,{'projector_receipt_policy':POLICY})
        self.assertEqual(first,{'checked':1,'fast':0,'read':1,'created':0})
        self.assertEqual(api.index['schema'],SCHEMA)
        api.reads.clear();api.writes.clear()
        second=publish(api,s,{'projector_receipt_policy':POLICY})
        self.assertEqual(second,{'checked':1,'fast':1,'read':0,'created':0})
        self.assertEqual(api.reads,[INDEX])
        self.assertEqual(api.writes,[])

    def test_missing_receipt_repaired_once(self):
        s=state();api=API()
        first=publish(api,s,{'projector_receipt_policy':POLICY})
        self.assertEqual(first['created'],1)
        path=next(receipts(s))[1]
        self.assertIn(path,api.data)
        self.assertEqual(publish(api,s,{'projector_receipt_policy':POLICY})['fast'],1)

    def test_changed_receipt_fails_closed(self):
        s=state();api=API()
        publish(api,s,{'projector_receipt_policy':POLICY})
        path=next(receipts(s))[1]
        api.data[path]['status']='rejected'
        with self.assertRaisesRegex(Rejected,'Conflicting projector receipt'):
            publish(api,s,{'projector_receipt_policy':POLICY})
        self.assertEqual(api.data[path]['status'],'rejected')

    def test_unchanged_content_with_unexpected_tree_sha_fails_closed(self):
        s=state();api=API()
        publish(api,s,{'projector_receipt_policy':POLICY})
        # A different index source identity must not be trusted.
        api.index['entries'][CID]['expected_digest']='wrong'
        result=publish(api,s,{'projector_receipt_policy':POLICY})
        self.assertEqual(result['read'],1)
        self.assertEqual(result['fast'],0)
        self.assertEqual(publish(api,s,{'projector_receipt_policy':POLICY})['fast'],1)

    def test_index_publication_crash_recovers(self):
        s=state();api=API();api.fail_index=True
        with self.assertRaises(RuntimeError):publish(api,s,{'projector_receipt_policy':POLICY})
        self.assertEqual(len(api.data),1)
        api.fail_index=False
        again=publish(api,s,{'projector_receipt_policy':POLICY})
        self.assertEqual(again['created'],0)
        self.assertEqual(again['read'],1)
        self.assertEqual(publish(api,s,{'projector_receipt_policy':POLICY})['fast'],1)

    def test_truncated_or_duplicate_tree_is_an_error(self):
        s=state();api=API()
        publish(api,s,{'projector_receipt_policy':POLICY})
        api.malformed_tree=True
        with self.assertRaises(Rejected):publish(api,s,{'projector_receipt_policy':POLICY})
        api.malformed_tree=False
        api.duplicate=True
        with self.assertRaises(Rejected):publish(api,s,{'projector_receipt_policy':POLICY})

    def test_legacy_fallback_preserves_exact_comparison(self):
        s=state();api=API();cid,path,expected=next(receipts(s))
        api.data[path]=deepcopy(expected)
        first=publish(api,s,{})
        self.assertEqual(first['read'],1)
        self.assertIsNone(api.index)
        api.data[path]['status']='bad'
        with self.assertRaises(Rejected):publish(api,s,{})
