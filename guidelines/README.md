# Baseline Guidelines

These files are the standing rules the agent team in [`team/`](../team/README.md) works by. Each role file lists the guidelines that role must read completely before it starts work.

The rules are copied from the phase prompts in [`prompts/`](../prompts/). The phase prompts stay self-contained, so each rule now lives in two places. When a rule changes in one place, change the other in the same patch. [`AGENTS.md`](../AGENTS.md) lists which prompt sections each guideline copies.

| Guideline | What it covers | Copied from |
|---|---|---|
| [handoffs.md](handoffs.md) | The ticket folder, document names and metadata, assignments, and handoffs between roles | Artifact location and metadata rules, generated-prompt rules, and handoff rules in `01` through `10` |
| [skills-and-sources.md](skills-and-sources.md) | Where skills come from, how to read them, how to settle skill disagreements, and what "stop and ask" means on the team | `## Skill Handling Rule` in every prompt |
| [writing.md](writing.md) | `no-ai-slop` and plain-language rules for everything an agent writes | `no-ai-slop` rule in every prompt; plain-language rule in `04`, `06`, `07` |
| [engineering.md](engineering.md) | Scope, performance, dependencies, public APIs, code quality, simplicity and reuse, types, Python, comments, cross-platform rules, Git and verification | Engineering Contract in `01` (downstream copy) |
| [planning.md](planning.md) | Technical direction, clarifying a ticket, writing the plan, plan critique, revision, sign-off, and the Director's plan approval | `01`, `02`, `03` |
| [code-review.md](code-review.md) | Review dimensions, independent verification, incident diagnostics, finding format, statuses, findings approval, fixes, fix verification, attempt limit, refresh, the Director's final approval | `04`, `05`, `06` |
| [testing.md](testing.md) | Writing the minimum meaningful test set, test tooling, load tests, and auditing tests | `09`, `10`; the test tooling and load test sections are the team's own |
| [security.md](security.md) | Secure review, who fixes security findings, risk acceptance, security audit execution safety, finding bar | `04`, `13`; the fixing and risk acceptance sections are the team's own |
| [ui.md](ui.md) | UI work activation, UI skills, frontend design gate, UI skill limits, design review, prototypes | `UI work only` in `01`, `04`; `12`; the design review section is the team's own |
| [documentation.md](documentation.md) | Comments, durable documentation, documentation checkpoint, decision records | Engineering Contract in `01`; `documentation-and-adrs` skill |
| [platform-and-release.md](platform-and-release.md) | CI quality gates, release readiness, rollout and rollback, observability, versioning | Git and verification and incident rules in `01`; `ci-cd-and-automation`, `shipping-and-launch`, `observability-and-instrumentation`, `git-workflow-and-versioning` skills |

## Terms used in every guideline

- **Templates**: the skeleton for each ticket document in [team/templates/](../team/templates/README.md). The guideline that governs a document decides its content.
- **Ticket folder**: `.tickets/<ticket-id>/` in the target repository root, where every ticket document lives under [handoffs.md](handoffs.md). "The ticket record" means this folder.
- **Technical direction**: `.tickets/DIRECTION.md`, agreed by the Director and the Distinguished Engineer. It guides scopes and plans across teams.
- **Approved scope**: the ticket's `SCOPE.md` with the Director's recorded approval. It bounds every plan, fix plan, and change.
- **Approved plan**: the plan the Distinguished Engineer signed off and the Director approved for the ticket, or, on the fix track, the `FIX_PLAN.md` the Engineering Manager approved. It is the contract for implementation.
- **Track**: the full track or the fix track, as [team/README.md](../team/README.md) defines them and `SCOPE.md` records.
- **Accepted finding**: a review or audit finding accepted for a fix by the findings approval gate in [code-review.md](code-review.md), the Engineering Manager, the Distinguished Engineer, or the Director.
- **Stop and ask**: stop the current step and escalate as your role file's `Escalation` section says. Product, user-facing, and scope questions always end with the Director, through the Chief of Staff.
- **Your role file**: the file in `team/` that started your session. Where a guideline and your role file disagree about what you may change, the role file's `Decision rights and limits` decide.
