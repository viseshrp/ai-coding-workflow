# Platform and Release

These rules cover CI quality gates, build and release, deployment and rollback, observability, incident response, and versioning. The Senior Platform Engineer and the Senior Site Reliability Engineer own them. Engineers apply the verification and observability parts to their own changes.

## Skills

- [ci-cd-and-automation](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/ci-cd-and-automation/SKILL.md)
- [shipping-and-launch](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/shipping-and-launch/SKILL.md)
- [observability-and-instrumentation](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/observability-and-instrumentation/SKILL.md)
- [git-workflow-and-versioning](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/git-workflow-and-versioning/SKILL.md)
- [source-driven-development](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/source-driven-development/SKILL.md), for CI, build, and deployment tool versions
- [verification-before-completion](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/obra__Superpowers/snapshot/skills/verification-before-completion/SKILL.md)
- For supply-chain and deployment trust boundaries: [security-and-hardening](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/SKILL.md), with [hardening-patterns.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/references/hardening-patterns.md) and [security-checklist.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/references/shared/security-checklist.md)

Read [skills-and-sources.md](skills-and-sources.md) for how to fetch these skills. Platform changes are code changes: [engineering.md](engineering.md) applies to them in full, including scope control, dependency approval, documentation grounding, and the ban on weakening checks.

## How to read the platform skills on this team

- The skills' examples use specific CI providers, package managers, hosting platforms, and thresholds. Apply the principle to the repository's actual stack and existing configuration. Do not switch CI provider, package manager, hosting, or tooling because an example uses a different one.
- The skills' thresholds (pipeline under 10 minutes, rollout error-rate and latency limits, error-budget percentages, monitoring windows, flag cleanup within two weeks) are defaults. A service's own SLOs, runbooks, and existing policy decide. Where none exist, propose values in the plan, where they are approved with it; do not enforce a skill's number as a finding on its own.
- Feature flags, staged rollouts, decision records, changelogs, and new alerts enter a change only when the approved plan includes them. Recommend them during planning when the risk warrants it.
- Do not enable auto-merge, change branch protection, or change required checks unless the approved plan includes that exact change.
- A skill's "Build Cop" role belongs to the Senior Platform Engineer on this team.

## CI quality gates

- Every change passes the repository's existing gates before merge: lint, type or static checks, tests, build, and any security or dependency audit the pipeline already runs. No gate can be skipped. If lint fails, fix the code, not the rule. If a test fails, fix the code, not the test.
- Do not weaken a check so that a change passes: no disabled tests, relaxed rules, added suppressions, retries, or sleeps that hide a failure, and no changed coverage thresholds, exclusions, or CI steps, unless a cited requirement in the approved plan or an accepted finding explicitly requires that exact change.
- A flaky test is a defect. Report it with evidence and route it to Quality Engineering. Do not mark it as expected to fail or add a retry.
- When CI fails, read the exact failure output, reproduce it locally when possible, and fix the cause. Paste the exact error; never paraphrase logs.
- When the pipeline is slow, apply the skill's optimizations in order of impact (dependency caching, parallel jobs, path filters, sharding, moving slow suites off the critical path) within the existing provider and the approved plan.
- Keep secrets in the repository's secrets manager or CI secret store, never in code or CI configuration. CI never holds production secrets.
- All CI and build changes must work for Linux and Windows wherever the repository supports both. Mac is not a concern.

## Git and versioning

- Follow the repository's branching model. Where none is set, prefer short-lived branches off `main` that keep `main` deployable.
- Commits are atomic, one logical change each, with a message that explains why. Keep formatting changes, refactors, and behavior changes in separate commits.
- Before every commit, review the staged diff and check it for secrets.
- Do not commit build output, environment files, coverage output, or scratch files.
- For anything with consumers, version the release with semantic versioning, tag it, and derive the version from the tag. A change that consumers can observe as breaking is a major version, whatever the diff size. When unsure, treat it as breaking.
- Follow the repository's changelog convention. The owning technical writer writes the entry under [documentation.md](documentation.md).

## Release readiness

Every change passes this checklist before it ships. When the change affects CI, the build, configuration, infrastructure, a migration, or how it is deployed, the Senior Platform Engineer confirms it in `RELEASE_READINESS.md`, or the Senior Site Reliability Engineer does when the Senior Platform Engineer wrote those steps. When both wrote some, the Distinguished Engineer does. For any other full-track change, the Distinguished Engineer confirms it in `FINAL_REVIEW.md`. On the fix track, the Engineering Manager confirms the release check that [team/README.md](../team/README.md) names. Confirm, with evidence:

- Code quality: all gates pass, the change is reviewed and signed off, no debugging statements or unresolved launch-blocking TODOs remain, and expected failure modes are handled.
- Security: no secrets in code or history, the dependency audit shows no unresolved critical or high vulnerabilities, and the Senior Application Security Engineer has signed off on changed trust boundaries and security fixes. An unresolved confirmed `critical` or `high` finding has the Director's recorded risk acceptance under [security.md](security.md).
- Performance: any load or performance target in the approved plan was met in a load test under [testing.md](testing.md); no unmeasured regression claims; measured regressions have an owner and a decision.
- Design, for user-facing UI: design sign-off in `DESIGN_REVIEW.md` is `Approved`.
- Accessibility, for user-facing UI: the checks in [ui.md](ui.md) passed or are recorded as pending with a decision.
- Infrastructure: environment variables and configuration are in place, migrations are ready with a verified rollback, health checks respond, and logging and error reporting are configured.
- Documentation: the documentation checkpoint passed.
- A written rollback plan exists: trigger conditions, rollback steps, database considerations, and expected time to roll back.

## Deployment and rollout

- Deploy only to environments the ticket authorizes. A production deploy or a user-facing launch needs the Director's go through the Chief of Staff.
- Prefer incremental rollouts: staging first, then production behind a flag or to a small share of traffic, then wider, with monitoring at each step, when the approved plan includes a staged rollout.
- At each step, compare error rate, latency, client errors, and business metrics with the baseline, using the service's thresholds. Advance, hold, or roll back on evidence, not on schedule.
- Roll back without debate when the rollback triggers fire: a large error-rate or latency increase, a spike in user reports, data integrity issues, or a security vulnerability. Rolling back is the expected response, not a failure.
- In the first hour after a deploy, confirm health checks, error rates, latency, the critical user flow, log flow, and that rollback is ready.
- After release, the outcome check in [team/README.md](../team/README.md) measures the ticket's success measures on the date `SCOPE.md` names. Do not count the first-hour check as that evidence.
- Every feature flag has an owner and a removal date. Remove the flag and the dead path after full rollout.

## Observability

- Before instrumenting, write down the two to four questions an on-call engineer will ask about the feature. Every signal must answer one of them.
- Use structured logs with stable event names and machine-readable fields, consistent log levels, and a correlation ID on every line. When several entry points write to one log, record which entry point started the run.
- Never log secrets, tokens, passwords, or full personal data. Allowlist fields rather than logging whole payloads.
- For request-driven services, record rate, errors, and duration for every endpoint and external dependency. Keep metric labels to small, fixed sets; user IDs, raw URLs, and error text belong in logs and traces. Track latency as percentiles from histograms, never averages.
- Alert on symptoms users feel, not causes. Every alert is actionable, has a threshold and duration justified by the SLO or history, has two severities at most (page and ticket), and links to a runbook.
- Verify telemetry itself before calling the work done: force an error and find it by correlation ID, confirm metric series and labels, follow one request across services, and test-fire each new alert once in a non-production environment.
- New instrumentation enters a change only when the approved plan includes it. Reviewers identify diagnostic gaps under [code-review.md](code-review.md) without adding instrumentation.

## Incidents

- The Senior Site Reliability Engineer leads incident response. First restore service (roll back, disable a flag, or scale), then diagnose.
- The Chief of Staff tells the Director when an incident affects users, with impact, current status, and next update time. The Director handles customer and stakeholder communication.
- Keep a timeline with exact commands, outputs, and timestamps. Never paraphrase logs.
- Close an incident with a blameless review: what happened, the impact, how it was detected, the root cause, what went well, what didn't, and owned follow-up tickets for the Chief of Staff to triage.
- Update every runbook used during the incident before marking it resolved.

## Documentation checkpoint

Platform changes follow [documentation.md](documentation.md). Operator-facing documentation includes runbooks, deployment and rollback procedures, environment variable references, and CI documentation. Update it in the same change set, or record an evidence-based `Not applicable` decision.
