"""Rename controls: runtime identity, historical evidence, and exact review scope."""
from copy import deepcopy
import io
import json
import unittest
from unittest.mock import patch

from test_methods import FakeAPI, M, MREF, SEEDREF, VOCAB, ARTIFACT, NEW, bundle, use, task
from machine import Rejected, digest
from repository_identity import (CANONICAL_REPOSITORY, LEGACY_REPOSITORY,
                                 REPOSITORY_ID, runtime_repository, same_ref)
from runner import API
import knowledge
import methods
import method_host


class RepositoryIdentityTests(unittest.TestCase):
    def test_actions_accepts_only_same_repository_id_before_and_after_rename(self):
        for name in (LEGACY_REPOSITORY, CANONICAL_REPOSITORY):
            self.assertEqual(runtime_repository({'GITHUB_REPOSITORY':name,
                             'GITHUB_REPOSITORY_ID':REPOSITORY_ID}), name)
        for name, repo_id in [(LEGACY_REPOSITORY,'999'),(CANONICAL_REPOSITORY,None),
                             ('someone/research-lab',REPOSITORY_ID)]:
            with self.assertRaises(Rejected):
                runtime_repository({'GITHUB_REPOSITORY':name,'GITHUB_REPOSITORY_ID':repo_id})

    def test_api_requests_use_selected_name_without_redirects(self):
        for name in (LEGACY_REPOSITORY, CANONICAL_REPOSITORY):
            with patch('runner.urlopen', return_value=io.StringIO('{}')) as request:
                API('test-token',repository=name).request('GET','git/ref/heads/main')
                self.assertEqual(request.call_args.args[0].full_url,
                                 'https://api.github.com/repos/'+name+'/git/ref/heads/main')
        with self.assertRaises(Rejected):API('test-token',repository='someone/research-lab')

    def test_both_names_validate_without_rewriting_original_provenance(self):
        for name in (LEGACY_REPOSITORY,CANONICAL_REPOSITORY):
            ref={**SEEDREF,'repository':name};before=deepcopy(ref)
            self.assertEqual(knowledge.validate_ref(ref),before)
            self.assertEqual(methods.validate_ref(ref),before)
            self.assertEqual(ref,before)
        for name in ('bombadil-labs/unrelated','someone/research-lab',None,[]):
            for validate in (knowledge.validate_ref,methods.validate_ref):
                with self.assertRaises(Rejected):validate({**SEEDREF,'repository':name})

    def test_aliases_keep_old_method_identity_and_do_not_merge_different_versions(self):
        renamed={**MREF,'repository':CANONICAL_REPOSITORY}
        self.assertEqual(methods.method_key(MREF),'method:'+digest(MREF))
        self.assertEqual(methods.method_key(renamed),methods.method_key(MREF))
        self.assertTrue(same_ref(renamed,MREF))
        self.assertFalse(same_ref({**renamed,'commit':'f'*40},MREF))
        self.assertFalse(same_ref({**renamed,'method_sha256':'0'*64},MREF))
        self.assertEqual(renamed['repository'],CANONICAL_REPOSITORY)

    def test_new_name_resolves_registered_historical_method_with_original_authors(self):
        ref={**MREF,'repository':CANONICAL_REPOSITORY}
        definition, authors=method_host.source_method(FakeAPI(),ref,None)
        self.assertEqual(definition,M);self.assertEqual(authors,['W2'])
        b=bundle();b['uses']=[use()];b['uses'][0]['method_ref']=ref
        b['uses'][0]['use_mode']='adopted'
        self.assertEqual(method_host.verify(FakeAPI(b),ARTIFACT,task(),{'attempt_id':'A'})['method_contributors'],['W2'])

    def test_new_name_use_and_assessment_resolve_in_existing_catalog(self):
        base={'artifact':SEEDREF,'task_id':'historical','contributors':['W2'],
              'attribution':'extraction','bundle':{'schema':methods.BUNDLE_SCHEMA,
              'task_id':'historical','question_id':'Q','methods':[M]}}
        u=use();u['method_ref']['repository']=CANONICAL_REPOSITORY
        a={'method_ref':deepcopy(u['method_ref']),'verdict':'supported-within-scope',
           'scope':M['scope'],'rationale':'Exact independent scope check.','evidence':[SEEDREF]}
        review={'artifact':{'repository':CANONICAL_REPOSITORY,'commit':NEW,'path':ARTIFACT['methods_path']},
                'task_id':'review','contributors':['W3'],'attribution':'fixture','assessments_verified':True,
                'bundle':{'schema':methods.BUNDLE_SCHEMA,'task_id':'review','question_id':'Q',
                          'uses':[u],'assessments':[a]}}
        catalog=methods.project([base,review],VOCAB)
        self.assertEqual(catalog['unresolved_references'],[])
        self.assertEqual(catalog['methods'][0]['review_state'],'supported-within-scope')
        self.assertEqual(catalog['methods'][0]['definition_ref'],MREF)

    def test_renamed_reference_does_not_evade_independent_review(self):
        b=bundle();b['assessments']=[{'method_ref':{**MREF,'repository':CANONICAL_REPOSITORY},
            'verdict':'supported-within-scope','scope':M['scope'],'rationale':'Exact scope checked.',
            'evidence':[SEEDREF]}]
        target={'id':'ORIGINAL','status':'completed','authored_by':['W1'],
                'result':{'commit':'e'*40,'methods_path':'lab/factory/work/ORIGINAL/run/METHODS.json'}}
        t=task();t.update(kind='review',target_task='ORIGINAL',target_commit='e'*40,owner={'worker_id':'W3'})
        t['attempts_v4'][0]['worker_id']='W3'
        api=FakeAPI(b);tb=bundle();tb['uses']=[use()]
        api.documents[('e'*40,target['result']['methods_path'])]=tb
        self.assertTrue(method_host.verify(api,ARTIFACT,t,{'attempt_id':'A'},{'tasks':[target]})['method_assessments_verified'])
        t['attempts_v4'][0]['worker_id']='W2'
        with self.assertRaisesRegex(Rejected,'self review'):
            method_host.verify(api,ARTIFACT,t,{'attempt_id':'A'},{'tasks':[target]})


if __name__=='__main__':unittest.main()
