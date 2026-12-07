"""Immutable-input projection cache: unchanged work is cheap, changed work is rebuilt."""
from copy import deepcopy
from pathlib import Path
import json
import sys
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engine'))
from machine import digest, Rejected
from projection_cache import (POLICY, SCHEMA, CURSOR_PATH, GRAPH_PATH, CATALOG_PATH,
                              SOURCE_PATHS, project_verified, inputs)

HEAD='a'*40
PINS=['b'*40,'c'*40,'d'*40]
GRAPH={'schema':'research-knowledge-graph-v1','nodes':[{'id':'n'}],
       'assertions':[{'id':'a'}]}
GRAPH['content_sha256']=digest(GRAPH)
CAT={'schema':'research-method-catalog-v1','methods':[]}
CAT['content_sha256']=digest(CAT)


class FakeAPI:
    def __init__(self):
        self.files={GRAPH_PATH:(deepcopy(GRAPH),'1'*40),
                    CATALOG_PATH:(deepcopy(CAT),'2'*40)}
        self.cursor=None
        self.calls=[]
        self.builds=0
        self.pins=dict(zip(SOURCE_PATHS,PINS))
        self.main_changes=False
        self.change_after=1
        self.changed_pins={}
        self.main_checks=0
    def read(self,ref,path):
        self.calls.append(('read',ref,path))
        assert path in self.pins
        return '{}',(self.changed_pins.get(path,self.pins[path])
                     if ref=='9'*40 else self.pins[path])
    def head(self,branch):
        self.calls.append(('head',branch))
        if branch=='main':
            self.main_checks+=1
            return ('9'*40 if self.main_changes and self.main_checks>self.change_after else HEAD)
        return HEAD
    def json(self,ref,path):
        self.calls.append(('json',ref,path))
        if path in SOURCE_PATHS:
            text,sha=self.read(ref,path)
            return json.loads(text),sha
        if path==CURSOR_PATH:
            return deepcopy(self.cursor),('3'*40 if self.cursor else None)
        return deepcopy(self.files[path][0]),self.files[path][1]
    def put(self,branch,path,body,sha,message):
        self.calls.append(('put',path))
        assert path==CURSOR_PATH
        self.cursor=deepcopy(body)
    def rebuild(self,api,state):
        self.calls.append(('rebuild',))
        self.builds+=1
        return {'nodes':1,'assertions':1,'digest':GRAPH['content_sha256']}


def state():
    return {'_engine':{'outbox':[{'id':'report:0','kind':'ProjectFindingBundle',
                                 'payload':{'artifact':{'commit':'f'*40}}}],
                       'journal':[{'id':'report','recorded_at':'2026-11-25T00:00:00Z'}]},
            'tasks':[{'id':'task','status':'completed','authored_by':['W1'],
                      'result':{'commit':'f'*40,'methods_path':'METHODS.json',
                                'methods_validated':True}}]}


class ProjectionCacheTests(TestCase):
    def code(self):
        return patch('projection_cache.trusted_code_hash',return_value='e'*64)

    def test_first_full_then_verified_cursor_hit(self):
        api=FakeAPI();s=state()
        with self.code():
            x=project_verified(api,s,{'graph_projection_policy':POLICY},api.rebuild)
            self.assertEqual(api.builds,1)
            self.assertEqual(api.cursor['schema'],SCHEMA)
            api.calls.clear()
            y=project_verified(api,s,{'graph_projection_policy':POLICY},api.rebuild)
        self.assertEqual(x,y)
        self.assertEqual(api.builds,1)
        self.assertFalse(any(c[0] in {'rebuild','put'} for c in api.calls))
        self.assertTrue(any(c[0]=='json' and c[-1]==GRAPH_PATH for c in api.calls))

    def test_new_method_source_forces_rebuild(self):
        api=FakeAPI();s=state()
        with self.code():
            project_verified(api,s,{'graph_projection_policy':POLICY},api.rebuild)
            s['tasks'].append({'id':'new','status':'completed','authored_by':['W2'],
                               'result':{'commit':'c'*40,'methods_path':'new.json'}})
            project_verified(api,s,{'graph_projection_policy':POLICY},api.rebuild)
        self.assertEqual(api.builds,2)

    def test_new_graph_effect_forces_rebuild(self):
        api=FakeAPI();s=state()
        with self.code():
            project_verified(api,s,{'graph_projection_policy':POLICY},api.rebuild)
            s['_engine']['journal'].append({'id':'another','recorded_at':'2026-11-25T00:01:00Z'})
            s['_engine']['outbox'].append({'id':'another:0','kind':'ProjectReview',
                                          'payload':{'artifact':{'commit':'a'*40}}})
            project_verified(api,s,{'graph_projection_policy':POLICY},api.rebuild)
        self.assertEqual(api.builds,2)

    def test_nonprojector_activity_does_not_invalidate(self):
        api=FakeAPI();s=state()
        with self.code():
            project_verified(api,s,{'graph_projection_policy':POLICY},api.rebuild)
            s['revision']=99
            s['workers']={'W2':{'current_task':'another'}}
            s['_engine']['receipts']={'one':{'status':'accepted'}}
            s['_engine']['outbox'][0]['status']='resolved'
            project_verified(api,s,{'graph_projection_policy':POLICY},api.rebuild)
        self.assertEqual(api.builds,1)

    def test_changed_seed_pin_forces_rebuild(self):
        api=FakeAPI();s=state()
        with self.code():
            project_verified(api,s,{'graph_projection_policy':POLICY},api.rebuild)
            api.pins[SOURCE_PATHS[0]]='9'*40
            project_verified(api,s,{'graph_projection_policy':POLICY},api.rebuild)
        self.assertEqual(api.builds,2)

    def test_mutated_cursor_blob_causes_full_rebuild(self):
        api=FakeAPI();s=state()
        with self.code():
            project_verified(api,s,{'graph_projection_policy':POLICY},api.rebuild)
            api.cursor['graph_blob_sha']='0'*40
            project_verified(api,s,{'graph_projection_policy':POLICY},api.rebuild)
        self.assertEqual(api.builds,2)

    def test_corrupt_output_fails_closed_even_if_cursor_exists(self):
        api=FakeAPI();s=state()
        with self.code():
            project_verified(api,s,{'graph_projection_policy':POLICY},api.rebuild)
            api.files[GRAPH_PATH][0]['nodes'][0]['id']='corrupt'
            with self.assertRaises(Rejected):
                project_verified(api,s,{'graph_projection_policy':POLICY},api.rebuild)

    def test_old_or_missing_cursor_requires_full_rebuild(self):
        api=FakeAPI();s=state()
        with self.code():
            project_verified(api,s,{'graph_projection_policy':POLICY},api.rebuild)
            api.cursor['verified_at']='2020-01-01T00:00:00Z'
            project_verified(api,s,{'graph_projection_policy':POLICY},api.rebuild)
            self.assertEqual(api.builds,2)
            api.cursor=None
            project_verified(api,s,{'graph_projection_policy':POLICY},api.rebuild)
            self.assertEqual(api.builds,3)

    def test_legacy_projector_fully_unchanged(self):
        api=FakeAPI();s=state()
        result=project_verified(api,s,{},api.rebuild)
        self.assertEqual(result['nodes'],1)
        self.assertEqual(api.builds,1)
        self.assertIsNone(api.cursor)

    def test_missing_source_or_journal_fails_closed(self):
        api=FakeAPI();s=state();s['_engine']['journal']=[]
        with self.code(),self.assertRaises(Rejected):
            inputs(api,s)
        s=state();api.pins[SOURCE_PATHS[0]]='invalid'
        with self.code(),self.assertRaises(Rejected):
            inputs(api,s)

    def test_main_head_race_blocks_cursor_publication(self):
        api=FakeAPI();api.main_changes=True
        api.changed_pins[SOURCE_PATHS[0]]='8'*40
        with self.code(),self.assertRaises(Rejected):
            project_verified(api,state(),{'graph_projection_policy':POLICY},api.rebuild)
        self.assertIsNone(api.cursor)
        self.assertEqual(api.builds,0)

    def test_unrelated_main_commit_during_inventory_does_not_block(self):
        api=FakeAPI();api.main_changes=True
        with self.code():
            project_verified(api,state(),{'graph_projection_policy':POLICY},api.rebuild)
        self.assertEqual(api.builds,1)
        self.assertEqual(api.cursor['source_commit'],HEAD)
        self.assertEqual(api.cursor['verified_main_commit'],'9'*40)
        self.assertEqual(api.cursor['source_blobs'],api.pins)

    def test_dec6_dashboard_main_move_preserves_valid_rebuild(self):
        # The full offline replay uses these exact historical commits and
        # reproduces the saved GRAPH digest; this bounded race runs in CI.
        fixture=json.loads((Path(__file__).parent/'fixtures'/
                            'projection-main-move-20261206.json').read_text())
        api=FakeAPI()
        api.pins=fixture['source_blobs']
        main_calls=0
        def head(branch):
            nonlocal main_calls
            if branch=='main':
                main_calls+=1
                return fixture['source_commit' if main_calls<=2 else 'advanced_main_commit']
            return HEAD
        api.head=head
        with self.code():
            result=project_verified(api,state(),{'graph_projection_policy':POLICY},api.rebuild)
        self.assertEqual(result['digest'],GRAPH['content_sha256'])
        self.assertEqual(api.cursor['source_commit'],fixture['source_commit'])
        self.assertEqual(api.cursor['verified_main_commit'],fixture['advanced_main_commit'])
        self.assertEqual(api.builds,1)

    def test_actual_source_change_after_build_blocks_cursor(self):
        api=FakeAPI();api.main_changes=True;api.change_after=2
        api.changed_pins[SOURCE_PATHS[0]]='8'*40
        diagnostics=SimpleNamespace(data={})
        def rebuild(pinned,s):
            for path in SOURCE_PATHS:
                pinned.read('main',path)
                pinned.json('main',path)
            return api.rebuild(pinned,s)
        with self.code(),self.assertRaisesRegex(Rejected,'Trusted graph sources changed'):
            project_verified(api,state(),{'graph_projection_policy':POLICY},rebuild,diagnostics)
        self.assertEqual(api.builds,1)
        self.assertIsNone(api.cursor)
        self.assertFalse(any(c[1]=='main' for c in api.calls if c[0] in {'json','read'}))
        self.assertEqual(diagnostics.data['graph_projection']['phase'],'verifying-source-pins')

    def test_missing_source_after_main_move_fails_closed(self):
        api=FakeAPI();api.main_changes=True;api.change_after=2
        api.changed_pins[SOURCE_PATHS[0]]=None
        with self.code(),self.assertRaisesRegex(Rejected,'Trusted graph source unavailable'):
            project_verified(api,state(),{'graph_projection_policy':POLICY},api.rebuild)
        self.assertIsNone(api.cursor)

    def test_new_mutable_dependency_requires_fingerprint_registration(self):
        api=FakeAPI()
        def rebuild(pinned,s):
            pinned.json('main','lab/factory/unregistered-source.json')
        with self.code(),self.assertRaisesRegex(Rejected,'Unfingerprinted graph source'):
            project_verified(api,state(),{'graph_projection_policy':POLICY},rebuild)
        self.assertIsNone(api.cursor)

    def test_changed_trusted_code_still_invalidates_cursor(self):
        api=FakeAPI()
        with self.code():
            project_verified(api,state(),{'graph_projection_policy':POLICY},api.rebuild)
        with patch('projection_cache.trusted_code_hash',return_value='f'*64):
            project_verified(api,state(),{'graph_projection_policy':POLICY},api.rebuild)
        self.assertEqual(api.builds,2)
