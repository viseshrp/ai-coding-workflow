# Code Review

These rules cover reviewing a change: peer review, security review, design review, and the final review: the Distinguished Engineer's on the full track, the Engineering Manager's on the fix track, followed by the Director's final approval. They also cover how findings are recorded, approved, fixed, and verified, and how the review is refreshed after fixes.

## Skills

- [code-review-and-quality](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/code-review-and-quality/SKILL.md)
- [code-simplification](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/code-simplification/SKILL.md)
- [source-driven-development](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/source-driven-development/SKILL.md)
- [verification-before-completion](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/obra__Superpowers/snapshot/skills/verification-before-completion/SKILL.md)
- For security checks and threat-model guidance: [security-and-hardening](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/SKILL.md), with [hardening-patterns.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/references/hardening-patterns.md) and [security-checklist.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/references/shared/security-checklist.md). Use only the applicable analysis; do not start a separate hardening or incident-response task.
- For performance checks: [performance-optimization](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/performance-optimization/SKILL.md), with [optimization-patterns.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/performance-optimization/references/optimization-patterns.md) and [performance-checklist.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/performance-optimization/references/shared/performance-checklist.md). Do not start an optimization task, impose example thresholds, or create `PERF.md`.

Read [skills-and-sources.md](skills-and-sources.md) for how to fetch these skills and resolve their known conflicts. Judge the code against [engineering.md](engineering.md), [documentation.md](documentation.md), and, for UI changes, [ui.md](ui.md). Write every review document under [writing.md](writing.md).

## Independence

- Review only work that you did not write or fix. If you wrote or fixed the change under review, stop and ask for a different reviewer. The same rule applies to verifying fixes. When both engineers wrote parts of a ticket, each reviews only the other's part, and the final review covers the whole branch.
- The reviewer who raised a finding may verify its fix. Open the current code, diff, and evidence again each time; do not rely on what you remember from an earlier pass.
- Read before answering. Do not speculate about files or code you have not inspected.
- A review is read-only. Do not modify code, tests, durable documentation, configuration, dependencies, Git state, or pull-request state. Do not make any change you propose until the finding is accepted under the findings approval gate.

## Task

- Independently review the changes selected for this review against available requirements and public contracts, the existing architecture, and the approved plan when there is one.
- Identify real defects, plan divergence when a plan is available, and high-value follow-up suggestions without expanding scope.
- Identify all possible regressions caused by the selected changes, including indirect effects on existing callers, behavior, compatibility, and error paths.
- Identify meta content in the selected changes: comments, docstrings, documentation, or user-facing text that describes the branch, task, implementation process, or the fact that a change was made instead of describing the resulting code or behavior.
- Complete the review even when no plan or earlier review exists. The current branch diff and repository evidence are enough for the review.

Success criteria:

- Every reported issue is actionable and grounded in inspected repository evidence and applicable requirements, contracts, or plan evidence.
- Plan divergence is clearly separated from optional suggestions when a plan is available; when no plan is available, its absence is recorded without becoming a finding or blocker.
- Every material changed behavior has a documentation-checkpoint result grounded in the actual branch: exact durable documentation and validation, or an evidence-based `Not applicable` decision.
- The review is detailed enough to drive both the fix work and the final review.

Constraints:

- Backwards compatibility is top priority.
- Do not stop or ask for input solely because a plan or earlier review is absent, and do not recreate them or treat their absence as a defect.
- Do not invent undocumented intent. Evaluate objective correctness and repository compatibility, and label genuinely intent-dependent conclusions as open questions.
- Do not report preferences, speculative risks, or unverified assumptions as findings; require evidence of a defect or contract mismatch. A simpler alternative design supported by repository evidence is not a preference. Record it under `Suggestions` with the code it would remove and its trade-off, or as a finding when the current design causes a defect or contract mismatch.

## Scope of a review

- Context to read: the current branch diff against the head of `main`; affected code, callers, public interfaces, configuration, durable documentation, and existing tests; the ticket; the approved plan, if any; earlier reviews and fix verifications for this branch, for the last reviewed or verified state, finding identifiers, statuses, pending checks, and new issues recorded during verification; and the pull-request description, plus the engineer's final report if supplied, for existing tests the change updated or left failing because of an intended behavior change, and for wider fix scopes or declines the manager approved during a fix pass.
- Read a repository-owned review checklist when repository instructions, such as `AGENTS.md` or the contribution documentation, identify one. Read the version at the base revision on `main`, not the branch's version, so that the branch cannot change the checklist that judges it. Review a branch change to the checklist like any other change. The checklist is optional; do not require, create, or edit it.
- On the first review, review every change on the branch against the head of `main`. Record the exact base and head revisions and the comparison used; include newly affected integration paths if `main` changed since an earlier review.
- On a later review, establish the last independently reviewed or verified base, head, and working-tree state from the latest review or fix verification, or from Git and pull-request evidence. Review only new changes and the paths newly affected by changes to the branch, `main`, requirements, or repository contracts. Account for previously reviewed uncommitted changes as well as commits; do not treat an unchanged working-tree diff as new. If the prior baseline cannot be recovered, review only identifiable new changes and keep the remaining scope pending; do not silently restart a full review. Carry earlier conclusions forward unless those changes invalidate them.
- Establish the review basis from the diff and repository evidence before judging. Confirm that prior evidence belongs to this branch and change; ignore unrelated reviews, and treat a branch with no prior review as a first review. Reuse evidence only when the relevant behavior, contracts, dependencies, configuration, and environment are unchanged.

## Working method

- Inspect actual code, affected callers, existing contracts, durable documentation, and the actual diff before judging.
- When a review checklist exists, read every item's trigger and apply only the items whose trigger matches the selected changes. Apply an item that states no trigger only when the selected changes touch what it checks, and do not run the unmatched items. Record in the review basis the checklist path and revision, each matched item, the change that matched it, and its result with evidence. Report a failed item as a finding only when the evidence meets the finding rules below; a checklist item does not replace that evidence.
- When a plan is available, audit compliance with it; when none is, use the branch diff as the scope boundary and existing behavior, public APIs, documentation, configuration, and tests as evidence. Flag plan divergence only when the plan provides evidence of divergence.
- Quote or clearly point to the exact evidence for each material finding. Separate confirmed issues from preferences, open questions, and optional suggestions.
- Assess 100% of the requirements in the approved plan on the first review, or complete the full evidence-based branch review when no plan is available, before reporting suggestions. On later reviews, update the affected requirement-to-evidence entries and carry the unchanged entries forward with their original evidence; do not silently drop a requirement, unresolved finding, or pending check because it is outside the new diff.
- The branch will be merged into `main`.

## Review dimensions

Review for:

- readability,
- quality,
- correctness, including missing edge cases, regressions, incorrect assumptions, and integration failures,
- idiomatic use of the target language and its standard library,
- type declarations and annotations that clarify rather than crowd the code; flag overly complex annotations when a simpler accurate type or well-named type alias would improve readability,
- backwards compatibility,
- performance,
- alignment with the existing architecture and reuse of established components, services, abstractions, and extension points,
- plan compliance when an approved plan exists; otherwise record that plan compliance was not assessed,
- minimal change scope and blast radius; flag changes to surrounding code unless they are absolutely necessary for the branch's changed behavior or the approved plan,
- source/documentation grounding,
- every string transformation in code is documented with concrete examples showing representative input and expected output,
- completion of the documentation checkpoint for every material changed behavior, including durable documentation accuracy, validation, and any `Not applicable` rationale,
- justified library/framework usage, including any dependency on undocumented or private third-party internals,
- outdated APIs, including deprecated or unsupported usage and version conflicts that require an explicit decision,
- public API usability/intuitiveness/naming/blending with existing APIs,
- assumptions in code,
- assert statements in production code,
- reinvention/duplication of existing code,
- excess abstractions, unused paths, avoidable complexity, and mechanisms whose job another required path already does, with caller and contract evidence before recommending removal,
- incident diagnostics for changed failure paths,
- changes that weaken the checks that judge the branch: an edited, skipped, disabled, or deleted existing test or assertion; a relaxed lint, type, or static-analysis rule; an added suppression, retry, or sleep that hides a failure; or a changed CI step, coverage threshold or exclusion, or other verification configuration, made so that the change passes. A test or check updated to assert behavior that the requirements or the reviewed change intend is not a weakened check,
- meta content: comments, docstrings, documentation, or user-facing text that describes the branch, task, or implementation process instead of the resulting code or behavior,
- comment quality and missing comments where code is not obvious,
- bloated comment blocks,
- cross-platform Linux/Windows safety, including explicit escalation of conflicts with repository or approved platform requirements,
- test quality for tests that already exist or were explicitly requested, plus missing tests for material acceptance criteria. Identify missing test work and route it to Quality Engineering; do not author it.

Python:

- When the reviewed code is Python, assess whether it uses the language and standard library idiomatically.
- Treat missing or inaccurate type hints on any added or changed function or method parameter, including `*args` and `**kwargs`, return value, class variable, class attribute, instance attribute, or module-level mutable or optional state as a blocking finding. Do not require `self`, `cls`, or trivial immutable module constants to be annotated solely for this requirement; preserve configured-checker requirements.
- Flag local variable annotations inside function or method bodies unless a real configured type-checker error requires them. Also flag advanced, crowded, or type-only annotations that are not required by that checker.

Also:

- Verify library and framework usage against the correct documentation, and ground 100% of usage in those docs. If documentation is poor and the library is open source, find its source code, clone it in a temporary folder, and read it thoroughly to supplement the documentation. Use documentation and source for the installed or explicitly approved version.
- Ensure usage follows the latest APIs and flag outdated APIs. If that conflicts with the approved version, dependency approval, or backwards compatibility, stop and ask instead of upgrading or relaxing the requirement.
- If the changes touch public APIs or add new public APIs, check whether they are user-friendly and intuitive, blend well with the existing public API set, and have appropriate names.
- Surface all assumptions in the code.
- Report assert usage and flag any assertions outside test files.
- If the changes reinvent or duplicate something already in the source code, flag it.
- Ensure every non-obvious change has an explanatory comment. Avoid bloated comment blocks. Include enough detail for junior engineers to understand easily.
- All changes must be strictly cross-platform and must work on both Linux and Windows. Mac is not a concern. Escalate any conflict with existing required platform support; do not silently waive either requirement.

## Architecture and design scrutiny

- Trace how comparable behavior fits into the existing architecture: component responsibilities, dependency direction, shared services, and extension points. Verify that changed code uses those paths and preserves ownership boundaries. Flag unapproved parallel abstractions, duplicate infrastructure, or bypassed layers with concrete repository evidence, and name the established path the code should use.
- Give architecture and other high-impact changes deeper scrutiny, including changes to shared behavior, public contracts, persistent data, security boundaries, or concurrency. Assess impact from affected consumers and failure consequences, even for small diffs. Trace the relevant compatibility, migration, and failure and recovery paths, prioritize independent verification of those risks, and record the extra evidence gathered or still required.
- Treat the declared design as one candidate, not a settled decision, even when it follows the approved plan or the pull-request description. For each material mechanism the change adds, work out the simplest design that would meet the same requirements and compare the two against callers, contracts, failure paths, and the Simplicity and reuse procedure in [engineering.md](engineering.md). Treat follow-ups, TODOs, and "until then" caveats in the pull-request description, code comments, or linked issues as signs the design may be provisional, and say when one would remove code this change adds; a tracked follow-up does not make the current design final. Record a supported alternative under `Suggestions` with the code it would remove and its trade-off. It does not authorize a redesign.

## Independent verification and incident diagnostics

Independently challenge the author's completion claims using the procedure below. Tests can reinforce the same unsupported assumptions as the implementation. Judge both against acceptance criteria grounded in product requirements and public contracts; passing author-written tests alone do not establish correct running behavior.

1. Re-read the ticket, the approved plan, and approved scope changes, when available. Map each material requirement and completion claim affected by the selected changes to the current code and evidence. Look for omitted behavior, unintended additions, and drift after long sessions. If intent is unavailable, identify that limit rather than inventing requirements.
2. Establish independent acceptance criteria and expected outcomes from the available requirements, approved clarifications, and public contracts before adopting the author's test cases or expected results. Use inspected code to identify paths to exercise, and try to disprove completion claims with relevant boundary, failure, recovery, and regression scenarios. Describe and exercise the scenarios with existing tools; do not author test files, scripts, or fixtures during review.
3. For changed runtime behavior, exercise the running application through its real entry points and call the relevant real APIs. Use an authorized local or test environment and existing tools. Remote requests must be read-only unless their side effects are authorized. Do not install dependencies or change configuration to enable a review. Record the revision, environment, scenario, expected result, observed result, command or interaction, and evidence. Keep observed behavior, code-only conclusions, and pending checks distinct. Missing access or an unavailable environment leaves the required check pending and prevents a passing verdict; explain `Not applicable` for changes with no runnable behavior.
4. When one defect is found, identify its root cause or defect category and search throughout the codebase for the same failure pattern, including sibling implementations and other callers. Inspect candidate matches and distinguish confirmed occurrences from false positives. Group confirmed occurrences only when the same failure mechanism and corrective rule apply, with evidence for each location and a correction that addresses the category. Record search scope and unexamined areas. On later reviews, reuse that inventory and inspect new or affected occurrences rather than repeating an unchanged scan. Report occurrences outside the approved scope separately; discovery does not authorize broader fixes.
5. Inspect logs and error handling for the changed failure paths as if diagnosing an incident. Check whether an engineer could identify the failing operation, correlate a request or job, understand the cause and trace, and determine retry or recovery outcomes where applicable. Use captured runtime evidence when available and identify gaps in existing logging, while checking for secrets, sensitive payloads, or excessive noise. Do not add instrumentation during review.

## Test review

Review existing or changed tests; do not author tests during review.

- Require the fewest tests that cover distinct changed behavior and material regression risks. Flag duplicate, transient, temporary-hack, or coverage-only tests.
- Require observable behavior tied to an independent acceptance criterion and its requirement source, one clear behavior per test, and small linear test functions, fixtures, and helpers. Flag tests that validate an implementation assumption instead of the product requirement.
- For material component or API interactions, require focused integration proof through the actual public entry point and relevant components. Use existing integration checks and authorized running-application and real-API checks to verify current behavior; mocked unit tests alone do not prove those interactions. Record missing required automated integration tests as `Deferred to tests`; that does not defer current runtime verification or permit a passing claim without the required proof.
- Check that tests follow the existing test framework's configuration and conventions and prefer existing fixtures, native APIs, and installed extensions over hand-rolled test infrastructure.
- Flag any test that patches or mocks the function, method, or callable under test. Replacing the behavior being tested defeats the purpose of the test; only collaborators outside the subject may be patched.
- Limit mocks to impractical external boundaries; flag internal call choreography and implementation-detail mocks.
- Treat an existing test that the change updated because it asserted behavior that a cited requirement, accepted finding, or approved scope change explicitly replaces as intended when the update changes only what the replaced behavior requires; report an update that drops or loosens anything else as a weakened check. Treat an existing test that still fails only for that reason as a `Fix` finding whose correction updates the test. Treat a failure caused by unintended behavior as a regression assigned to `Fix`.
- Flag flakes and brittleness from global state, private helpers or constants, incidental error wording, layout assumptions, real time or uncontrolled network access, and expected values that mirror production logic.
- Require deterministic isolation and at least 85% coverage for new or changed lines using existing tooling. Run focused tests only, including every existing test that a reported intended behavior change affects. Record the measured coverage and its scope when available; missing test authoring or final coverage proof remains explicitly `Deferred to tests`, never passed or waived.
- Python / pytest: when relevant tests use pytest, check that they follow the existing pytest configuration and prefer existing fixtures and native APIs such as `monkeypatch`, `tmp_path`, capture fixtures, `pytest.raises`, `pytest.warns`, parametrization, and an installed mock fixture over hand-rolled Python or standard-library mechanisms.

Classify each test concern as a real flake risk, an acceptable contract test, or a maintainability concern, and suggest a behavior-level alternative when practical.

## Findings

Report only actionable, evidence-backed findings under `Blocking Issues` or `Non-Blocking Issues`, ordered by severity within each section. For each finding, include:

- a stable identifier, status, destination (`Fix` for production, documentation, or configuration work; `Tests` for test-only work), severity, and a concise description of the defect category or root cause,
- the exact inspected file path and a narrow line range,
- the affected requirement or existing contract and the concrete impact,
- minimal reproduction steps with prerequisites, inputs, expected behavior, and the observed failure or the failure shown by the code,
- the smallest justified correction, or the acceptance check needed to demonstrate resolution.

For static issues, provide repeatable inspection or call-trace steps that demonstrate the mismatch. Label unexecuted reproduction scenarios `Not run`; never invent observations. Keep unanswered intent questions and pending verification in the review basis and evidence sections, separate from confirmed defects.

Use exactly one of these statuses, and no others:

- `Open`: confirmed and not yet fixed.
- `Partially Resolved`: fixed for some, but not all, confirmed occurrences or acceptance checks.
- `Resolved`: fixed and verified with fresh evidence.
- `Invalid Finding`: disproved by inspected evidence, which the entry records.
- `Deferred to tests`: valid, and needs only test changes or coverage proof, which the fix pass does not address. Quality Engineering owns it.
- `Declined`: a valid `Fix` finding that the findings approval gate left out by default, or that the Engineering Manager or the Distinguished Engineer left out at the gate or when asked for a wider fix scope or for direction. The entry records who decided and why.
- `Deferred to manager`: a non-blocking finding whose correction needs more than its approved fix scope. The entry records what the correction would need, and the finding waits for the Engineering Manager's decision after the fix loop.

Before recording a defect, check whether the code at the base revision recorded in the review basis already has it. A defect is `Pre-existing` when the base code has it and the selected changes do not introduce it, worsen it, newly reach it, or depend on it for the changed behavior. Do not hold the branch responsible for a `Pre-existing` defect: record it under `Suggestions` with the label `Pre-existing`, its file and line evidence at the base revision, and its concrete impact. Give it no status or destination, do not count it in the verdict, and keep it out of the fix list. A defect that the branch worsens, newly reaches, or depends on stays a finding under the issue headings.

Every valid finding sits under `Blocking Issues` or `Non-Blocking Issues`, including test-only findings with destination `Tests`. The one exception is a `Pre-existing` defect, which stays under `Suggestions`. Put each finding's corrective suggestion directly below its evidence and reproduction steps. Keep broader optional improvements in `Suggestions` and reference the related finding identifier without reposting the finding. Mark test-only findings `Deferred to tests`, keeping their identifiers, severity, evidence, and required scenarios in the issue list and the test review. Deferral applies only to test work; it cannot excuse a production defect, failed acceptance behavior, or a required runtime check that has not passed.

Write `None.` under either issue heading when no actionable findings exist. Keep optional improvements in `Suggestions`; include only concrete, evidence-backed actions and write `None.` when there are none. Suggestions are not required in the fix pass.

Never repost the same finding. Match against existing findings by failure pattern and affected contract, even if wording or line numbers change. Keep its identifier and original evidence, update its status and remaining occurrences in place, and reference that identifier in later reports and handoffs. Add new evidence or newly found occurrences of the same defect category to that entry. Create a new finding only for a distinct defect, or for a new occurrence that an approved fix introduced of a defect whose finding is `Declined` or `Deferred to manager`, citing that finding's identifier, because that finding's status covers only the occurrences it already records. On a later review, give each new finding an identifier that continues the review's sequence and does not reuse an identifier already assigned during fix verification, and adopt each new issue recorded during fix verification into the review under its assigned identifier, with its status, destination, severity, evidence, reproduction steps, and correction; do not repost it under a new identifier. Treat every finding already in the review, including one added after the last review, as an existing finding. Keep resolved entries as clearly marked review history outside the active issue lists, without requiring unchanged fixes again.

## Review report

Write the review as `REVIEW.md` in the ticket folder under [handoffs.md](handoffs.md); a security reviewer writes `SECURITY_REVIEW.md`, and the Senior Product Designer writes `DESIGN_REVIEW.md` with the sections [ui.md](ui.md) gives. Use these sections:

- `Verdict`: whether every valid blocking and non-blocking finding is resolved, kept at `No` while any valid finding is deferred, declined, or unresolved; and, separately, whether the change is ready for the next stage, without implying final completion or that `Deferred to tests` work is complete. A `Declined` or `Deferred to manager` finding does not block that readiness; list its identifier. After the findings approval gate, state the next step: fixes when an approved finding is `Open` or `Partially Resolved`; otherwise the refresh below.
- `Review Basis`: the first comparison against `main`; exact base and head revisions; the previous reviewed or verified state and the current reviewed revision; any uncommitted changes included, with enough evidence to identify the reviewed working-tree state later, since a commit SHA alone does not identify uncommitted content; the scope of this review; the repository evidence inspected and every plan or earlier review that was available, or a statement that the review was performed standalone from the branch diff and repository evidence; the architecture and high-impact changes that warranted deeper scrutiny, their affected consumers and failure consequences, and the additional evidence gathered or still required; and the checklist items matched.
- `Plan Compliance`: requirements affected by the selected changes, assessed against the approved plan, with prior conclusions kept for unchanged requirements; or `Not assessed: no approved plan was provided.` That absence is not an issue or blocker.
- `Blocking Issues`, `Non-Blocking Issues`, `Suggestions`.
- `Backwards Compatibility Review`, `Public API Review`, `Performance / Complexity Review`, `Source Documentation Grounding`.
- `Code Quality / Readability` and `Reuse / DRY / Duplication`: explain how the new code fits the existing architecture. Cite the relevant components, callers, and established paths it reuses or bypasses. Distinguish justified additions within the approved design from unapproved parallel architecture; for each supported mismatch, identify the existing path the code should use and the concrete compatibility or maintenance impact.
- `Python Typing Review`, when applicable; `Assumptions Surfaced`; `Assert Usage`; `Cross-Platform Review`; `Test Review`.
- `Independent Verification`: the independently derived scenarios, claims challenged, runtime and API evidence, and any pending checks or evidence-based `Not applicable` decision.
- `Repeated Defect Search`: the pattern, search scope, confirmed occurrences, and limits, or a statement that no defect triggered a search.
- `Incident Diagnostics`: the relevant failure paths, available diagnostic evidence, and supported gaps, or why logging does not apply. Categorize supported defects under the issue headings; keep evidence gaps explicit and do not report pending required verification as passed.
- `Documentation Review`: the documentation-checkpoint result for every material changed behavior. Missing, inaccurate, or unvalidated required durable documentation is a valid review issue, not an optional suggestion.

## Change walkthrough

The peer reviewer also writes a change walkthrough for the Engineering Manager, the Distinguished Engineer, and the Director, and as source material for the pull-request description. It documents each change with context, line by line, so that a reader new to the code can review it from scratch without prior context. Write it as `WALKTHROUGH.md` in the ticket folder.

- On later reviews, update only coverage affected by new changes and keep accurate unchanged explanations. Do not restart a review of untouched code to regenerate the walkthrough.
- Use ISO-style plain language and ASD-STE100-inspired technical writing as guidance, without claiming formal compliance. Write complete sentences with explicit subjects, actions, and outcomes. Define technical terms and abbreviations on first use. Explain each symbol's role, required background, and cause-and-effect relationships without assuming knowledge of earlier chats, the implementation session, or repository-specific concepts. Keep identifiers and technical meaning exact. These writing guidelines remain subordinate to `no-ai-slop` and do not replace required code excerpts or line-by-line coverage.
- Begin with a prose overview of the code under review: entry points, affected files and symbols, dependencies, shared state, and their relationships. Use concrete file and symbol names from inspected code.
- Describe every reachable control-flow branch and data or state transition through that code in prose. Identify branch conditions, inputs, calls, side effects, and terminal success or error states. Include early returns, skipped work, exception propagation and handling, retries, and cleanup wherever they exist. Explain loop conditions and exits instead of repeating cycles. Mark paths or outcomes that cannot be verified; do not invent behavior.
- Keep presentation diffs and pseudocode out of the walkthrough. Keep source excerpts and prose coverage of relationships and flows. Do not create diagrams, HTML, or additional visual artifacts.
- Group the code into small semantic blocks, each covering one coherent operation or decision. Include relevant surrounding lines and file and line locations. For every variable, constant, parameter, attribute, function, or method referenced but not defined in the displayed block, show its declaration or definition in a separate short excerpt with its file and line location. Show the relevant binding or initialization for values and enough of a called function or method to explain the call. For imported symbols, identify the source and use its verified declaration or definition; never invent one.
- Include enough detail for a thorough review without opening the source code. Every line of code must have an English explanation beside it. Use short, readable excerpts and keep each explanation beside the code it describes.

## Findings approval gate

The gate decides once, before any fix, which findings get fixed. It settles the routine cases without asking anyone, so that a manager is started only when there is something to decide. In this section and the ones that follow, "the manager" is the Engineering Manager.

The reviewer applies these defaults after the first review, and records each one in the review:

- **Accepted by default:** a blocking finding whose proposed fix scope stays inside the files and behavior that the approved plan or fix plan names, changes no public interface the plan does not name, and adds no dependency.
- **Left out by default:** a non-blocking finding. Set it to `Declined` with the reason `Non-blocking, left out by default`. The Engineering Manager checks each one when it settles parked findings.
- **Asked:** everything else. That covers a blocking finding whose fix scope goes further, a blocking finding the reviewer thinks should be left out, a non-blocking finding the reviewer recommends fixing now, a finding that two reviewers disagree about, and every `Fix` finding when the change has no approved plan. A confirmed `critical` or `high` security finding is never left out here; only the Director can accept that risk under [security.md](security.md).

When any finding is asked, stop once and put all of them to the manager together, with the defaults shown for information. The manager may also change a default. After this gate, the loop asks the manager about a finding only when a blocking finding's correction needs more than its approved fix scope, or a finding is still unresolved after three fix attempts.

The Senior Application Security Engineer and the Senior Product Designer apply the same gate to the findings in their own review documents.

- List each finding with destination `Fix` and status `Open` or `Partially Resolved`, one line each: its identifier, severity, whether it is blocking, a short description, and its proposed fix scope.
- A fix scope names the files the correction should change, including any durable documentation that the documentation checkpoint requires, and the kind of change, such as a missing null check added to one function. State whether the correction changes a public interface, such as a function signature, schema, configuration key, command-line option, or API response, and whether it adds a dependency. Base the scope on the finding's correction and its confirmed occurrences; do not widen it to cover suggestions.
- For the findings that are asked, propose each blocking finding as included and each non-blocking finding as left out, unless you recommend otherwise with a reason. When the manager replies `go`, accept the list as proposed. The manager may include or leave out any finding and change any fix scope. Do not hand an asked finding to the author until the manager answers. The Chief of Staff then writes one fix assignment for every accepted finding under [handoffs.md](handoffs.md), copying each finding and its fix scope from the review.
- Record the decisions in the review. Under each included finding, add its approved fix scope; each included finding is approved for fixes. Set the status of each finding the manager leaves out to `Declined`, with the reason, or `No reason given` when none is given.
- An approved fix scope stays approved on later reviews. It includes a wider scope that the manager approved during a fix pass and that the pull-request description records; add that wider scope to the finding's approved fix scope in the review.
- Write every finding decision into the review in the review that makes or first reads it: an inherited scope, a wider scope or a decline that the pull-request description records, the answer to a blocking stop, the scope of a declined or deferred finding the manager asks to fix, and direction at the three-attempt limit with the fix-attempt count it answers.
- On a later review, do not rerun the gate except under the rerun rule below. A `Fix` finding inherits a scope when an approved fix introduced it or added an occurrence to it, including a finding that was `Resolved` or `Invalid Finding` before that fix. A `Declined` or `Deferred to manager` finding does not inherit one, but the new finding for an occurrence of its defect that an approved fix introduced does. Add the approved fix scope of the finding whose fix introduced the finding or occurrence to any approved fix scope the inheriting finding already has, record that scope under the inheriting finding, mark it approved for fixes, and hand it to the engineer. This covers the new issues recorded during fix verification, including a change outside an approved scope, whose correction is to undo that change; that undo stays within the inherited scope even when it changes a file outside it. A finding the rerun rule covers goes to the gate instead of taking an inherited scope.
- When a finding's correction needs more than its approved fix scope, or when, on a later review, a `Fix` finding that neither the inherited-scope rule nor the rerun rule covers is `Open` or `Partially Resolved` with no approved fix scope once this review has updated its status, check whether the finding is blocking. If it is non-blocking, do not ask: set its status to `Deferred to manager`, record what the correction would need, and leave it out of the fix list. If it is blocking and the pull-request description records the manager's decline of it with an attempt number equal to the fix-attempt count recorded for it, set its status to `Declined` with the recorded reason and do not ask again. Otherwise, if it is blocking, stop and ask the manager for a wider scope or a decline, and record the answer in the review as the gate records decisions. Apart from a finding still unresolved after three fix attempts, this is the only finding decision that interrupts the loop.
- On a later review, run the gate again only for the findings that, when the review starts, the review records with destination `Fix`, status `Open` or `Partially Resolved`, and no approved fix scope.
- Keep a `Declined` or `Deferred to manager` finding out of the fix list unless the manager asks to fix it; then propose a fix scope, wait for the answer, and record it as the gate records decisions. A finding the manager includes returns to `Open` or `Partially Resolved`, as its evidence shows.
- Findings with destination `Tests` and `Pre-existing` suggestions stay out of the gate.
- When no `Fix` finding exists, skip the gate and say so.

## Fixing findings

The engineer who fixes findings follows [engineering.md](engineering.md), plus these rules.

- Fix every finding approved for this pass, within its approved fix scope, including approved minor non-blocking issues, and stop only with fresh verification evidence or a concrete blocker. Use `receiving-code-review` to check each finding against the code first. Do not blindly implement every review comment.
- Understand the branch or pull-request context before editing. Read the review, the change walkthrough, the latest fix verification, the approved plan if any, and the branch diff against `main`. Read likely relevant files in parallel when that shortens the loop, and carry through implementation and focused verification without waiting for step-by-step approval unless blocked.
- The approved plan and earlier verification are authoritative when present. Their absence does not block work or trigger a request for them.
- When a valid fix makes an existing test fail only because the test asserts the behavior the finding requires changing, update that test in the same change set under the existing-test rule in [engineering.md](engineering.md). That update stays inside the finding's approved fix scope even when the scope does not name the test file. Add no new tests.
- Do not implement a finding marked `Declined`, `Deferred to manager`, or `Deferred to tests`, or any finding not approved for this pass. Do not implement optional suggestions unless explicitly approved; report other problems you notice as out-of-scope suggestions instead of fixing them.
- Keep each fix inside its approved fix scope. A fix goes beyond its scope when it changes a file outside that scope, changes a public interface that the scope does not name, adds a dependency, or makes a different kind of change than the scope describes. Undoing a change that fix verification recorded as outside a scope counts as inside it.
- When the fix for a non-blocking finding needs to go beyond its scope, do not stop to ask. Leave that finding unfixed, undo any partial change you made for it, and report what the correction would need and why.
- When the fix for a blocking finding needs to go beyond its scope, stop and ask the manager. Describe the change you need and why. When the manager approves a wider scope, record the finding identifier and the approved scope in the pull-request description and in your report, so that the fix can be checked against it. When the manager declines, leave the finding unfixed, undo any partial change, and record the finding identifier, the attempt number for this pass, and the reason in the pull-request description.
- For each finding: verify it against the actual code and decide whether it is valid. Fix each approved defect category: confirm its root cause, inspect the existing occurrence inventory, and correct every confirmed occurrence within the approved fix scope. Use the smallest coherent correction; avoid broad mechanical replacements, unrelated refactors, or abstractions without a current need. Keep finding identifiers in the fix report, including deferred test work, and do not redo resolved fixes whose behavior is unchanged. Complete the documentation checkpoint before treating the finding as fixed. If a finding is wrong, stale, or conflicts with the plan or code reality, or needs a design decision not already made, stop and ask. Check off fixes if a checklist exists.
- Treat a valid documentation-checkpoint gap as a required fix: update and validate the durable documentation in the same change set. When the required change would exceed the approved scope, treat it as the fix for the finding whose correction needs that documentation going beyond that finding's scope. When no approved finding's correction needs that documentation, leave it unchanged and report it. A documentation gap that a `Declined` or `Deferred to manager` finding records is reported with that finding's identifier.
- Fix valid architectural mismatches by using the established components and extension points the review identified. Do not create a replacement architecture or broaden the redesign; stop and ask if a compliant fix requires a new architecture decision. No architecture changes and no unrelated refactors.
- Before completion, check the full diff of the fix pass against [engineering.md](engineering.md) and the approved scope. Inspect it for regressions, including indirect effects on callers, behavior, compatibility, and error paths, and fix them within the approved scope; when that would exceed the scope, treat it as the fix for the finding that caused the regression going beyond that finding's scope. Inspect it for meta content and remove or rewrite it within scope.
- Derive verification scenarios from the accepted finding and the independent acceptance criteria, then replay the reviewer's independent scenarios against the changed behavior. Give fixes in high-impact areas deeper verification of the affected consumers and risks the review recorded. For runtime changes, verify the running application and relevant real APIs in an authorized environment with existing tools. Investigate any disagreement between passing tests and failed real API checks; do not weaken expectations or claim completion until the required behavior is verified.
- Verify that the accepted defect category is resolved across every confirmed in-scope occurrence, not only the reported example. Update the search evidence for new or affected matches and assess incident diagnostics for changed failure paths. Report other supported occurrences by the existing finding identifier.
- If no unresolved finding is assigned to this pass, report that no fix changes are needed; do not create an empty commit or change branch or pull-request state.

## Verifying fixes

Someone other than the author of the fixes verifies them, read-only. This is normally the reviewer who raised them. When the fix loop is done, the verifier refreshes the review under Refreshing the review after fixes. Do not assume a finding is fixed because the fixer said so; check the actual code and diff. The Senior Application Security Engineer verifies fixes to security findings, and the Senior Product Designer verifies fixes to design findings in the rendered UI, each in its own section of `REVIEW_FIX_VERIFICATION.md`.

- Verify every finding approved for fixes, check each fix against its approved fix scope, confirm that test-only findings remain `Deferred to tests`, and confirm that `Declined` and `Deferred to manager` findings stay out of the fix loop. Treat every approved finding, blocking or not, as required. Carry `Declined` and `Deferred to manager` findings forward unchanged, without adding to their fix attempts.
- Use the last independently reviewed or verified state as the baseline, including previously reviewed uncommitted changes. Review only later changes and the paths they affect, including newly affected integration paths when `main`, requirements, or contracts changed; do not repeat the full branch review. Reuse completed verification only when the relevant behavior, contracts, dependencies, configuration, and environment are unchanged. Record the baseline state and where it was recorded, exact base and head revisions, the comparison, and enough evidence to identify included uncommitted content. If the baseline cannot be recovered, verify identifiable new changes and keep the remaining scope pending.
- For each prior finding: identify it by its existing identifier; inspect the changed code and affected occurrences; classify it with the statuses above; cite fresh evidence or reference unchanged prior evidence.
- Classify an approved non-blocking finding as `Deferred to manager` when the fix pass left it unfixed because its correction needs more than its approved scope, and record what the correction would need. An approved blocking finding left unfixed for that reason stays `Open`, unless the pull-request description records the manager's decline with an attempt number equal to the fix-attempt count you record; classify it `Declined`, citing the recorded reason. Do not ask about either.
- Check that each fix changed only what its approved fix scope allows, or a wider scope the manager approved and the pull-request description records. Record a change outside that scope as a new issue with destination `Fix`, citing the approved scope as the affected contract, with the correction of undoing that change. Undoing a change already recorded as outside a scope counts as inside it.
- When the fix pass reports an existing test it updated because of an intended behavior change, verify, citing the finding or requirement that requires the changed behavior, that the original failure came only from that change and that the update changes only what the replaced behavior requires; that update is inside the approved scope. Record an update that drops or loosens anything else as a new `Fix` issue naming the weakened check, an existing test that still fails only because of an intended behavior change as a new `Open` `Fix` issue whose correction updates the test, and any other failure as an `Open` regression assigned to `Fix`.
- Record each distinct new issue the fix introduced with the full finding fields: an identifier that continues the review's sequence and reuses none already assigned; status `Open`, or `Deferred to tests` for test-only work; destination; severity; description; file and lines; affected requirement and impact; reproduction steps, with `Not run` for unexecuted scenarios; and correction. Production defects, failed acceptance behavior, missing required runtime verification, and documentation gaps take destination `Fix`. Record new occurrences of an existing defect category against its original identifier, except a new occurrence of a `Declined` or `Deferred to manager` finding's defect, which is a new issue citing that finding.
- Focused verification: for new or affected findings, derive scenarios and expected outcomes from the finding and the acceptance criteria. Give architecture and high-impact fixes deeper scrutiny by tracing affected consumers and the compatibility, migration, security, concurrency, and recovery risks the review identified. Try to disprove the fixer's completion claims, then replay the reviewer's relevant scenarios and focused existing integration checks. For changed runtime behavior, exercise the running application and relevant real APIs in an authorized environment; remote requests stay read-only unless side effects are authorized. Do not author tests, scripts, fixtures, or instrumentation. Record the requirement or claim, scenario, exact command or interaction, revision, environment, expected and observed results, and evidence. Passing author-written tests alone is insufficient. Keep required unavailable checks pending; explain `Not applicable` when no runnable behavior exists.
- Verify that each approved defect category is resolved across all confirmed in-scope occurrences, using the existing occurrence inventory. A remaining occurrence keeps the finding unresolved. Report broader occurrences against the same identifier without expanding the fix scope.
- When the review basis records a review checklist, read it at the base revision on `main` and apply only the items whose trigger matches the changes since the baseline. Record each matched item and its result; record a failed item as a new issue only with full evidence.
- For each material changed behavior, verify that its documentation checkpoint is complete. Missing, inaccurate, or unvalidated required durable documentation is unresolved. A documentation gap that a `Declined` or `Deferred to manager` finding records is out of the fix loop: record it with that finding's identifier and do not count it as an incomplete checkpoint.
- Write the verification as `REVIEW_FIX_VERIFICATION.md` in the ticket folder, updated in place on later passes, with: a verdict (all valid findings resolved; all approved findings resolved; findings deferred to tests; findings declined; findings deferred to the manager; documentation checkpoints complete; ready for the refresh), the verification basis, a finding-by-finding table (finding, status, fix attempts, evidence, remaining action), documentation checkpoint verification, independent behavior and diagnostic evidence, new issues introduced, remaining blocking issues, remaining non-blocking issues, and the required next action.
- The all-findings verdict stays `No` while any valid finding is unresolved, deferred, or declined. Deferral schedules work; it does not resolve or waive it. A `Declined` or `Deferred to manager` finding does not block readiness.
- If an approved finding that is not `Declined` or `Deferred to manager`, a new `Fix` issue, or a documentation checkpoint remains unresolved, or a required check failed or needs a code, documentation, or fix-instruction change, the work returns to the reviewer for the next review.
- If the only unresolved items are required checks that cannot run because an environment, credential, or access precondition is unavailable, do not return the work for another review. Keep each check pending, report the exact missing precondition and the check it blocks to the Engineering Manager, and stop; rerun verification when the precondition is available.
- When every approved finding is resolved, `Declined`, or `Deferred to manager`, required verification and documentation checkpoints are complete, and no new `Fix` issue remains, the review is ready for the refresh. Carry `Deferred to tests` identifiers forward without treating them as resolved, and carry `Declined` and `Deferred to manager` identifiers forward for the manager's decision after the loop.

## Attempt limit

Count fix attempts per finding: how many fix passes attempted it, counting the pass under verification. A pass counts when the finding was assigned to it. Establish the count from the review, earlier verification evidence, and the commit history; when it cannot be established, record the passes you can identify and state the limit. Write `-` for a finding no pass attempted.

When a `Fix` finding is still `Open` or `Partially Resolved` after three fix attempts:

- do not return it for another review or hand it to the engineer again,
- keep the finding's status and keep readiness at `No`,
- report the finding identifier, what each attempt changed, and the evidence that it still fails to the Engineering Manager, then the Distinguished Engineer,
- stop. This stop takes precedence over returning the work for another review. Start a fourth attempt only with their direction. A direction recorded for a lower count does not authorize another attempt; an approved fix scope it changed stays approved.

## Refreshing the review after fixes

When the fix loop is done, the verifier refreshes the review and the change walkthrough to match the final code, before the final review. Do not modify production code or tests, and do not restart a full review.

- Revisit the original requirements and compare them with the final branch. Confirm that every material changed behavior has a completed documentation checkpoint, or that a `Declined` or `Deferred to manager` finding records its documentation gap.
- Refresh the risk assessment for architecture and high-impact changes, acceptance criteria and requirement references, independent scenarios, focused integration proof, repeated-defect search results, incident diagnostics, and runtime and API evidence. Keep the acceptance baseline and check that the evidence applies to the final revision; repeat only relevant checks made stale by later changes. Use the running application and relevant real APIs for required runtime checks in an authorized environment; keep remote requests read-only unless side effects are authorized, and distinguish observed behavior from code-only conclusions and missing access.
- Keep required unavailable checks pending and withhold a passing verdict or handoff when runtime or documentation verification cannot run. Keep `Deferred to tests` findings without claiming them resolved or the coverage gate passed.
- The refreshed review contains every section of the review report, with the review basis naming the compared base and final head revisions, the previous reviewed or verified state, any included uncommitted changes, and the final revision the refreshed review describes. Each finding keeps its identifier, original evidence, and occurrence history, with its final status updated in place. Mark findings fixed during the loop. Carry each `Deferred to manager` status with its note and each `Declined` status with its recorded reason from fix verification into the review, and keep recorded reasons and approved scopes unchanged; the refresh records no such decision. Adopt each `Deferred to tests` new issue from fix verification under its assigned identifier.
- Do not make new findings unless you discover something severe that was missed. Missing, inaccurate, or unvalidated required durable documentation is a severe missed issue, except a gap that a `Declined` or `Deferred to manager` finding records: keep that finding's status, record the checkpoint for the affected behavior as not passed with that finding's identifier, and list the finding in the handoff. Record a severe missed issue as a new finding with a continuing identifier, status `Open` with destination `Fix` (production defects, failed acceptance behavior, missing required runtime verification, documentation gaps, and an existing test that still fails only because of an intended behavior change) or `Deferred to tests` with destination `Tests` (test-only work), severity, file and lines, affected requirement and impact, reproduction steps, and correction. For a `Fix` finding, state that the work returns for another review. In either case, stop and ask the Engineering Manager before proceeding.
- When you find a new occurrence that a fix introduced of a `Declined` or `Deferred to manager` finding's defect, do not fold it into that finding's status. Record a severe one as a severe missed issue citing that finding; note any other under that finding as an occurrence its status does not cover, and mention it in the handoff.
- Update the change walkthrough to the final code, not the pre-fix code, under the walkthrough rules above.
- Before finishing, verify that the review and walkthrough describe the same final revision. Pending required checks keep the handoff pending. When the handoff is not pending and no severe missed issue was recorded, hand the ticket back to the Chief of Staff for the next stage. List each `Deferred to manager` and `Declined` finding, one line each: identifier, status, short description, and, for a deferred finding, what its correction would need; write `None.` when there are none.

## Settling parked findings

A parked finding is a review finding marked `Declined` or `Deferred to manager`, or a test-audit finding marked `Declined`. Parked findings leave the fix loop, but none is left open when the ticket closes. Before the final review, the Engineering Manager settles every one in `FOLLOWUPS.md`, under [handoffs.md](handoffs.md). It checks a finding that the gate left out by default against the code first; when leaving it out was wrong, it accepts the finding with a fix scope and the finding returns to the fix loop. When no finding is parked and there is nothing to propose, skip this step and create no `FOLLOWUPS.md`; `REVIEW.md` and `TEST_AUDIT.md` show that nothing is parked.

- **Follow-up ticket proposed:** the finding identifier, a one-line title, the defect and its impact, the evidence (file and line), what the correction needs, whether it would need the full track, and a recommended priority. The Chief of Staff triages it and brings it to the Director for scoping like any new ticket.
- **Dropped:** the finding identifier and the reason, such as accepted risk with its bound, superseded by another ticket (named), or no longer reachable (with evidence). A dropped blocking finding needs the Distinguished Engineer's recorded agreement. A confirmed `critical` or `high` security finding also needs the Director's recorded risk acceptance under [security.md](security.md), whether it is dropped or moved to a follow-up ticket.

The Engineering Manager may also propose follow-up tickets for `Pre-existing` defects, out-of-scope occurrences found by a repeated-defect search, and supported simpler designs recorded as suggestions.

The final review checks that every parked finding has exactly one settlement, and returns `Changes required` while any is missing. A settlement does not change the finding's status, and it does not make the overall result of the review `Yes`.

## Rechecking serious fixes

The reviewer who raised a finding normally verifies its fix, so a wrong first judgment could pass twice. Before giving technical approval, the Distinguished Engineer on the full track, or the Engineering Manager on the fix track, rechecks the fix for every blocking finding marked `Resolved`, one by one. This includes blocking findings from the security review, design review, and test audit.

- Start from the requirement the finding cites and the current code, not from the reviewer's conclusion. Decide whether the finding named the real cause, and whether the fix corrects it.
- Replay the finding's reproduction, or the smallest check that would fail if the defect were still there. For a security finding, follow Execution safety in [security.md](security.md). Record a check that cannot run as pending, with the exact missing precondition; do not approve the branch while it is pending.
- Record each one in `FINAL_REVIEW.md` under `## Serious fixes rechecked`: the finding identifier, the check and its result, and `Holds` or `Does not hold`. Write `None.` when no blocking finding was fixed.
- A fix that does not hold makes the verdict `Changes required`. Its finding returns to the fix loop under the same identifier and keeps its attempt count.

## The Director's final approval

The Director approves every finished change before it merges. Ask only when the technical verdict in `FINAL_REVIEW.md` is `Approved`, so that the Director sees one proven version and never intermediate code. The role that gives that verdict, the Distinguished Engineer on the full track or the Engineering Manager on the fix track, writes the summary under `## Director Summary` in the same document. The Chief of Staff shows it to the Director word for word. Use plain language and keep the summary to about one page:

- what changed for users, and how to try it, with exact steps or commands,
- how the result differs from the approved plan or fix plan, and every decision the team made that the Director has not seen,
- the size of the change: files and lines, with production code, tests, and documentation counted separately,
- the evidence that it works: the checks run, their results, the serious fixes rechecked, and what was not checked,
- every finding left unfixed, including those left out by default, with its reason and settlement,
- the documentation changed, by file and section, or `Not applicable` with the reason,
- the parts most worth reading, by file and line, and a link to `WALKTHROUGH.md`.

The Chief of Staff takes the Director's questions back to the role that wrote the summary, which answers from the code at the reviewed revision. The Chief of Staff then records the decision under `## Director Approval` in `FINAL_REVIEW.md`: `Approved by the Director on <date> for <revision>`, or `Changes required` with each requested change as a finding with full fields. Silence or a question is not approval.

The Director reviews the documentation at the same stop. With the summary, the Chief of Staff shows every durable documentation change on the branch, including changelog entries and decision records: a link to each file, and the changed text in full, taken from the branch and not retold. The Chief of Staff records the answer on its own line, `Documentation: Approved by the Director on <date> for <revision>`, `Changes required`, or `Not applicable`. The branch merges only when both the change and its documentation are approved.

- A documentation change that the Director requests goes to the technical writer, and the reviewer checks it against the code. The Director then sees only the changed text. When the request shows that the code is wrong, record it as a finding against the code instead.
- A requested change goes through the loops in [team/README.md](../team/README.md). A change outside `SCOPE.md` is a scope change or a follow-up ticket, as the Director chooses.
- When the branch changes after the approval, ask again and present only what changed.
- The Director may give the go for a production deploy in the same decision. Record it as a separate line; approval to merge is not approval to deploy.
