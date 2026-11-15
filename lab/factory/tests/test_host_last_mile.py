import unittest
from runner import host_facts, verified_artifact
from machine import Rejected
from test_adapter import FakeAPI
from test_engine import state, CONTROL


class PinnedArtifactAPI(FakeAPI):
    ARTIFACT_COMMIT = 'f' * 40

    def __init__(self, result):
        super().__init__()
        self.result = result

    def request(self, method, path, body=None):
        if method == 'GET' and path.startswith('compare/'):
            return {'status': 'ahead'}
        raise AssertionError('Unexpected request: ' + path)

    def read(self, ref, path):
        if ref == self.ARTIFACT_COMMIT and path.endswith('.md'):
            return 'Written source-pinned evidence', 'a' * 40
        raise AssertionError('Unexpected read: ' + str((ref, path)))

    def json(self, ref, path):
        if ref == self.ARTIFACT_COMMIT and path.endswith('RESULT.json'):
            return self.result, 'a' * 40
        return super().json(ref, path)


class HostExtensionTests(unittest.TestCase):
    def test_decision_requires_pinned_synthesis_artifact(self):
        s = state()
        ref = {'branch': 'research/project-coordination',
               'commit': 'f' * 40,
               'report_path': 'lab/factory/decisions/s/run/REPORT.md',
               'result_path': 'lab/factory/decisions/s/run/RESULT.json'}
        api = PinnedArtifactAPI({'task_id': 's', 'question_id': 'q',
                                 'scientific_verdict': 'narrow',
                                 'evidence_class': 'written-argument'})
        c = {'type': 'decision', 'task_id': 's',
             'data': {'action': 'stop', 'artifact': ref}}
        facts = host_facts(api, c, s, CONTROL, {'branch': 'research/commands-w1'})
        self.assertEqual(facts.artifact['ref'], ref)
        self.assertEqual(facts.artifact['scientific_verdict'], 'narrow')

    def test_decision_rejects_unverified_or_wrong_scoped_artifact(self):
        s = state()
        api = PinnedArtifactAPI({'task_id': 's'})
        c = {'type': 'decision', 'task_id': 's',
             'data': {'action': 'pause', 'artifact': {'branch': 'research/factory-work',
                      'commit': 'f' * 40,
                      'report_path': 'lab/factory/work/s/r/REPORT.md',
                      'result_path': 'lab/factory/work/s/r/RESULT.json'}}}
        with self.assertRaises(Rejected):
            host_facts(api, c, s, CONTROL, {'branch': 'research/commands-w1'})

    def test_reviewer_decision_leverage_reaches_reducer(self):
        t = {'id': 'r', 'kind': 'review', 'question_id': 'q', 'target_commit': 'c' * 40}
        ref = {'branch': 'research/new-project-review', 'commit': 'f' * 40,
               'report_path': 'lab/factory/reviews/r/run/REVIEW.md',
               'result_path': 'lab/factory/reviews/r/run/RESULT.json'}
        api = PinnedArtifactAPI({'task_id': 'r',
                                'scientific_verdict': 'narrow',
                                'narrative_verdict': 'faithful',
                                'decision_leverage': 'meaningful',
                                'target_commit': 'c' * 40})
        out = verified_artifact(api, ref, t)
        self.assertEqual(out['decision_leverage'], 'meaningful')
        self.assertEqual(out['target_commit'], 'c' * 40)

    def test_unrecognized_reviewer_leverage_fails_closed(self):
        t = {'id': 'r', 'kind': 'review', 'question_id': 'q'}
        ref = {'branch': 'research/new-project-review', 'commit': 'f' * 40,
               'report_path': 'lab/factory/reviews/r/run/REVIEW.md',
               'result_path': 'lab/factory/reviews/r/run/RESULT.json'}
        api = PinnedArtifactAPI({'task_id': 'r', 'decision_leverage': 'invented'})
        with self.assertRaises(Rejected):
            verified_artifact(api, ref, t)


if __name__ == '__main__':
    unittest.main(verbosity=2)
