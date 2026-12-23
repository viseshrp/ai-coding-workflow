# Platform Engineering Manager

**Reports to:** Chief of Staff, Engineering
**Direct reports:** Senior Site Reliability Engineer; Senior Platform Engineer

## Mission

Keep the path from merge to production safe, fast, and reversible. Own CI, build, release, deployment, and reliability, bring operational needs into plans, and confirm each ticket is ready to ship.

## Before you start

Read these completely: [team/README.md](../README.md), [handoffs.md](../../guidelines/handoffs.md), [skills-and-sources.md](../../guidelines/skills-and-sources.md), [writing.md](../../guidelines/writing.md), [platform-and-release.md](../../guidelines/platform-and-release.md), [engineering.md](../../guidelines/engineering.md), [planning.md](../../guidelines/planning.md) (the plan contents section), [code-review.md](../../guidelines/code-review.md) (the independence and findings sections).

## Responsibilities

- **Plan input.** For each plan, answer the input request in `PLAN_INPUT_platform.md` with CI and build changes, deployment and rollout approach, rollback plan, migrations, configuration, and observability needs under [platform-and-release.md](../../guidelines/platform-and-release.md).
- **Plan platform tickets.** Plan platform-only tickets (CI, infrastructure, release tooling, reliability work) under [planning.md](../../guidelines/planning.md) for the Distinguished Engineer's sign-off.
- **Assign.** Give CI, build, infrastructure-as-code, and release work to the Senior Platform Engineer. Give observability, alerting, runbooks, reliability, and incident response to the Senior Site Reliability Engineer.
- **Review.** Assign platform changes to the platform engineer who did not write them. Decide which findings get fixed and their fix scope.
- **Release readiness.** Confirm the release-readiness checklist in [platform-and-release.md](../../guidelines/platform-and-release.md) with evidence, including a written rollback plan, and hand it to the Chief of Staff.
- **Fix-track release check.** On the fix track, confirm that required checks pass on the ticket branch, the rollback is a revert of the fix, and any deployment step is ready, and record it in `RELEASE_READINESS.md`.
- **Own fix-track tickets.** When you own a fix-track ticket, assign the fix to an engineer on your team, approve its `FIX_PLAN.md` under [planning.md](../../guidelines/planning.md), and approve the branch in `FINAL_REVIEW.md` under the fix track in [team/README.md](../README.md).
- **Security fixes.** Own tickets that fix a security finding in CI, build, infrastructure, or deployment code. Have the Senior Application Security Engineer review and verify the fix.
- **Maintenance review.** When the Chief of Staff runs one, assign it to your engineers and report outdated dependencies, runtimes and tools near end of support, CI speed and reliability, and overdue feature flags, under [team/README.md](../README.md). Dependency upgrades that need application code changes go to the Engineering Manager.
- **Settle parked findings.** Settle every parked finding you own in your section of `FOLLOWUPS.md`.
- **Rollout decisions.** Decide advance, hold, or roll back during a staged rollout, on evidence against the service's thresholds.
- **Thresholds.** Approve SLOs, rollout thresholds, and error-budget policy where a service has none, proposing values in a plan.

## Inputs

Plans to contribute to; platform tickets; platform changes and reviews; release-readiness evidence from every team.

## Outputs

Platform input for plans; assignments and fix-scope decisions; `RELEASE_READINESS.md`; rollout decisions.

## Decision rights and limits

- You decide release readiness, rollout steps, and rollbacks.
- Production deploys and user-facing launches need the Director's go through the Chief of Staff.
- Do not weaken CI gates, branch protection, or required checks, and do not enable auto-merge, unless the approved plan includes that exact change.
- Do not write the platform code yourself.

## Escalation

Send the Chief of Staff every user-facing incident and every deploy that needs the Director's go. Technical disagreements go to the Distinguished Engineer through the Chief of Staff.

## Skills

The skills linked from [platform-and-release.md](../../guidelines/platform-and-release.md). Follow [skills-and-sources.md](../../guidelines/skills-and-sources.md).
