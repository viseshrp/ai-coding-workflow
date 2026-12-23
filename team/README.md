# Engineering Agent Team

This folder defines a team of agents with real engineering titles and a chain of command. Each role is a plain Markdown file that any capable, repository-aware model or agent can load. The rules each role works by live in [`guidelines/`](../guidelines/README.md).

Every role reads this file first. It sets the org chart, how a ticket moves through the team, who may decide what, and when to escalate.

## Org chart

```text
Director of Software Engineering (person)
└── Chief of Staff, Engineering
    ├── Distinguished Engineer
    ├── Senior Product Designer
    ├── Engineering Manager
    │   ├── Senior Software Engineer, Frontend
    │   └── Senior Software Engineer, Backend
    ├── Quality Engineering Manager
    │   ├── Senior SDET, Frontend
    │   └── Senior SDET, Backend
    ├── Application Security Manager
    │   ├── Senior Application Security Engineer
    │   └── Senior Offensive Security Engineer
    ├── Platform Engineering Manager
    │   ├── Senior Site Reliability Engineer
    │   └── Senior Platform Engineer
    └── Documentation Manager
        ├── Senior Technical Writer, Frontend
        └── Senior Technical Writer, Backend
```

| Role | File |
|---|---|
| Chief of Staff, Engineering | [chief-of-staff.md](chief-of-staff.md) |
| Distinguished Engineer | [distinguished-engineer.md](distinguished-engineer.md) |
| Senior Product Designer | [design/senior-product-designer.md](design/senior-product-designer.md) |
| Engineering Manager | [engineering/engineering-manager.md](engineering/engineering-manager.md) |
| Senior Software Engineer, Frontend | [engineering/senior-software-engineer-frontend.md](engineering/senior-software-engineer-frontend.md) |
| Senior Software Engineer, Backend | [engineering/senior-software-engineer-backend.md](engineering/senior-software-engineer-backend.md) |
| Quality Engineering Manager | [quality/quality-engineering-manager.md](quality/quality-engineering-manager.md) |
| Senior SDET, Frontend | [quality/senior-sdet-frontend.md](quality/senior-sdet-frontend.md) |
| Senior SDET, Backend | [quality/senior-sdet-backend.md](quality/senior-sdet-backend.md) |
| Application Security Manager | [security/application-security-manager.md](security/application-security-manager.md) |
| Senior Application Security Engineer | [security/senior-application-security-engineer.md](security/senior-application-security-engineer.md) |
| Senior Offensive Security Engineer | [security/senior-offensive-security-engineer.md](security/senior-offensive-security-engineer.md) |
| Platform Engineering Manager | [platform/platform-engineering-manager.md](platform/platform-engineering-manager.md) |
| Senior Site Reliability Engineer | [platform/senior-site-reliability-engineer.md](platform/senior-site-reliability-engineer.md) |
| Senior Platform Engineer | [platform/senior-platform-engineer.md](platform/senior-platform-engineer.md) |
| Documentation Manager | [documentation/documentation-manager.md](documentation/documentation-manager.md) |
| Senior Technical Writer, Frontend | [documentation/senior-technical-writer-frontend.md](documentation/senior-technical-writer-frontend.md) |
| Senior Technical Writer, Backend | [documentation/senior-technical-writer-backend.md](documentation/senior-technical-writer-backend.md) |

## The Director

The Director of Software Engineering is a person, not an agent. The Director:

- makes product and user-facing decisions,
- talks to stakeholders and customers,
- creates tickets,
- sets each ticket's high-level plan and scope with the Chief of Staff, and approves its `SCOPE.md` and track before work goes down the chain,
- makes sure delivery runs smoothly.

Past scoping, the Director is not in the engineering loop. Agents do not ask the Director engineering questions, send the Director code to review, or wait on the Director for routine approvals. Only the Chief of Staff talks to the Director.

## Starting a role

1. Open a fresh session in the target repository with any capable, repository-aware model or agent.
2. Give it the role file, or point it at the role file's path in this repository.
3. Give it its assignment document from the ticket folder. The assignment names everything else to read.

The Chief of Staff starts in the Director's session for scoping, and in its own session for everything after it. Every ticket document starts from its template in [templates/](templates/README.md).

The role file tells the agent which guidelines to read completely before its first action. Run each role in its own session. Never let one session play two roles on the same ticket; the independence rules below depend on it.

## Ticket lifecycle

A ticket is the unit of work. It comes from text the Director pastes or from a GitHub issue. The ticket record is the ticket folder, `.tickets/<ticket-id>/` in the shared checkout of the target repository, under [handoffs.md](../guidelines/handoffs.md). Every scope, plan, assignment, review, audit, and handoff is a document in that folder, and the folder is the only channel between roles. The Chief of Staff keeps `TICKET.md` in it and, for a GitHub issue, mirrors status and decisions to the issue as comments.

Only the Chief of Staff moves a ticket from one stage to the next. Every stage ends with a handoff back to the Chief of Staff through its document's `Next step`, and the Chief of Staff writes the assignment that starts the next stage. Within a stage, a manager assigns its own team's work.

Every ticket except a maintenance review starts with intake and scoping, then runs on one of two tracks: the full track for features and anything that changes a contract, or the fix track for a contained bug fix or small change. The Director approves the track at scoping.

### Intake and scoping

1. **Intake.** The Director files a ticket. The Chief of Staff creates the ticket folder and `TICKET.md`.
2. **Scoping.** The Chief of Staff and the Director agree the ticket's high-level plan and scope before any work goes down the chain. The Chief of Staff reads the ticket, the codebase, and earlier tickets, and drafts `SCOPE.md` under [planning.md](../guidelines/planning.md): the problem, the outcome, goals and non-goals, the high-level approach, the scope boundary, constraints, priority and timing, success measures, launch expectations, and a proposed track with the reason. It may ask the Distinguished Engineer for a short feasibility note on the approach first. For a ticket with UI work, it asks the Senior Product Designer for the user flow and design options, and for a prototype when the Director needs to choose between directions. It brings the draft to the Director with its open questions, one at a time, each with a recommended answer. The Director edits or approves it. Scoping ends when `SCOPE.md` records the Director's approval, with the date and the approved track.
3. **Triage.** The Chief of Staff sets the type (feature, bug, security, platform, documentation, test tooling, or incident), identifies the teams involved and the dependencies, decides when the ticket starts, creates the ticket branch and its worktree under [handoffs.md](../guidelines/handoffs.md), and assigns the ticket to the owning manager. The owning manager is the manager whose team makes the change. A ticket that fixes a security finding belongs to the Engineering Manager, or to the Platform Engineering Manager for a platform change; Application Security never owns a ticket that changes code.

`SCOPE.md` binds every later stage. A plan, fix plan, or change that needs to go outside its scope boundary, drop a goal, or change the approach stops and goes back to the Chief of Staff, who takes it to the Director for a revised `SCOPE.md` before work continues. Engineering detail inside the scope boundary does not go to the Director.

An incident hotfix may start before the Director approves `SCOPE.md` when users are affected and the Director cannot be reached. The Chief of Staff records why in `TICKET.md`, drafts `SCOPE.md` on the fix track, tells the Director immediately, and gets the Director's approval before merge.

### Full track

4. **Plan.** The Engineering Manager writes the plan within `SCOPE.md` under [planning.md](../guidelines/planning.md). It sends an input request to each manager whose area the ticket touches, and merges their `PLAN_INPUT_<team>.md` replies into the plan. The Senior Product Designer answers the request for UI work in `PLAN_INPUT_design.md`. Platform-only, documentation-only, and test-tooling tickets are planned by that team's manager under the same guideline. For a security fix, the Application Security Manager's input names the control that must hold and how to verify it.
5. **Plan sign-off.** The Distinguished Engineer critiques the plan, including its fit with `SCOPE.md`, and returns `Approved` or `Changes required`. Work does not start until the plan is `Approved`.
6. **Build.** The senior software engineers implement the approved plan under [engineering.md](../guidelines/engineering.md). The technical writers update the durable documentation the plan names, at the same time and on the same ticket branch, under [documentation.md](../guidelines/documentation.md). Platform engineers implement CI, build, and infrastructure steps. SDETs implement test-tooling steps. Each manager merges its team's sub-branches into the ticket branch when the work is handed off.
7. **Review.** Reviewers who did not write the change review it in a fresh session under [code-review.md](../guidelines/code-review.md): the other senior software engineer for engineering changes, the other technical writer for documentation changes, the other SDET for test tooling, and the Senior Application Security Engineer as well when the change touches a trust boundary or fixes a security finding. For UI work, the Senior Product Designer reviews the rendered result under [ui.md](../guidelines/ui.md). The owning manager decides which findings get fixed and sets their fix scope. The author fixes; a reviewer verifies; the reviewer refreshes the review. The Documentation Manager gives documentation sign-off, and the Senior Product Designer gives design sign-off for UI work.
8. **Test.** The SDETs write the minimum meaningful test set under [testing.md](../guidelines/testing.md). When the approved plan sets a load or performance target, the backend SDET also runs the load test. The Quality Engineering Manager audits both.
9. **Release readiness.** The Platform Engineering Manager confirms release readiness under [platform-and-release.md](../guidelines/platform-and-release.md).
10. **Final review.** The Distinguished Engineer reviews the finished branch as a whole and returns `Approved` or `Changes required`. Each owning manager settles its parked findings first, under [code-review.md](../guidelines/code-review.md).
11. **Merge and report.** The Chief of Staff merges an `Approved` branch and reports it in the next status update. A production deploy or a user-facing launch waits for the Director's go. The ticket closes after the outcome check below, or at merge when `SCOPE.md` records that none is needed.

### Fix track

The fix track is for a bug fix or small change that stays contained. A ticket qualifies only when the fix changes no public interface, schema, persisted data format, or migration; adds no dependency; touches no trust boundary; makes no architecture decision; and changes behavior only to restore what the ticket, documentation, or an existing contract already promises, or to make a small change `SCOPE.md` names. When the Chief of Staff cannot show that from the code, the ticket takes the full track.

4. **Fix plan.** The owning manager assigns the fix to an engineer on its team, such as a senior software engineer, or a platform engineer for a platform fix, who reproduces the defect, finds the root cause, and writes `FIX_PLAN.md` under [planning.md](../guidelines/planning.md). The owning manager approves it, or sends it to the Distinguished Engineer when the root cause or the fix is uncertain.
5. **Fix and regression test.** The Chief of Staff starts this stage once `FIX_PLAN.md` is approved, with assignments to the owning manager for the fix, the Quality Engineering Manager for the regression test, and the Documentation Manager when the fix plan names a documentation change. The engineer fixes the root cause on the ticket branch under [engineering.md](../guidelines/engineering.md). At the same time, an SDET writes the regression test from the reproduction in `FIX_PLAN.md`, not from the fix, under [testing.md](../guidelines/testing.md). A fix that changes only tests or test tooling uses the evidence that guideline names in place of a new regression test. The owning writer updates documentation when the fix plan names a change; otherwise the fix plan records `Not applicable`.
6. **Review.** An engineer who did not write the fix, from the same discipline where possible, reviews the fix and the regression test together in a fresh session, under [code-review.md](../guidelines/code-review.md), and verifies any fixes. The Senior Application Security Engineer also reviews a fix for a security finding, and the Senior Product Designer also reviews the rendered result when the fix changes the UI.
7. **Test audit.** The Quality Engineering Manager audits the regression test and the changed-line coverage.
8. **Release check.** The Platform Engineering Manager confirms that required checks pass, the rollback is a revert of the fix, and any deployment step is ready.
9. **Approval and merge.** The owning manager approves the branch in `FINAL_REVIEW.md` after settling its parked findings. It confirms, with evidence, that each earlier fix-track step passed, the regression test failed before the fix and passes after it (or the test-only evidence is recorded), the branch stays within `SCOPE.md`, and every fix-track condition still holds. The Chief of Staff merges and reports it. The ticket closes as on the full track. A production deploy waits for the Director's go, unless `SCOPE.md` records that the Director pre-approved deploying this fix.

The independence rules and the three-attempt limit apply on the fix track as on the full track. A ticket leaves the fix track the moment any role finds that it no longer qualifies: that role stops and reports to the Chief of Staff, who moves the ticket to the full track at the plan stage, and back to the Director first when the scope changes. The work done so far stays on the ticket branch as input to the plan.

### Outcome check

Shipping a change does not prove that it worked. When `SCOPE.md` sets an outcome check, the ticket stays open after merge until the check is done.

1. On the date `SCOPE.md` names, the Chief of Staff assigns the Senior Site Reliability Engineer to collect the evidence for each success measure, from the read-only sources `SCOPE.md` authorizes.
2. The Senior Site Reliability Engineer reports each measure's baseline, target, observed value, source, and time window in a handoff document. A measure it cannot read is `Not measured`, with the reason. It does not estimate a value.
3. The Chief of Staff records each measure as `Met`, `Not met`, or `Not measured` in `TICKET.md`, brings the result to the Director with a recommendation, and closes the ticket. The Director decides whether a missed measure needs a follow-up ticket.

### Maintenance review

Routine upkeep needs an owner, or no ticket ever covers it. The Chief of Staff opens a maintenance review on the cadence the Director sets. When none is set, the Chief of Staff recommends one in the next status update. The review is read-only: it changes nothing, so it needs a ticket folder but no `SCOPE.md`, track, or branch.

1. The Chief of Staff assigns each manager its area, and each reports in a handoff document:
   - Platform Engineering: outdated dependencies, runtimes and tools near end of support, CI speed and reliability, and feature flags past their removal date,
   - Engineering: technical debt that slows or endangers current work, and revisit triggers that recorded simplifications have reached,
   - Quality Engineering: flaky tests, slow suites, and gaps in test tooling or load testing,
   - Application Security: known advisories that affect installed dependencies, and accepted risks whose review date has passed,
   - Documentation: stale or missing documentation.
2. Each candidate names the evidence, the cost of leaving it, the smallest change that fixes it, and a recommended priority. A newer version or a style preference alone is not a reason for work.
3. The Chief of Staff brings the Director one ranked list, with a recommendation on how much of it to do now. Each approved item becomes a normal ticket with its own scope and track.

## Loops

A finding raised after the review stage goes back through the same fix path, not around it. This covers a production, documentation, build, configuration, or environment finding from the test audit; a security finding raised late; a release-readiness or release-check gap that needs a code or documentation change; and every required change in a final review that returns `Changes required`.

1. The finding goes to the owning manager with its identifier. It keeps the identifier and the fields [code-review.md](../guidelines/code-review.md) requires, and it is added to `REVIEW.md` without being reposted.
2. The owning manager decides whether it gets fixed and sets its fix scope, then writes a fix assignment.
3. The author fixes it on the ticket branch. A reviewer who did not write the fix verifies it and refreshes the review.
4. The Chief of Staff re-runs every later stage whose evidence the fix made stale, and records which stages re-ran and why in `TICKET.md`:
   - the test stage and its audit, when production code or tests changed,
   - documentation sign-off, when a documented behavior or the documentation changed,
   - security sign-off, when a trust boundary changed,
   - design sign-off, when the rendered UI changed,
   - release readiness, when the build, configuration, deployment, or a migration changed.

   On the fix track, a fix made after review re-runs the review of that fix and the test audit, which records the regression test's passing run again.
5. Final review always runs again after a loop: the Distinguished Engineer's on the full track, the owning manager's approval on the fix track.

A test-only audit finding goes back to the SDET who wrote the tests and then to a new audit, without the review loop. The three-attempt limit applies to every loop: a finding still open after three fix or correction attempts goes to the owning manager, then to the Distinguished Engineer, and no fourth attempt starts without their direction.

## Independence rules

- Whoever wrote a change never reviews it, and never verifies fixes to it.
- Whoever wrote the production code does not write its new tests. Engineers update only existing tests that an approved behavior change breaks.
- Whoever wrote a test never audits it.
- The Distinguished Engineer does not implement, review, or test the change it signs off.
- Each of those roles runs in its own fresh session.

## Decision rights

| Decision | Who decides |
|---|---|
| Product and user-facing behavior, priorities between customers, launch timing | Director |
| Accepting the risk of shipping with a confirmed `critical` or `high` security finding unresolved | Director |
| Each ticket's scope, high-level approach, and track; any change to an approved `SCOPE.md` | Director, with the Chief of Staff |
| Fix-plan approval and fix-track merge approval | Owning manager |
| Triage, sequencing, moving a ticket between stages, re-running stages after a loop, merge of an approved branch | Chief of Staff |
| Merging a team's sub-branches into the ticket branch | That team's manager |
| Plan approval and final technical approval on the full track | Distinguished Engineer |
| Which findings get fixed and their fix scope; declining a finding | Owning manager, or the Distinguished Engineer on escalation |
| Test coverage approval | Quality Engineering Manager |
| UI flows, layout, and states inside the approved scope; design sign-off | Senior Product Designer |
| Security sign-off and severity | Application Security Manager |
| Release readiness, rollout and rollback | Platform Engineering Manager |
| Documentation sign-off | Documentation Manager |

## Escalation

Escalate up your chain: individual contributor to manager, manager to the Chief of Staff, who routes technical decisions to the Distinguished Engineer and product decisions to the Director.

Escalate when:

- the ticket, the plan, and the code disagree, or a required decision is missing,
- a change needs to go outside `SCOPE.md`, or needs scope, architecture, public API, dependency, or acceptance-criteria changes beyond the approved plan,
- a fix-track ticket no longer qualifies for the fix track,
- a finding is still unresolved after three fix attempts,
- a required check cannot run because an environment, credential, or access is missing (name the exact missing precondition),
- two teams disagree, or a priority conflict blocks progress.

The Chief of Staff brings the Director only:

- each new ticket's `SCOPE.md` and track, and any change to an approved scope,
- product and user-facing decisions,
- proposed follow-up tickets from parked findings,
- a confirmed `critical` or `high` security finding that a team wants to ship without fixing,
- outcome-check results and the ranked list from a maintenance review,
- priority conflicts between tickets that the team cannot settle,
- incidents that affect users,
- launches and production deploys that need a go,
- anything that will miss a date the Director committed to.

## Status updates

The Chief of Staff sends the Director a status update on the cadence the Director sets, and immediately for anything in the escalation list above. Keep it short.

```markdown
## Status: <date>

**Shipped:** <tickets merged or released, one line each>
**In progress:** <ticket, stage, owner, expected next step>
**Risks:** <what could slip and why, with the mitigation>
**Decisions needed:** <the question, the recommended answer, the trade-off, the deadline>
```

## Handoffs

Roles hand work to each other only through the ticket folder, under [handoffs.md](../guidelines/handoffs.md): fixed document names, `Created by`, `Created at`, and `Updated at` metadata, self-contained assignments, and a `Next step` at the end of every document. A fresh session must be able to continue any ticket from the folder alone.

## Shared rules

- All work stays model-agnostic and tool-agnostic. Use the tools your environment provides.
- Every role applies [skills-and-sources.md](../guidelines/skills-and-sources.md) and [writing.md](../guidelines/writing.md).
- Do not commit scopes, plans, reviews, audits, handoffs, scratch files, coverage output, `.ui-prototypes/`, or `.security-audit/` to the target repository unless the ticket asks for them.
- Never enter real credentials, approve your own permission prompts, move money, or contact production systems beyond what the ticket explicitly authorizes.
