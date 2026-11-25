"""Deployment regressions for existing-file Contents failures and ref races."""
import base64
import json
import unittest
from urllib.error import HTTPError
from test_segmented_storage import FakeGit,fixture
from runner import COORD,POOL

CATALOG='lab/factory/knowledge/METHODS.json'
INDEX='lab/factory/receipts/INDEX.json'


class PublicationGit(FakeGit):
    def __init__(self,path=CATALOG):
        super().__init__(fixture())
        self.target=path;self.lost_response=False;self.before_publish_failure=False
        self.target_readback_failure=False
        self.trees[self.commits[self.tip]['tree']['sha']][path]='{"old": true}\n'

    def read(self,ref,path):
        if self.target_readback_failure and ref==self.tip and path==self.target:
            raise RuntimeError('simulated file readback outage')
        return super().read(ref,path)

    def request(self,method,path,body=None):
        if method=='PUT' and path.startswith('contents/'):
            # Reproduce the deployment issue for existing-file updates.
            if body.get('sha'):
                raise HTTPError(path,500,'Contents update failed',None,None)
            self.calls.append((method,path,body))
            return {'commit':{'sha':'e'*40}}
        if method=='PATCH' and self.before_publish_failure:
            raise HTTPError(path,500,'Ref unavailable',None,None)
        result=super().request(method,path,body)
        if method=='PATCH':
            if self.fail_readback:self.target_readback_failure=True
            if self.lost_response:
                raise HTTPError(path,500,'Response lost after publication',None,None)
        return result


class FilePublicationTests(unittest.TestCase):
    def test_catalog_and_index_update_while_contents_updates_fail(self):
        for path in (CATALOG,INDEX):
            with self.subTest(path=path):
                api=PublicationGit(path);head=api.tip
                pool=api.read(head,POOL);old,sha=api.read(head,path)
                expected={'new':'contents','unicode':'\u03bb'}
                receipt=api.put(COORD,path,expected,sha,'publish verified projection')
                self.assertEqual(api.json(receipt['commit']['sha'],path)[0],expected)
                self.assertEqual(api.read(api.tip,POOL),pool)
                self.assertEqual(api.read(api.tip,'lab/other.txt')[0],'preserve me')
                self.assertEqual(api.read(head,path)[0],old)
                self.assertFalse(any(m=='PUT' for m,_,_ in api.calls))
                self.assertEqual(sum(m=='PATCH' for m,_,_ in api.calls),1)

    def test_stale_blob_does_not_publish(self):
        api=PublicationGit();head=api.tip
        with self.assertRaises(HTTPError) as err:
            api.put(COORD,CATALOG,{'new':True},'f'*40)
        self.assertEqual(err.exception.code,409)
        self.assertEqual(api.tip,head)
        self.assertFalse(any(m in {'POST','PATCH'} for m,_,_ in api.calls))

    def test_concurrent_artifact_is_preserved_and_ref_move_fails(self):
        api=PublicationGit();old,sha=api.read(api.tip,CATALOG);api.race=True
        with self.assertRaises(HTTPError) as err:
            api.put(COORD,CATALOG,{'new':True},sha)
        self.assertEqual(err.exception.code,422)
        self.assertEqual(api.read(api.tip,CATALOG)[0],old)
        self.assertEqual(api.read(api.tip,'lab/concurrent.txt')[0],'concurrent')

    def test_lost_ref_response_is_confirmed_without_second_write(self):
        api=PublicationGit();_,sha=api.read(api.tip,CATALOG);api.lost_response=True
        result=api.put(COORD,CATALOG,{'new':True},sha)
        self.assertEqual(result['commit']['sha'],api.tip)
        self.assertEqual(api.json(api.tip,CATALOG)[0],{'new':True})
        self.assertEqual(sum(m=='PATCH' for m,_,_ in api.calls),1)

    def test_failed_ref_without_publication_is_not_claimed_successful(self):
        api=PublicationGit();head=api.tip;_,sha=api.read(head,CATALOG)
        api.before_publish_failure=True
        with self.assertRaisesRegex(RuntimeError,'publication uncertain'):
            api.put(COORD,CATALOG,{'new':True},sha)
        self.assertEqual(api.tip,head)
        self.assertEqual(api.json(api.tip,CATALOG)[0],{'old':True})

    def test_published_file_with_unavailable_readback_is_operational_failure(self):
        api=PublicationGit();_,sha=api.read(api.tip,CATALOG);api.fail_readback=True
        with self.assertRaisesRegex(RuntimeError,'readback uncertain'):
            api.put(COORD,CATALOG,{'new':True},sha)
        api.target_readback_failure=False
        self.assertEqual(api.json(api.tip,CATALOG)[0],{'new':True})

    def test_identical_current_blob_needs_no_new_commit(self):
        api=PublicationGit();_,sha=api.read(api.tip,CATALOG)
        first=api.put(COORD,CATALOG,{'new':True},sha)
        second=api.put(COORD,CATALOG,{'new':True},first['content']['sha'])
        self.assertEqual(first,second)
        self.assertEqual(sum(m=='PATCH' for m,_,_ in api.calls),1)

    def test_new_receipt_creation_remains_create_only(self):
        api=PublicationGit();receipt={'status':'accepted'}
        api.put(COORD,'lab/factory/receipts/W2/new.json',receipt)
        body=api.calls[-1][2]
        self.assertNotIn('sha',body)
        self.assertEqual(json.loads(base64.b64decode(body['content'])),receipt)


if __name__=='__main__':unittest.main()
