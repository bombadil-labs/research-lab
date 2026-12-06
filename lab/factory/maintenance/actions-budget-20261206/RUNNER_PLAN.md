# Scheduled gateway execution: deployment choices

## Current evidence and decision

The reviewed connector gateway has completed production recovery from an
interactive execution environment. A real scheduled W2 run reported that its
GitHub connector and persistent driver state were available, but
`exec_command`, `write_stdin`, and `apply_patch` were unavailable. The automation
metadata says `environment_selection: inherited` with no visible attached
environment; the exposed automation create/update tools have no environment
setter. A successful interactive run therefore does not establish scheduled
execution capability.

Keep the canonical runtime hold and the five automation schedules disabled
until one actual scheduled execution path has passed verification. Automatic
GitHub-hosted gateway and dashboard runs remain disabled.

## Option 1: attach an execution-capable scheduled environment

If the user has a supported way to attach a real shell-capable environment to
these automations, this would reuse the deployed connector host, bootstrap and
driver with the fewest code changes. No such route or UI procedure has been
verified, and the available automation tools cannot configure it.

Verify the actual scheduled tool surface, private file operations, process
continuation and GitHub connector access first. Then run one full gateway canary
under the canonical hold. Resume worker schedules only after that canary succeeds;
the existing immutable front-desk authorization remains required for resuming
canonical research.

## Option 2: one dedicated self-hosted Actions runner

**Recommended if an existing, user-controlled Linux machine or VM is available.**
Reuse `.github/workflows/lab-admission-runner.yml` and the existing Python gateway.
Keep the trusted-main checkout, archive-cache checkout, validation, serialized
gateway execution, diagnostics, canonical CAS and receipt recovery intact.

1. Identify the actual host and obtain the supported administration path. It
   needs a supported GitHub runner installation, Git, Python compatible with the
   existing tests, persistent availability and outbound HTTPS access to GitHub.
   Use a dedicated account/workspace rather than a general development session.
2. Register a repository-scoped runner for `bombadil-labs/research-lab`, with a
   dedicated custom label **`lab-gateway`** and the host's real Linux/architecture
   labels. Use the current installation instructions supplied by GitHub for that
   actual host. Registration credentials must be handled on the host through the
   supported administration flow, not pasted into chat or committed to the repo.
3. Change only the trusted reusable job's runner selection to the exact dedicated
   labels: `self-hosted`, `Linux`, the verified architecture, and `lab-gateway`.
   Keep its current manual-only event guard, concurrency group and 15-minute
   timeout. Do not provide a GitHub-hosted fallback. The workflow receives its
   genuine job-scoped `GITHUB_TOKEN`; no new long-lived repository credential is
   required for gateway execution.
4. Run one manual inspection canary while canonical research is held. Confirm
   the job ran on the intended runner, all validation passed, the gateway
   completed, canonical mode stayed held, and diagnostics contain no operational
   failures. Keep pull-request jobs and command-branch executable code off this
   dedicated runner.
5. Only after success, restore command admission triggers for JSON commands under
   `lab/factory/commands/` on the exact current trusted admission/rollout lane
   allowlist, including registered visitor/scout lanes where applicable. The
   current caller inventory is recorded in `GATEWAY_CALLERS.json` alongside this
   plan; do not replace that inventory with a hardcoded worker-only list. Keep
   the thin callers pointed at the trusted reusable workflow on main. Allow only
   those allowlisted lane push events plus manual dispatch in the reusable job guard. The
   existing concurrency group coalesces pending wakes, and every wake drains
   durable inputs, so coalescing does not discard commands. Keep dashboard
   Actions disabled; gateway-produced files must not trigger new gateway runs.
6. Verify one worker's actual command-to-receipt cycle, then restore the other
   schedules through the existing control procedure. If the runner is offline,
   jobs should wait for that runner; they must not spill onto a hosted runner.

GitHub's current billing documentation states that self-hosted runner usage
does not consume included compute usage. Host operating costs and any applicable
artifact/cache storage charges remain separate. The earlier proposed charge
for self-hosted execution was postponed.

### Missing access

No suitable persistent host, host address, operating system, or administration
session has been identified. The connected GitHub account reports repository
`admin: true`, but the connector rejects both repository and organization
`actions/runners` inventory endpoints and exposes no runner-registration tool.
Repository permission alone does not provide access to install a runner on a
machine or complete its registration. Those are the concrete missing inputs.

## Vercel alternative and rejected proxy

The existing Vercel Pro team exposes real sandbox command/file APIs. A bounded
nonpersistent probe verified Python execution, private file modes and exact
base64 readback; the probe was stopped. Individual MCP calls took approximately
5–7 seconds. Transparently replacing each local driver operation with those
remote calls would add several remote calls to each of hundreds of GitHub RPCs,
projecting routine gateway passes into hours. This proxy was therefore stopped
before implementation or publication.

A native Vercel execution service could avoid those hops by calling GitHub
directly. It would require an explicitly scoped GitHub credential or GitHub App
installation, a reviewed runtime identity/admission binding, and a bounded
execution/trigger design. None is currently provisioned for this purpose.
Vercel metering and shared-credit headroom also need an explicit operating
budget. It is a separate deployment choice, not a working fallback today.

## Hosted Actions batching is only a budgeted fallback

A single scheduled hosted batch would be cheaper than one run per command, but
the remaining account allowance has not been verified. A sustainable cadence
cannot be promised without that balance, measured job charges, a finite run
budget and a hard timeout. Sparse batches also delay claim and receipt handling
relative to the current worker lease protocol. Do not restore automatic hosted
runs merely by changing their frequency.

## Primary references

- [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)
- [Update postponing self-hosted runner billing](https://github.blog/changelog/2025-12-16-coming-soon-simpler-pricing-and-a-better-experience-for-github-actions/)
- [Adding self-hosted runners](https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/add-runners)
- [Self-hosted runner requirements and outbound connectivity](https://docs.github.com/en/actions/reference/runners/self-hosted-runners)
- [Assigning runner labels](https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/apply-labels)
- [Vercel Sandbox pricing and quotas](https://vercel.com/docs/sandbox/pricing)

This document is a deployment plan. It does not register a runner, buy
infrastructure, create credentials, change spending limits or enable workflows.
