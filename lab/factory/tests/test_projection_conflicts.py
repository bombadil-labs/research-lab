"""Display repair must not replay commands or regress to a stale POOL snapshot."""
from copy import deepcopy
from urllib.error import HTTPError
import unittest
from runner import refresh_views,COORD,POOL
from test_adapter import FakeAPI


class ConflictAPI(FakeAPI):
    def __init__(self,failures=1,code=409):
        super().__init__()
        self.failures=failures;self.code=code;self.pool_reads=0;self.pool_writes=0
        self.data[(COORD,POOL)]['updated_at']='2026-11-26T21:00:00Z'
        self.data[(COORD,'lab/factory/STATE.json')]={'schema':'display'}
        self.latest=deepcopy(self.data[(COORD,POOL)])
        self.latest['revision']+=1

    def json(self,ref,path):
        if (ref,path)==(COORD,POOL):self.pool_reads+=1
        return super().json(ref,path)

    def put(self,branch,path,data,sha=None,message=''):
        if (branch,path)==(COORD,POOL):self.pool_writes+=1
        if path=='lab/projects/COORDINATION.json' and self.failures:
            self.failures-=1
            self.data[(COORD,POOL)]=deepcopy(self.latest)
            raise HTTPError('test',self.code,'injected conflict',{},None)
        return super().put(branch,path,data,sha,message)


class ProjectionConflicts(unittest.TestCase):
    def test_conflict_reloads_state_without_replaying_admission(self):
        for code in (409,422):
            api=ConflictAPI(code=code)
            refresh_views(api,deepcopy(api.data[(COORD,POOL)]))
            self.assertEqual(api.pool_reads,1)
            self.assertEqual(api.pool_writes,0)
            self.assertEqual(api.data[(COORD,'lab/factory/STATE.json')]['revision'],api.latest['revision'])

    def test_retry_is_bounded(self):
        api=ConflictAPI(failures=3)
        with self.assertRaises(HTTPError):refresh_views(api,api.data[(COORD,POOL)])
        self.assertEqual(api.pool_reads,2)
        self.assertEqual(api.pool_writes,0)

    def test_permissions_or_unrelated_errors_are_not_conflicts(self):
        api=ConflictAPI(code=403)
        with self.assertRaises(HTTPError):refresh_views(api,api.data[(COORD,POOL)])
        self.assertEqual(api.pool_reads,0)


if __name__=='__main__':unittest.main()
