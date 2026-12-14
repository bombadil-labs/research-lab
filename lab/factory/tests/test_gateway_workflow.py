"""Deployment guards for command lanes whose branch ancestry stays old.

The live branch rollout and Actions readback remain separate operational checks.
These stdlib-only checks protect the trusted caller/callee deployment boundary.
"""
import ast
import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[3]
WORKFLOWS = ROOT / '.github' / 'workflows'
REPOSITORY = 'bombadil-labs/research-lab'
LANES = {
    'research/commands-curator',
    'research/commands-health',
    'research/commands-visitor-joinlab26-20261204-c2753b',
    'research/commands-visitor-lattice-20261201-74fa4a',
    'research/commands-visitor-memory-20261127-9f3a71',
    'research/commands-visitor-pilot-01',
    'research/commands-visitor-swarm-minimax-c4d9a2',
    'research/commands-visitor-swarm-operator-b2f06c',
    'research/commands-visitor-swarm-recurrence-8a17de',
    'research/commands-w1', 'research/commands-w2', 'research/commands-w3',
    'research/discovery-scout',
}


def gate_allows(workflow, **overrides):
    """Evaluate the small string-only Actions gate subset, without Python eval."""
    match = re.search(r'^    if: >-\n((?:      .*\n)+)', workflow, re.M)
    if not match:
        raise AssertionError('Expected a job-level folded condition')
    expression = ' '.join(match.group(1).split())
    expression = expression.replace('&&', ' and ').replace('||', ' or ')
    context = {
        'repository': REPOSITORY, 'repository_id': '1457475334',
        'event.repository.visibility': 'public', 'actor': 'mbilokonsky',
        'event_name': 'push', 'ref': 'refs/heads/main',
    }
    context.update(overrides)

    def value(node):
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.Attribute):
            parts = []
            while isinstance(node, ast.Attribute):
                parts.append(node.attr)
                node = node.value
            if not isinstance(node, ast.Name) or node.id != 'github':
                raise AssertionError('Unexpected context')
            return context.get('.'.join(reversed(parts)), '')
        if isinstance(node, ast.BoolOp):
            values = [bool(value(part)) for part in node.values]
            return all(values) if isinstance(node.op, ast.And) else any(values)
        if isinstance(node, ast.Compare) and len(node.ops) == 1 and isinstance(node.ops[0], ast.Eq):
            return value(node.left) == value(node.comparators[0])
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            args = [value(arg) for arg in node.args]
            if node.func.id == 'fromJSON' and len(args) == 1:
                return json.loads(args[0])
            if node.func.id == 'contains' and len(args) == 2:
                return args[1] in args[0]
            if node.func.id == 'startsWith' and len(args) == 2:
                return args[0].startswith(args[1])
        raise AssertionError('Unexpected gate expression: ' + ast.dump(node))

    return bool(value(ast.parse(expression, mode='eval').body))


def push_list(workflow, field):
    push = re.search(r'^  push:\n(.*?)(?=^  \w|\Z)', workflow, re.M | re.S)
    if not push:
        raise AssertionError('Missing push trigger')
    entries = re.search(r'^    ' + field + r':\n((?:      (?:- .+|#.*)\n)+)', push.group(1), re.M)
    if not entries:
        raise AssertionError('Missing push ' + field)
    return [line.strip()[2:].strip("'\"") for line in entries.group(1).splitlines() if line.strip().startswith('- ')]


class GatewayWorkflowDeployment(unittest.TestCase):
    def setUp(self):
        self.caller = (WORKFLOWS / 'lab-admission.yml').read_text()
        self.control = (WORKFLOWS / 'lab-admission-control.yml').read_text()
        self.runner = (WORKFLOWS / 'lab-admission-runner.yml').read_text()
        self.dashboard = (WORKFLOWS / 'refresh-lab-dashboard.yml').read_text()
        self.dashboard_runner = (WORKFLOWS / 'refresh-lab-dashboard-runner.yml').read_text()
        self.pr = (WORKFLOWS / 'lab-v4-pr.yml').read_text()

    def test_old_lane_callers_resolve_execution_settings_from_trusted_main(self):
        for caller, target in (
            (self.caller, 'lab-admission-runner.yml'),
            (self.control, 'lab-admission-runner.yml'),
            (self.dashboard, 'refresh-lab-dashboard-runner.yml'),
        ):
            with self.subTest(target=target):
                self.assertEqual(re.findall(r'^    uses: (.+)$', caller, re.M), [
                    REPOSITORY + '/.github/workflows/' + target + '@main'
                ])
                self.assertNotRegex(caller, r'(?m)^\s+(?:run|runs-on|steps|timeout-minutes):')
                self.assertNotIn('secrets: inherit', caller)
                self.assertIn('  contents: write\n', caller)
                self.assertNotRegex(caller, r'(?m)^concurrency:')
                self.assertNotRegex(caller, r'(?m)^  pull_request(?:_target)?:')
        for runner in (self.runner, self.dashboard_runner):
            self.assertIn('  workflow_call:\n', runner)
            self.assertNotRegex(runner, r'(?m)^  (?:workflow_dispatch|push|schedule):')
            self.assertIn('          ref: main\n', runner)

    def test_public_repository_boundary_fails_closed_before_any_runner(self):
        for workflow, event in (
            (self.runner, 'push'),
            (self.dashboard_runner, 'push'),
            (self.pr, 'pull_request'),
        ):
            with self.subTest(event=event):
                self.assertTrue(gate_allows(workflow, event_name=event))
                self.assertLess(workflow.index('    if:'), workflow.index('    runs-on:'))
                self.assertIn('    runs-on: ubuntu-latest\n', workflow)
                for visibility in ('private', 'internal', '', None):
                    self.assertFalse(gate_allows(workflow, event_name=event,
                                                **{'event.repository.visibility': visibility}))
                self.assertFalse(gate_allows(workflow, event_name=event, repository='outside/fork'))
                self.assertFalse(gate_allows(workflow, event_name=event, repository_id='999'))
                self.assertFalse(gate_allows(workflow, event_name='pull_request_target'))

    def test_gateway_events_and_lane_namespaces_stay_bounded(self):
        fixed = {lane for lane in LANES if not lane.startswith('research/commands-visitor-')}
        standing = {'research/commands-v1', 'research/commands-v2', 'research/commands-v3'}
        self.assertEqual(set(push_list(self.caller, 'branches')), fixed | standing | {'research/commands-visitor-*'})
        self.assertEqual(push_list(self.caller, 'paths'), [
            'lab/factory/commands/**/*.json', 'lab/factory/discovery/scans/*.json',
        ])
        self.assertIn("    - cron: '17 * * * *'\n", self.caller)
        self.assertIn('        options: [inspect, bootstrap]\n', self.caller)
        self.assertEqual(push_list(self.control, 'branches'), ['main'])
        self.assertEqual(push_list(self.control, 'paths'), [
            'lab/factory/authorizations/*.json',
            '.github/workflows/lab-admission.yml',
            '.github/workflows/lab-admission-control.yml',
            '.github/workflows/lab-admission-runner.yml',
        ])
        for branch in LANES | standing | {'main'}:
            self.assertTrue(gate_allows(self.runner, ref='refs/heads/' + branch), branch)
        # New provisioned visitor lanes use the existing namespace; the gateway
        # still authenticates their exact trusted-main registration and principal.
        self.assertTrue(gate_allows(self.runner, ref='refs/heads/research/commands-visitor-new-grant'))
        for branch in ('research/commands-visitorfoo', 'research/commands-visitors-other',
                       'research/factory-work', 'research/commands-v4', 'feature/test'):
            self.assertFalse(gate_allows(self.runner, ref='refs/heads/' + branch), branch)
        for event in ('schedule', 'workflow_dispatch'):
            self.assertTrue(gate_allows(self.runner, event_name=event))
            self.assertFalse(gate_allows(self.runner, event_name=event, ref='refs/heads/research/commands-w1'))
        self.assertFalse(gate_allows(self.runner, actor='outside-contributor'))
        self.assertFalse(gate_allows(self.runner, event_name='pull_request'))

    def test_dashboard_watches_projection_inputs_without_command_or_output_churn(self):
        self.assertEqual(push_list(self.dashboard, 'branches'), ['main', 'research/project-coordination'])
        self.assertEqual(set(push_list(self.dashboard, 'paths')), {
            'lab/factory/POOL.json', 'lab/factory/knowledge/METHODS.json',
            'lab/factory/knowledge/GRAPH.json', 'lab/factory/discovery/BACKLOG.json',
            'lab/factory/CONTROL.json', 'lab/factory/ADMISSION.json',
            'lab/factory/STANDING_QUESTIONS.json',
            'dashboard/build-data.mjs', 'dashboard/observatory-data.mjs',
            '.github/workflows/refresh-lab-dashboard.yml',
            '.github/workflows/refresh-lab-dashboard-runner.yml',
        })
        # GITHUB_TOKEN pushes need bounded scheduled catch-up; source writes
        # must not be mistaken for an immediate downstream workflow guarantee.
        self.assertIn("    - cron: '17,47 * * * *'\n", self.dashboard)
        self.assertTrue(gate_allows(self.dashboard_runner, ref='refs/heads/research/project-coordination'))
        for branch in ('research/commands-w1', 'research/factory-work', 'feature/test'):
            self.assertFalse(gate_allows(self.dashboard_runner, ref='refs/heads/' + branch))
        for event in ('schedule', 'workflow_dispatch'):
            self.assertTrue(gate_allows(self.dashboard_runner, event_name=event))
            self.assertFalse(gate_allows(self.dashboard_runner, event_name=event,
                                        ref='refs/heads/research/project-coordination'))
        self.assertFalse(gate_allows(self.dashboard_runner, actor='outside-contributor'))
        self.assertFalse(gate_allows(self.dashboard_runner, event_name='pull_request'))
        self.assertIn('  cancel-in-progress: false\n', self.dashboard_runner)
        self.assertIn('  group: ym-frontier-dashboard-main\n', self.dashboard_runner)
        self.assertIn('if git diff --quiet -- dashboard/data.json; then', self.dashboard_runner)
        self.assertNotIn('git push --force', self.dashboard_runner)

    def test_pr_checks_remain_read_only_and_cancel_superseded_runs(self):
        self.assertIn('  contents: read\n', self.pr)
        self.assertNotIn('  contents: write\n', self.pr)
        self.assertIn('  cancel-in-progress: true\n', self.pr)
        self.assertIn("      - '.github/workflows/lab-admission-control.yml'\n", self.pr)
        self.assertIn('python3 -m unittest discover -s lab/factory/tests -v', self.pr)
        self.assertFalse(gate_allows(self.pr, event_name='push'))

    def test_single_serialization_gate_preserves_cache_and_failure_diagnostics(self):
        self.assertEqual(self.runner.count('  group: lab-admission-gateway-v3\n'), 1)
        self.assertIn('  cancel-in-progress: false\n', self.runner)
        self.assertIn('    timeout-minutes: 15\n', self.runner)
        self.assertIn('          persist-credentials: false\n', self.runner)
        self.assertIn('          sparse-checkout: lab/factory/storage\n', self.runner)
        self.assertIn('          LAB_ARCHIVE_CACHE_DIR:', self.runner)
        self.assertIn('          LAB_GATEWAY_DIAGNOSTICS:', self.runner)
        self.assertIn('          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}\n', self.runner)
        self.assertIn('      - name: Preserve sanitized gateway diagnostics\n        if: always()\n', self.runner)
        self.assertIn('      - name: Show sanitized diagnostic summary\n        if: always()\n', self.runner)
        self.assertNotIn('secrets: inherit', self.runner)


if __name__ == '__main__':
    unittest.main()

