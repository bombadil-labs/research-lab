import unittest,tempfile,json,random
from pathlib import Path
from copy import deepcopy
from helpers import bundle,reference,NOW
from lab_runtime.common import Rejected
from lab_runtime.knowledge import KnowledgeGraph,validate_bundle

class GraphTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.g=KnowledgeGraph(Path(self.tmp.name)/'g.db',{'W1','W2','front-desk-extractor'})
    def tearDown(self):self.tmp.cleanup()
    def test_idempotent_ingestion(self):
        b=bundle();self.assertEqual(self.g.ingest(b,'W1')['status'],'imported');self.assertEqual(self.g.ingest(b,'W1')['status'],'duplicate')
        self.assertEqual(len(self.g.records()),1)
    def test_conflicting_record_id_rolls_back_bundle(self):
        self.g.ingest(bundle(),'W1');b=bundle(bid='another');b['records'][0]['statement']='changed'
        with self.assertRaises(Rejected):self.g.ingest(b,'W1')
        self.assertEqual(len(self.g.export()['bundles']),1)
    def test_bundle_id_conflict(self):
        b=bundle();self.g.ingest(b,'W1');b['records'][0]['id']='another'
        with self.assertRaises(Rejected):self.g.ingest(b,'W1')
    def test_unknown_or_impersonated_producer(self):
        with self.assertRaises(Rejected):self.g.ingest(bundle(),'W3')
        with self.assertRaises(Rejected):self.g.ingest(bundle(),'W2')
    def test_missing_scope_rejected(self):
        b=bundle();b['records'][0]['scope']={}
        with self.assertRaises(Rejected):self.g.ingest(b,'W1')
    def test_no_operational_authority(self):
        b=bundle();b['records'][0]['operational_authority']='approve'
        with self.assertRaises(Rejected):self.g.ingest(b,'W1')
    def test_review_exact_target_and_no_promotion(self):
        b=bundle();self.g.ingest(b,'W1');review=bundle('W2',bid='r')
        row=deepcopy(review['records'][0]);row.update(id='review:r',kind='Review',target_artifact=reference(1),target_claim_ids=['claim:test'],reviewer_identity='W2',scientific_verdict='narrow',narrative_verdict='faithful',novelty='uncertain')
        review['records']=[row];self.g.ingest(review,'W2')
        e=self.g.explain('claim:test');self.assertEqual(len(e['applicable_reviews']),1);self.assertEqual(e['operational_authority'],'none');self.assertNotIn('proven',e)
    def test_wrong_version_review_retained_but_inapplicable(self):
        b=bundle();self.g.ingest(b,'W1');r=bundle('W2',bid='r');r['records'][0].update(id='review:r',kind='Review',target_artifact=reference(2),target_claim_ids=['claim:test'],reviewer_identity='W2',scientific_verdict='correct-with-scope',narrative_verdict='faithful',novelty='unknown')
        self.g.ingest(r,'W2');e=self.g.explain('claim:test');self.assertEqual(e['applicable_reviews'],[]);self.assertEqual(len(e['wrong_version_reviews']),1)
    def test_disagreement_not_latest_writer_wins(self):
        self.g.ingest(bundle(),'W1')
        for n,v in enumerate(['correct-with-scope','fail']):
            r=bundle('W2',bid='r'+str(n));r['records'][0].update(id='review:'+str(n),kind='Review',target_artifact=reference(1),target_claim_ids=['claim:test'],reviewer_identity='W2',scientific_verdict=v,narrative_verdict='unclear',novelty='unknown')
            self.g.ingest(r,'W2')
        self.assertEqual({r['scientific_verdict'] for r in self.g.explain('claim:test')['applicable_reviews']},{'correct-with-scope','fail'})
    def test_unauthorized_withdrawal_cannot_hide(self):
        self.g.ingest(bundle(),'W1');w=bundle('W2',bid='withdraw');w['records'][0].update(id='withdraw:x',kind='Withdrawal',targets=['claim:test'],reason='disagree')
        self.g.ingest(w,'W2');self.assertFalse(self.g.explain('claim:test')['withdrawn'])
    def test_own_withdrawal_retains_history(self):
        self.g.ingest(bundle(),'W1');w=bundle('W1',bid='withdraw');w['records'][0].update(id='withdraw:x',kind='Withdrawal',targets=['claim:test'],reason='correction')
        self.g.ingest(w,'W1');self.assertTrue(self.g.explain('claim:test')['withdrawn']);self.assertIn('claim:test',self.g.records())
    def test_source_fixture_lossless_rebuild(self):
        b=json.loads((Path(__file__).parent.parent/'fixtures/f001.findings.json').read_text());self.g.ingest(b,'front-desk-extractor')
        exported=self.g.export();other=KnowledgeGraph(Path(self.tmp.name)/'other.db',{'front-desk-extractor'})
        for x in reversed(exported['bundles']):other.ingest(x,x['producer'])
        self.assertEqual(other.export(),exported);self.assertEqual(self.g.unresolved(),[])
        e=self.g.explain('claim:F001-U1:finite-witness:v1');self.assertEqual(e['applicable_reviews'][0]['scientific_verdict'],'narrow')
    def test_out_of_order_edges_and_dependency_cycle(self):
        base=bundle();rel=bundle(bid='relationships');row=deepcopy(rel['records'][0]);row.update(id='rel:a',kind='Relation',predicate='depends_on',roles={'dependent':['claim:test'],'premise':['missing']})
        back=deepcopy(row);back.update(id='rel:b',roles={'dependent':['missing'],'premise':['claim:test']});rel['records']=[row,back]
        self.g.ingest(rel,'W1');self.assertIn('claim:test',self.g.unresolved());self.g.ingest(base,'W1')
        a=self.g.affected_by('missing');self.assertEqual(a['reassessment_candidates'],['claim:test']);self.assertFalse(a['automatic_invalidation'])
    def test_analogy_does_not_become_dependency(self):
        rel=bundle();rel['records'][0].update(id='analogy',kind='Relation',predicate='analogous_to',roles={'a':['a'],'b':['b']});self.g.ingest(rel,'W1')
        self.assertEqual(self.g.affected_by('a')['reassessment_candidates'],[])

if __name__=='__main__':unittest.main()
