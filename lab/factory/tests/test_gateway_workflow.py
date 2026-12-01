"""Deployment guards for command lanes whose branch ancestry stays old.

The live branch rollout and Actions readback remain separate operational checks.
These stdlib-only checks protect the trusted caller/callee deployment boundary.
"""
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[3]
WORKFLOWS = ROOT / '.github' / 'workflows'


class GatewayWorkflowDeployment(unittest.TestCase):
    def setUp(self):
        self.caller = (WORKFLOWS / 'lab-admission.yml').read_text()
        self.runner = (WORKFLOWS / 'lab-admission-runner.yml').read_text()

    def test_old_lane_caller_resolves_execution_settings_from_trusted_main(self):
        # ./ would load the reusable definition from the old command branch.
        calls = re.findall(r'^    uses: (.+)$', self.caller, re.M)
        self.assertEqual(calls, [
            'bombadil-labs/research-lab/.github/workflows/lab-admission-runner.yml@main'
        ])
        self.assertNotRegex(self.caller, r'(?m)^\s+(?:run|runs-on|steps|timeout-minutes):')
        self.assertNotIn('secrets: inherit', self.caller)
        self.assertIn('  contents: write\n', self.caller)
        self.assertIn('  workflow_call:\n', self.runner)
        self.assertNotIn('  workflow_dispatch:', self.runner)
        self.assertNotIn('  push:', self.runner)

    def test_trigger_contract_keeps_existing_lanes_and_recovers_job_changes(self):
        for branch in ('main', 'research/commands-w1', 'research/commands-w2',
                       'research/commands-w3', 'research/commands-health',
                       'research/commands-curator', 'research/discovery-scout'):
            self.assertIn('      - ' + branch + '\n', self.caller)
        self.assertIn("      - 'research/commands-visitor-*'\n", self.caller)
        for path in ('lab/factory/commands/**', 'lab/factory/discovery/scans/**',
                     'lab/factory/CONTROL.json', 'lab/factory/ADMISSION.json',
                     'lab/factory/authorizations/**',
                     '.github/workflows/lab-admission.yml',
                     '.github/workflows/lab-admission-runner.yml'):
            self.assertIn("      - '" + path + "'\n", self.caller)
        self.assertIn("    - cron: '17 * * * *'\n", self.caller)
        self.assertIn('        options: [inspect, bootstrap]\n', self.caller)

    def test_single_serialization_gate_preserves_cache_and_failure_diagnostics(self):
        # Caller/callee reuse of one group can make a job block on itself.
        self.assertNotRegex(self.caller, r'(?m)^concurrency:')
        self.assertEqual(self.runner.count('  group: lab-admission-gateway-v3\n'), 1)
        self.assertIn('  cancel-in-progress: false\n', self.runner)
        self.assertIn('    timeout-minutes: 15\n', self.runner)
        self.assertIn('          ref: main\n', self.runner)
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
