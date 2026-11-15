import unittest
from copy import deepcopy
from datetime import datetime, timedelta, timezone
from pool_rules import Rejected, claim, heartbeat, finish

NOW = datetime(2026, 11, 15, 2, 40, tzinfo=timezone.utc)

def board():
    def task(i, kind='research', resources=None):
        return dict(id=i, kind=kind, question_id='q', status='ready',
                    depends_on=[], resource_keys=resources or [], attempt=0,
                    generation=0, owner=None, authored_by=[])
    return {'revision': 1, 'workers': {w:{'current_task':None} for w in ['W1','W2','W3']},
            'tasks': [task('a'),task('b'),task('c'),task('s','synthesis',['publication']),
                      task('p','publish',['publication'])]}

class PoolRules(unittest.TestCase):
    def c(self,b,t='a',w='W1',token='t1',revision=None):
        return claim(b, b['revision'] if revision is None else revision,t,w,'run-'+w,token,NOW)
    def test_claim_is_immediate_and_not_in_place(self):
        b=board(); c=self.c(b)
        self.assertEqual(b['tasks'][0]['status'],'ready')
        self.assertEqual(c['tasks'][0]['status'],'running')
        self.assertEqual(c['revision'],2)
        self.assertEqual(c['workers']['W1']['current_task'],'a')
    def test_stale_competing_claim_rejected(self):
        c=self.c(board())
        with self.assertRaises(Rejected): self.c(c,w='W2',revision=1)
        with self.assertRaises(Rejected): self.c(c,w='W2')
    def test_same_worker_cannot_overlap(self):
        c=self.c(board())
        with self.assertRaises(Rejected): self.c(c,t='b')
    def test_distinct_workers_can_research_two_tasks(self):
        c=self.c(self.c(board()),t='b',w='W2')
        self.assertEqual(sum(t['status']=='running' for t in c['tasks']),2)
        with self.assertRaises(Rejected): self.c(c,t='c',w='W3')
        c=self.c(c,t='s',w='W3')
        self.assertEqual(sum(t['status']=='running' for t in c['tasks']),3)
    def test_shared_publisher_is_exclusive(self):
        c=self.c(board(),t='s')
        with self.assertRaises(Rejected): self.c(c,t='p',w='W2')
    def test_dependencies_must_be_complete(self):
        b=board();b['tasks'][1]['depends_on']=['a']
        with self.assertRaises(Rejected): self.c(b,t='b')
    def test_completion_is_unreviewed_with_bound_review_task(self):
        c=self.c(board())
        c=finish(c,2,'a','W1','t1',1,NOW+timedelta(minutes=20),
                 {'commit':'a'*40,'report_path':'lab/report.md'})
        self.assertEqual(c['tasks'][0]['result']['review_status'],'pending')
        r=c['tasks'][-1]
        self.assertEqual(r['target_commit'],'a'*40)
        with self.assertRaises(Rejected): self.c(c,t=r['id'],w='W1')
        self.assertEqual(self.c(c,t=r['id'],w='W2')['tasks'][-1]['status'],'running')
    def test_lost_fence_cannot_complete(self):
        c=self.c(board())
        for token,generation in [('wrong',1),('t1',2)]:
            with self.assertRaises(Rejected):
                finish(c,2,'a','W1',token,generation,NOW,
                       {'commit':'a'*40,'report_path':'lab/report.md'})
    def test_expiry_does_not_allow_claim_or_publish(self):
        c=self.c(board()); later=NOW+timedelta(minutes=91)
        with self.assertRaises(Rejected): claim(c,2,'a','W2','r2','t2',later)
        with self.assertRaises(Rejected):
            finish(c,2,'a','W1','t1',1,later,{'commit':'a'*40,'report_path':'lab/report.md'})
    def test_heartbeat_renews_owned_live_claim(self):
        c=self.c(board()); t=NOW+timedelta(minutes=30)
        c=heartbeat(c,2,'a','W1','t1',1,t)
        self.assertEqual(c['tasks'][0]['owner']['lease_expires_at'], '2026-11-15T04:40:00Z')
    def test_stale_review_target_rejected(self):
        c=self.c(board());c=finish(c,2,'a','W1','t1',1,NOW,
            {'commit':'a'*40,'report_path':'lab/report.md'})
        c['tasks'][0]['result']['commit']='b'*40
        with self.assertRaises(Rejected): self.c(c,t=c['tasks'][-1]['id'],w='W2')
    def test_duplicate_completion_not_accepted(self):
        c=self.c(board());a={'commit':'a'*40,'report_path':'lab/report.md'}
        c=finish(c,2,'a','W1','t1',1,NOW,a)
        with self.assertRaises(Rejected): finish(c,3,'a','W1','t1',1,NOW,a)

if __name__=='__main__': unittest.main(verbosity=2)
