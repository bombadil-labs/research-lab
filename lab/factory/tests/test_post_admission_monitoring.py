"""Projection failures cannot erase accepted work or hide a fresh state audit."""
from copy import deepcopy
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engine'))
import runner
from test_outbox_reconcile_portfolio import fixture, CONTROL


class API:
    def __init__(self):
        self.state=fixture();self.tip='a'*40;self.reads=[];self.fail_read=False

    def head(self, branch):
        self.reads.append(('head',branch))
        if self.fail_read:raise RuntimeError('SECRET-BEARER')
        return self.tip

    def json(self, ref, path):
        self.reads.append((ref,path))
        if path==runner.POOL:
            if ref!=self.tip:raise AssertionError('Unpinned audit')
            return deepcopy(self.state),'c'*40
        if path=='lab/factory/CONTROL.json':return deepcopy(CONTROL),'d'*40
        if path=='lab/factory/ADMISSION.json':return {'enabled':True},'e'*40
        raise AssertionError(path)

    def raw_pool(self):
        # This is an already migrated fixture; main has no storage work to do.
        return {**deepcopy(self.state),'_storage':{}},'c'*40,self.tip


class PostAdmissionMonitoring(unittest.TestCase):
    def test_missing_control_cannot_be_reported_as_verified_health(self):
        api=API();original=api.json
        api.json=lambda ref,path:(None,None) if path=='lab/factory/CONTROL.json' else original(ref,path)
        with tempfile.TemporaryDirectory() as directory:
            diag=runner.Diagnostics(Path(directory)/'diagnostic.json')
            state,_,control=runner.audit_canonical_state(api,diag)
            self.assertIsNone(state);self.assertIsNone(control)
            self.assertEqual(diag.data['state_audit']['verification'],'unverified')
            self.assertEqual(len(diag.data['failures']),1)

    def test_partial_inbox_failure_keeps_original_failure_phase_and_audits(self):
        api=API();before=deepcopy(api.state)
        invocation=SimpleNamespace(authorize=lambda config:('registered-actor','connector',{}),
                                   provenance=lambda:{'host':'test-connector'})
        with tempfile.TemporaryDirectory() as directory:
            diag=runner.Diagnostics(Path(directory)/'diagnostic.json')
            with patch('frontdesk.run',return_value=[]),\
                 patch('runner.scan_inbox',side_effect=RuntimeError('SECRET-INBOX')),\
                 patch('projection_cache.project_verified',return_value={}),\
                 patch('runner.reconcile_projected_outbox',side_effect=lambda a,s,h,g:s),\
                 patch('runner.refresh_views'),patch('discovery_host.run',return_value={}):
                runner.main(api,diag,invocation)
            self.assertEqual(diag.data['failures'][0]['stage'],'durable-inbox')
            self.assertEqual(len(diag.data['failures']),1)
            self.assertEqual(diag.data['state_audit']['verification'],'verified')
            self.assertEqual(api.state,before)
            self.assertNotIn('SECRET',diag.path.read_text())

    def test_failed_projection_preserves_admission_and_runs_fresh_audit(self):
        api=API();before=deepcopy(api.state)
        with tempfile.TemporaryDirectory() as directory:
            diag=runner.Diagnostics(Path(directory)/'diagnostic.json')
            def fail(*args):
                api.tip='b'*40
                raise RuntimeError('SECRET-PAYLOAD')
            with patch('projection_cache.project_verified',side_effect=fail),\
                 patch('runner.reconcile_projected_outbox') as reconcile,\
                 patch('runner.refresh_views') as views,\
                 patch('discovery_host.run',return_value={'status':'unchanged'}) as discovery:
                runner.post_admission_maintenance(api,diag)
            self.assertEqual(api.state,before)
            self.assertEqual(diag.data['failures'][0]['stage'],'projections')
            self.assertEqual(diag.data['state_audit']['canonical_head'],'b'*40)
            self.assertEqual(diag.data['previous_state_audit']['verification'],'historical')
            self.assertEqual(diag.data['state_audit']['verification'],'verified')
            reconcile.assert_not_called();views.assert_not_called();discovery.assert_called_once()
            self.assertNotIn('SECRET',diag.path.read_text())

    def test_lost_reconciliation_ack_reports_committed_revision(self):
        api=API();start=api.state['revision']
        with tempfile.TemporaryDirectory() as directory:
            diag=runner.Diagnostics(Path(directory)/'diagnostic.json')
            def lost_ack(*args):
                api.state['revision']+=1;api.tip='b'*40
                raise RuntimeError('Lost acknowledgement after canonical CAS')
            with patch('projection_cache.project_verified',return_value={}),\
                 patch('runner.reconcile_projected_outbox',side_effect=lost_ack),\
                 patch('runner.refresh_views') as views,\
                 patch('discovery_host.run',return_value={}):
                runner.post_admission_maintenance(api,diag)
            self.assertEqual(diag.data['state_audit']['revision'],start+1)
            self.assertEqual(diag.data['failures'][0]['stage'],'outbox-reconciliation')
            views.assert_not_called()

    def test_failed_final_read_never_labels_prior_snapshot_current(self):
        api=API()
        with tempfile.TemporaryDirectory() as directory:
            diag=runner.Diagnostics(Path(directory)/'diagnostic.json')
            def fail(*args):
                api.fail_read=True
                raise RuntimeError('Rate limit after earlier observation')
            with patch('projection_cache.project_verified',side_effect=fail),\
                 patch('discovery_host.run') as discovery:
                runner.post_admission_maintenance(api,diag)
            self.assertEqual(diag.data['state_audit']['verification'],'unverified')
            self.assertIsNone(diag.data['state_audit']['revision'])
            self.assertEqual(diag.data['previous_state_audit']['verification'],'historical')
            self.assertNotIn('SECRET',diag.path.read_text())
            discovery.assert_not_called()

    def test_display_failure_does_not_replay_or_reject_accepted_commands(self):
        api=API();before=deepcopy(api.state)
        with tempfile.TemporaryDirectory() as directory:
            diag=runner.Diagnostics(Path(directory)/'diagnostic.json')
            with patch('projection_cache.project_verified',return_value={}),\
                 patch('runner.reconcile_projected_outbox',side_effect=lambda a,s,h,g:s) as reconcile,\
                 patch('runner.refresh_views',side_effect=RuntimeError('partial view write')),\
                 patch('runner.scan_inbox') as scan,\
                 patch('discovery_host.run',return_value={}):
                runner.post_admission_maintenance(api,diag)
            scan.assert_not_called();self.assertEqual(reconcile.call_count,1)
            self.assertEqual(api.state,before)
            self.assertEqual(diag.data['failures'][0]['stage'],'display-projections')
            self.assertEqual(diag.data['state_audit']['verification'],'verified')


if __name__=='__main__':unittest.main()
