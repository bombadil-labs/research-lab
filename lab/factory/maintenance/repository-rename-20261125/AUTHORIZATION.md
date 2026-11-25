# Rename authorization and migration scope

The user's exact instruction in the current conversation, November 25, 2026:

> can we rename this repo it's no longer at all scoped to yang mills. Call this bombadil-labs/research-lab and please update any automations and rules that depend on that.

This authorizes renaming the existing private GitHub repository and updating
its dependent runtime rules, automation prompts, operational documentation and
display links. It authorizes the repository-locator field in CONTROL to change;
all other CONTROL fields remain identical. It does not authorize a new
scientific proposal, changed schedules/models/budgets, public visibility,
credentials or broader permissions.

Observed before cutover:
- GitHub repository ID: `1457475334`; node ID: `R_kgDOVt9PBg`.
- Source main: `b7ecbc6a79c91d06da448d496c00936080965b88`.
- Coordination snapshot: `5114bc50acd78cdaf459fccbb9e8cb1f90432123`, revision 196.
- Main and coordination branch metadata report `protected: false`. The ruleset
  endpoint returned a GitHub plan/feature 403; no ruleset was changed or inferred.
- The target name returned 404 before migration.
- Vercel project `prj_VVA5CcOCstUWh3B7427H629LoQf6` remains
  `ym-frontier-dashboard`, with SSO protection enabled for all deployments.
  The returned project details do not expose a Git source binding, so they do
  not independently establish that integration's rename behavior.

The separate publication-path repair branch remains unmerged. This rename
change is based on current main and does not import that repair.

Automation prompt changes preserve the four active registered jobs and fourteen
disabled historical jobs in their existing enabled states and schedules. The
unrelated prediction watch and other jobs are outside this change.

Deployment gates: exact-head CI, merge compatibility code, authenticated GitHub
Settings rename, verify unchanged repository ID, verify current-name gateway
execution and accepted receipts. Until those gates succeed, the rename is not
reported as complete.
