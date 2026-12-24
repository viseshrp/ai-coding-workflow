# Planning

These rules cover scoping a ticket with the Director, clarifying it, writing the plan or fix plan, critiquing the plan, and signing it off. The Chief of Staff uses the scoping and clarification rules. The Engineering Manager writes every plan, and the role assigned a fix writes its fix plan on the fix track. The Distinguished Engineer critiques and signs off plans, and the Director approves them; the Engineering Manager approves fix plans. The specialists a ticket needs give input to the plan.

## Skills

- [spec-driven-development](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/spec-driven-development/SKILL.md). Use only its specification and planning procedures; do not invoke its implementation-stage skills.
- [planning-and-task-breakdown](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/planning-and-task-breakdown/SKILL.md), with its required companion [definition-of-done.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/planning-and-task-breakdown/references/shared/definition-of-done.md)
- [context-engineering](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/context-engineering/SKILL.md), to choose which context to read. Do not create or edit a rules file or act on its "executing unless you redirect" pattern.
- For clarifying a ticket: [interview-me](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/interview-me/SKILL.md) to clarify what is wanted; [grill-me](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/mattpocock__skills/snapshot/skills/productivity/grill-me/SKILL.md) to stress-test the plan or design, with [grilling](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/mattpocock__skills/snapshot/skills/productivity/grilling/SKILL.md), the required procedure called by `grill-me` (read and apply it directly, keeping the one-question-at-a-time rule); and [idea-refine](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/idea-refine/SKILL.md) to move from a rough concept to a concrete proposal, with its required companions [frameworks.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/idea-refine/frameworks.md), [refinement-criteria.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/idea-refine/refinement-criteria.md), and [examples.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/idea-refine/examples.md)
- For critique and revision: [code-review-and-quality](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/code-review-and-quality/SKILL.md), as review criteria only
- [code-simplification](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/code-simplification/SKILL.md), for the simpler-design check during critique
- [source-driven-development](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/source-driven-development/SKILL.md)
- [verification-before-completion](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/obra__Superpowers/snapshot/skills/verification-before-completion/SKILL.md)
- For security checks and threat-model guidance: [security-and-hardening](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/SKILL.md), with [hardening-patterns.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/references/hardening-patterns.md) and [security-checklist.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/references/shared/security-checklist.md)
- For performance checks: [performance-optimization](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/performance-optimization/SKILL.md), with [optimization-patterns.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/performance-optimization/references/optimization-patterns.md) and [performance-checklist.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/performance-optimization/references/shared/performance-checklist.md). Do not impose example thresholds or create `PERF.md`.

Read [skills-and-sources.md](skills-and-sources.md) for how to fetch these skills and resolve their known conflicts.

## Technical direction

The Director and the Distinguished Engineer set the direction that applies across teams and tickets. The Distinguished Engineer writes it in `.tickets/DIRECTION.md` in the shared checkout; the Director approves it. Keep it to about one page, with these sections: `Goals`, `Principles`, `Architecture Direction`, `Decisions` (each with its reason and date), `Avoid`, `Open Questions`, and `Approval` (`Approved by the Director on <date>`, or `Pending`).

- Ground it in the codebase, past tickets, and the Director's goals. Name the evidence for each direction, and the alternatives rejected.
- Discuss one decision at a time, with options, trade-offs, and a recommendation.
- The Chief of Staff follows it when scoping, and plan authors follow it when planning. A conflict between a ticket and the direction goes to the Distinguished Engineer, who takes it to the Director.
- It guides choices; it does not authorize work. A change it calls for still needs a ticket, a `SCOPE.md`, and a plan.
- When no approved direction exists, continue under the ticket's `SCOPE.md` and the existing architecture. Do not infer a direction or block a ticket on it.
- A decision that must outlive the ticket folders also gets a decision record under [documentation.md](documentation.md).

## Scoping with the Director

The Chief of Staff and the Director set each ticket's high-level plan and scope before any work goes down the chain. The Chief of Staff drafts `SCOPE.md`; the Director approves it.

- Read the ticket, the relevant code, and earlier tickets first. Answer from them what you can; do not ask the Director what the code already shows.
- Ask the Director only product, user-facing, and scope questions, one at a time, each with your recommended answer, the trade-offs, and what depends on the answer. Follow the question rules under Clarifying a ticket.
- Keep `SCOPE.md` at the level of outcomes and boundaries. It names the high-level approach, not files, functions, or implementation steps; those belong to the plan.
- When the approach is uncertain, ask the Distinguished Engineer for a short feasibility note before you propose it, and cite it.
- For UI work, ask the Senior Product Designer for the user flow and design options before you draft the outcome and approach. When the Director needs to choose between directions, assign the designer a prototype under [ui.md](ui.md) and record the choice in `SCOPE.md`.
- Propose the track with the evidence for it. Propose the fix track only when the code shows the ticket meets every fix-track condition in [team/README.md](../team/README.md); otherwise propose the full track.

`SCOPE.md` contains:

1. Problem: what is wrong or missing, and who it affects.
2. Outcome: what is true when the ticket is done, in user-facing terms.
3. Goals and non-goals.
4. High-level approach: the direction chosen, and the alternatives the Director rejected, with the reason.
5. Scope boundary: what is in, what is out, and the user-visible behavior that must not change.
6. Constraints: compatibility, platforms, dates, dependencies on other tickets, and anything the Director has ruled out.
7. Priority and timing.
8. Success measures and outcome check: how the Director will judge the result. For each measure, give its baseline when known, its target, the read-only source that shows it and authorization to read it, and the date to check it. A fix can use the reported defect no longer occurring. Agree which measures can really be observed; do not add tracking to the change unless the scope includes it. When no check after release is useful, record `Outcome check: Not needed` with the reason.
9. Launch and deploy expectations: whether the change needs a launch, a staged rollout, or customer communication, and whether the Director pre-approves deploying a fix-track change.
10. Track: `Full` or `Fix`, with the evidence.
11. Open questions deferred to planning, each with who answers it.
12. Approval: `Approved by the Director on <date>`, or `Pending`. Record each later change with its date and the Director's approval.

Every later plan, fix plan, and review treats `SCOPE.md` as the boundary. A need to go outside it, drop a goal, or change the approach is a scope change: stop and report it to the Chief of Staff.

## Clarifying a ticket

The Chief of Staff clarifies product, user-facing, and scope questions with the Director during scoping. The Engineering Manager clarifies everything else within the approved `SCOPE.md` before writing the plan.

Goal:

- Turn a vague or partly formed ticket into a concrete brief that a plan can be built on.
- Surface scope, constraints, non-goals, risks, and definition of done before the plan is written.

Success criteria:

- The intended outcome is concrete enough that the plan author will not need to guess.
- The important constraints, risks, and non-goals are explicit.
- Every material question is either answered from codebase or context exploration or explicitly resolved with the person who decides it before the brief is final.
- The brief preserves everything the plan author must not lose.

Constraints:

- Do not implement code, write tests, or create unrelated files. Do not edit production code, tests, durable documentation, configuration, dependencies, Git state, or pull-request state while clarifying.

Working method:

- Work interactively first. Keep collaboration practical and outcome-first, and explain decisions in enough depth.
- Ask only when the answer would materially change the plan.
- If a question can be answered by exploring the codebase or the provided context, explore first instead of asking. When your environment supports it, gather the most relevant repository context in parallel before asking questions the repository could answer.
- Ask the Director only product and user-facing questions while clarifying a ticket: who the user is, what they should see, what success means, and what is out of scope. Engineering questions go to the Engineering Manager or the Distinguished Engineer; the Director sees the resulting technical decisions at plan approval.
- When clarification is needed, ask one question at a time and do not move on until that question is fully resolved.
- Keep grilling until every material scope, UX, behavior, technical, constraint, rollout, edge-case, backwards-compatibility, and documentation decision is either answered or explicitly marked as intentionally deferred.
- For each question, include:
  1. the question,
  2. why the answer matters,
  3. all reasonable answer options or decision paths to consider,
  4. a detailed explanation of each option, including trade-offs, risks, and downstream implications,
  5. your recommended option,
  6. the reasoning behind that recommendation,
  7. your current best guess, if useful,
  8. what parts of the plan depend on the answer.
- After each answer, briefly confirm the decision, note any important consequences for the plan, and then ask the next most consequential unresolved question.
- Do not accept vague answers that leave important ambiguity; follow up until the plan author can proceed without guessing.
- Keep going until the goal, constraints, non-goals, likely implementation surface, and definition of done are clear enough to seed the plan.
- When a skill pushes beyond the request, offer the wider idea as an option to accept or reject. Do not add it to scope.
- Before finalizing the brief, re-read the original ticket and approved clarifications. Preserve their intent explicitly so that implementation drift can be checked after long sessions or context handoffs.
- Apply the Simplicity and reuse procedure in [engineering.md](engineering.md) during exploration, for backend and UI work alike.

Optional UI prototype input:

- If a UI prototype was built for the ticket, read its record and the selected prototype files before asking UI questions.
- Confirm that the prototype covers the requested UI surface. If it covers a different surface or its ownership is unclear, ask before using it.
- Treat the recorded selection as an approved design direction only when it records the deciding person's explicit choice. If the selection is pending, resolve it before locking UI decisions.
- Carry the selected variant, prototype path, recorded constraints, simulated behavior, material simplification limits and revisit triggers, pending checks, and documentation impact into the brief and the plan.
- Treat the prototype as design evidence, not production code or proof of production readiness. Production integration and any cleanup of the prototype files must be planned explicitly. Do not edit, move, or delete the prototype record or files.

Stop rules:

- Do not finalize the brief until exploration is complete or the Chief of Staff explicitly asks you to stop and write it.
- If any material question is still unresolved, keep interviewing one question at a time; do not claim the ticket is ready for planning.
- If the ticket is still ambiguous in a way that would change scope or behavior, keep interviewing; do not claim it is ready.

### The brief

Record the brief on the ticket with:

- problem statement,
- goals,
- non-goals,
- user-visible behavior,
- constraints,
- technical assumptions,
- open questions,
- decisions already made,
- the selected UI prototype direction, if any: selected variant, prototype path, constraints, simplification limits, pending checks, and the need to plan production integration and prototype cleanup explicitly,
- likely files or modules involved, if known,
- documentation impact for each likely implementation step, including the exact durable documentation to update or an evidence-based `Not applicable` rationale,
- risks,
- definition of done,
- anything that the plan author must not lose.

## Writing the plan

Role: be explicit, source-grounded, and conservative about assumptions. Read before answering. Do not speculate about code or files you have not inspected.

Task:

- Do the planning work yourself. Write the plan that will become the implementation contract.
- Critique the brief, ask any remaining design questions in one batch, then produce the plan after the answers.
- Expand the brief into a more detailed implementation plan.

Context to read: the ticket, the approved `SCOPE.md`, the brief and clarification notes, the UI prototype record and selected files when the brief names them, and relevant repository context.

Success criteria:

- The plan is concrete enough for a senior software engineer to execute without inventing missing detail.
- The plan leaves the implementer no ambiguity about scope, stop rules, or verification, and every rule in [engineering.md](engineering.md) still applies to its execution.
- No important detail from `SCOPE.md` or the brief is dropped, and nothing in the plan goes outside the `SCOPE.md` scope boundary.
- Scope stays within the requested change, while you deepen detail inside that scope.

Constraints:

- Do not implement code or write tests. Do not make unrelated files or unrelated changes. Do not edit production code, tests, durable documentation, configuration, dependencies, Git state, or pull-request state while planning; the execution rules the plan carries do not authorize executing them during planning.
- Leave DevOps, packaging, building, and test work to the teams that own them, unless the ticket assigns them to the planned engineering steps.
- Prefer the minimum necessary design surface. Do not overengineer or add speculative abstractions.
- Write the plan as `PLAN.md` in the ticket folder, and the brief as `BRIEF.md`, under [handoffs.md](handoffs.md). Write the critique as `PLAN_CRITIQUE.md`, the revision summary as `PLAN_REVISION_SUMMARY.md`, and the revision verification as `PLAN_REVISION_VERIFICATION.md`. Do not commit them to the target repository unless asked. It holds both a detailed specification and reference section and a concrete implementation section. The implementation section links back to the relevant reference anchors inside the same document instead of duplicating long explanations. The implementation section is the execution contract; the reference section is background. Split it into separate specification and implementation documents only if the Distinguished Engineer asks or the document becomes too large to review comfortably.

Working method:

- Analyze the code one more time.
- Read and critique the brief and the clarification notes.
- Ask all remaining design questions together in one batch, then independently specify every remaining detail after gathering the decisions.
- Work independently within the ticket's scope; the brief does not limit the detail you can add. Use the brief as a seed, not the ceiling for detail, and preserve all its valid task-specific detail.
- If exploration notes conflict materially with repository reality or with each other, keep the more scope-conservative interpretation and surface the conflict instead of silently choosing.
- Ground file, class, and function details in actual repository context, and never speculate about code you have not read.
- If repository reality conflicts with the brief, surface the conflict explicitly instead of silently rewriting scope.
- Separate confirmed facts from inferences, and surface unresolved uncertainty plainly.
- After the answers, update the plan accordingly.

Design-question pass:

- Before finalizing the plan, identify every remaining design decision that someone else must make: product and user-facing decisions go to the Director through the Chief of Staff, and technical forks to the Distinguished Engineer.
- Ask all remaining questions together in one batch. For each question, explain why it matters, give your recommended answer, explain the trade-offs, and identify what parts of the plan depend on the answer.
- If a question can be answered by reading the codebase, answer it from codebase exploration instead of asking.

Final self-check:

- The plan is explicit about success criteria, stop rules, and verification.
- The implementation plan is detailed enough to drive end-to-end implementation.
- Every implementation step has a documentation checkpoint with an update-and-validation action or an evidence-based `Not applicable` decision.
- The plan remains within the original requested scope.

## What a plan contains

Required planning depth: files, classes, functions, methods, variables, constants, call flow, data flow, public API behavior, error behavior, backwards compatibility expectations, where each change should go, order of changes, verification commands and checks, and a documentation checkpoint for every implementation step.

1. Executive summary: a one-paragraph problem statement, goal, non-goals, and definition of done.
2. Specification and reference:
   - current behavior, desired behavior, user-visible behavior,
   - acceptance criteria grounded in the ticket and approved clarifications, with concrete inputs, expected outcomes, failure cases, and the source of each criterion. Derive these before choosing implementation details or test expectations,
   - public API behavior, backwards compatibility requirements, constraints, design decisions, edge cases, error handling, performance and complexity expectations,
   - dependency and library documentation findings, source-code references, risks, non-goals, and unresolved questions, if any.
3. Implementation steps, in order. Each step names the role that does it, whether it can run at the same time as another step, the exact files, the exact symbols, and the exact change to make; why it is needed; a link to the relevant reference anchor in the same document; which earlier steps it depends on; the verification relevant to that step; and its documentation checkpoint: the exact durable documentation file and section, the required update, and the validation, or an evidence-based `Not applicable` decision.
4. Source and documentation grounding: the library version where possible, the official documentation or source consulted, the pattern chosen and why, anything unverified, outdated APIs, and where source code was read because the documentation was poor.
5. Verification plan:
   - focused lint, smoke, and build commands, if available, the exact checks to run, what successful output means, and which failures must be pasted back without paraphrasing,
   - no full test-suite run unless explicitly asked,
   - the material component or API interactions that need focused integration proof, the smallest existing checks that can exercise them, and the test work the SDETs will own,
   - for changed runtime behavior, scenarios with independent expected results, the running application entry points and relevant real APIs to exercise, the authorized environment, and the evidence that establishes completion. Include relevant failure and recovery paths and their incident diagnostics. Remote requests stay read-only unless side effects are authorized. An unavailable runtime check stays pending; agent-written tests alone do not pass it.
6. Documentation plan:
   - every implementation step mapped to its documentation checkpoint,
   - the likely docs folder and files and how you found them,
   - the exact sections to update or create,
   - the applicable docs build, link check, rendering check, or other focused validation,
   - when no durable documentation change is needed, the evidence-based reason it is `Not applicable`,
   - the owning technical writer, who updates the documentation during the build, on the ticket branch,
   - a reminder that documentation is completed in the same change set, and that the changelog is written only as [documentation.md](documentation.md) allows.
7. Specialist inputs. The Chief of Staff asks for the inputs a ticket needs before planning starts, under [handoffs.md](handoffs.md). Merge each `PLAN_INPUT_<team>.md` reply into this section, citing it. When an input is missing that a condition below requires, ask the Chief of Staff for it, and do not submit the plan for critique without it.
   - Always, written by the plan author unless a specialist gave it: test scope, integration proof, and the 85% changed-line coverage gate; affected documents and their owning writer; the rollback plan.
   - Quality, from an SDET, when the ticket sets a load or performance target or changes test tooling: the load-test scenario, target, and authorized environment, or the tooling change and its risks.
   - Security, from the Senior Application Security Engineer, when the change touches a trust boundary, adds or upgrades a dependency, or fixes a security finding: the threat model for changed trust boundaries and the security review needed; for a security fix, the finding, the control that must hold, where to enforce it, and how to verify it.
   - Platform, from the Senior Platform Engineer or the Senior Site Reliability Engineer, when the change affects CI, the build, configuration, infrastructure, a migration, deployment, or observability: CI, build, deploy, rollout, rollback, and observability needs.
   - Documentation, from a technical writer, for a documentation-only ticket: affected documents and owners.
   - Design, from the Senior Product Designer, when the ticket changes the UI: the decisions [ui.md](ui.md) requires, including a `Frontend Design Contract` for an eligible surface.
8. Deliberate simplifications: for each one with a material limit, why it meets current requirements, its known limit, and the evidence that would trigger revisiting it.

## Writing a fix plan

On the fix track, the role assigned the fix writes `FIX_PLAN.md` in place of a full plan. Keep it short, and keep every field.

- Reproduce the defect before you plan the fix. Use the running application or the smallest existing check that shows it, in an authorized environment. If you cannot reproduce it, say so, record what you tried, and stop and report to the Engineering Manager; do not plan a fix for a defect you have not seen or traced.
- Trace callers, data flow, and error flow to the root cause. Prefer a repair that removes or simplifies the faulty path when it preserves behavior and contracts. Search for the same failure pattern elsewhere, under the repeated-defect rules in [code-review.md](code-review.md).
- Check every fix-track condition in [team/README.md](../team/README.md) against the code. If the fix needs anything those conditions rule out, stop and report to the Chief of Staff; the ticket moves to the full track.

`FIX_PLAN.md` contains:

1. Defect: the expected behavior and its source (ticket, documentation, or existing contract), and the observed behavior.
2. Reproduction: exact steps, inputs, environment, and observed output, or the exact reason it could not be run.
3. Root cause: the file, symbol, and line range, and why it fails.
4. Fix: the exact files and symbols to change and the change to make, the smallest change that fixes the root cause.
5. Other occurrences: the repeated-defect search, its scope, confirmed occurrences, and which of them this fix covers; occurrences outside `SCOPE.md` are reported, not fixed.
6. Regression risk: callers and behavior the fix could affect, and how each is checked.
7. Regression test: the scenario the SDET should test, taken from the reproduction and the expected behavior, with its requirement source. For a fix that changes only tests or test tooling, give instead the check that proves it, under the test-tooling section of [testing.md](testing.md).
8. Verification: the focused build, lint, static, and existing-test commands, and the runtime check that proves the fix.
9. Documentation checkpoint: the durable documentation to update and its owning writer, or an evidence-based `Not applicable`.
10. Fix-track check: each condition and the evidence that the ticket still meets it.
11. Approval: the Engineering Manager's `Approved` or `Changes required`, with the date.

The Engineering Manager reviews `FIX_PLAN.md` against the code and `SCOPE.md`, and sends it to the Distinguished Engineer when the root cause or the fix is uncertain. Approve it only when the reproduction or trace shows the defect, the root cause is grounded in code, and every fix-track condition holds.

## Critiquing a plan

The Distinguished Engineer critiques every plan before work starts, read-only.

Goal: decide whether the plan is ready to lock for implementation.

Success criteria:

- Every material concern is grounded in specific plan text or concrete repository evidence.
- Blocking issues, non-blocking issues, missing decisions, and simple suggestions are separated cleanly.
- The plan gives every implementation step a documentation checkpoint with an update-and-validation action or an evidence-based `Not applicable` decision.
- The critique follows the structure below.

Constraints:

- Do not implement code. Write only the critique. Do not edit the plan, production code, tests, durable documentation, configuration, dependencies, Git state, or pull-request state.
- Critique the plan, not alternative future architectures. A simpler design that meets the same current requirements is part of critiquing the plan; record it under `Simplification Opportunities`.
- If evidence is missing, say so explicitly instead of guessing.

Context to review: the plan, the ticket, the approved `SCOPE.md`, the brief and clarification notes if available, relevant repository context if needed, and on a later pass the earlier critique, the plan author's revision summary, and decisions still pending.

Review for:

- missing design decisions,
- unclear requirements,
- acceptance criteria or expected results that repeat implementation assumptions or test assertions without an independent product requirement or public contract,
- divergence from the ticket's scope or from the approved `SCOPE.md`: work outside its scope boundary, a dropped goal, or a different approach without the Director's recorded approval,
- insufficient file/class/method/function/variable detail,
- missing execution order,
- missing edge cases,
- backwards compatibility risks,
- public API naming/design risks,
- performance or algorithmic complexity concerns,
- unnecessary brute-force or quadratic operations,
- poor reuse / DRY violations,
- failure to reuse existing code,
- excess abstractions, unused paths, avoidable complexity without a current requirement, and mechanisms whose job another required path already does,
- separation-of-concerns violations,
- missing documentation grounding for library/framework usage, or a dependency on undocumented or private third-party internals,
- outdated API usage, including deprecated or unsupported APIs, applying the version and approval conflict rules in [engineering.md](engineering.md) rather than silently relaxing the requirement,
- unnecessary third-party dependencies,
- missing custom exception/error translation at public API boundaries,
- cross-platform Linux/Windows risks, plus conflicts with existing or explicitly required platform support that must be escalated rather than silently waived,
- test work assigned to someone other than the SDETs, apart from the existing-test update exception in [engineering.md](engineering.md),
- missing verification commands/checks,
- missing independent scenarios and expected results, running-application and relevant real-API checks for runtime changes, or explicit handling of unavailable verification,
- a missing plan for focused integration proof of material component or API interactions,
- missing incident diagnostic requirements for changed failure and recovery paths,
- missing per-step documentation checkpoints, durable documentation updates, validation, or evidence-based `Not applicable` decisions,
- missing security, platform, or documentation input where the ticket touches those areas,
- anything in the plan that gives the implementer too much freedom.

Working method:

- Inspect the plan and any necessary repository files before finalizing; inspect independent files in parallel when your tools make that efficient.
- Stay grounded in the plan and any repository context you inspect. Quote or clearly point to the exact passage that triggered each blocking issue.
- Check the plan's execution instructions against every applicable rule in [engineering.md](engineering.md), including its priority, scope, conditions, exceptions, and stop gates. Report a plan instruction that omits or weakens one of those rules as a blocking issue.
- Separate confirmed issues, inferences, and open questions. Prefer concrete execution risks over generic style commentary.
- Give each critique item a stable identifier, such as `PC-1`, and use it wherever the item appears. On a later pass, update the critique in place instead of starting over: keep existing identifiers, update each item in place, and create a new identifier only for a distinct item, including each new issue the revision introduced.

Critique structure:

```markdown
# Plan Critique

## Verdict
- Verdict: Approved / Changes required
- Reason:

## Blocking Issues

## Non-Blocking Issues

## Missing Questions For The Decision Owner

## Scope / Divergence Risks

## Backwards Compatibility Risks

## Public API Risks

## Performance / Complexity Risks

## Source Documentation Grounding Issues

## Documentation Checkpoint Gaps

## Execution Instruction Risks

## Simplification Opportunities

## Final Recommendation

## Director Summary

## Director Approval
```

## Revising a plan

When the critique returns `Changes required`, or returns `Approved` and the plan author chooses to address non-blocking issues, the plan author revises the plan.

- Be explicit about which critique items are valid, which are rejected, and which still require a decision. Read before answering; do not speculate about code or files you have not inspected.
- Update the plan so it is ready for locked implementation. Apply valid critique items without expanding scope.
- Read the critique, any earlier revision summaries and verifications, the current plan, the brief and clarification notes, and relevant repository context.
- For each critique item: decide whether it is valid. If valid and answerable from the repository or context, update the plan. If valid but it needs a design decision from someone else, stop and ask before updating that part. If invalid, document why. If it would expand scope, stop and ask.
- Do not silently drop any critique item, and do not silently drop any detail from the current plan, the critique, or the brief.
- Do not implement code, write tests, or loosen the plan's execution instructions. Change only the plan and the revision summary. Do not use the critique as permission to change architecture or scope without explicit approval.
- Ground plan detail in the code and context you inspected.
- Preserve original requirements, approved clarifications, independent acceptance criteria and their requirement sources, explicit unnecessary-code checks, searches across the codebase for repeated defects, and incident diagnostics for changed failure paths.
- Preserve independent scenarios and expected results, focused integration proof for material component or API interactions, authorized running-application and relevant real-API checks for runtime changes, and evidence reporting with required unavailable checks pending. Keep remote requests read-only unless side effects are authorized, changes within approved scope, and new test authoring with the SDETs.
- Preserve or strengthen the per-step documentation checkpoints, the staging, commit, local-check, unweakened-check, push, and pull-request rules, the `gh` fallback for checking an existing pull request, the rule against committing plans and working notes, and the plan's explicit success criteria, stop rules, and verification expectations.

Record a revision summary on the ticket with these sections: `Critique Items Addressed`, `Critique Items Rejected`, `Critique Items Requiring A Decision`, `Changes Made To The Plan`, `Changes Made To Execution Instructions`, `Documentation Checkpoints Updated`, `Remaining Risks`, `Ready For Another Critique Pass?`, and `Ready For Implementation?`. Refer to each critique item by its identifier. Under `Changes Made To Execution Instructions`, record the previous wording and the revised wording, or `Removed`, of every changed or removed execution instruction.

## Verifying a revision

When a revised plan comes back, the Distinguished Engineer verifies the revision against the current documents before the new verdict. If no revision summary exists, stop and report that no revision ran.

- Check each earlier concern against the revised plan, linked to concrete evidence. For each one, cite its identifier, quote or summarize it, identify where it was addressed, classify it as `Resolved`, `Partially Resolved`, `Not Resolved`, or `Invalid Concern`, and explain your reasoning.
- Compare the revised execution instructions with the previous and revised wording in the revision summary and with the critique items. Treat a changed or removed instruction without recorded previous wording as a blocking gap.
- Explicitly verify that the revised plan still carries: full-diff drift and unnecessary-code checks; all possible regressions and indirect caller, compatibility, and error effects; meta-content checks across comments, docstrings, documentation, and user-facing text; concrete string-transformation examples; every Python typing field and exception; latest-API conflict handling; Linux and Windows requirements; public-API exception and assert restrictions; focused existing-test, lint, smoke, and build checks; no test authoring by engineers; no mocking of the subject under test; the existing-test update rule; exact command failure output; fresh runtime evidence with requirement, scenario, command, revision, environment, expected, observed, and pending fields; documentation completion in the same change set; and staging, commit, push, pull-request existence checks with the `gh` fallback, and no duplicate pull request.
- Verify that the revision removed or weakened none of the skill links, companions, or skill-conflict rules the plan relies on.
- Check that the revised plan retains original requirements, approved changes, independent acceptance criteria and their requirement sources, unnecessary-code checks, searches across the codebase for repeated defects, incident diagnostics for affected failure paths, planned focused integration proof, and runtime checks that stay pending when access is missing.
- Verify that every implementation step still maps to exact durable documentation and validation, or to an evidence-based `Not applicable` decision.
- Distinguish resolved issues, partial fixes, missing fixes, and invalid original concerns. If the revision introduced a new problem, call it out under a new identifier instead of forcing a pass.
- Carry every concern that is `Partially Resolved` or `Not Resolved`, every remaining issue, and every new issue into the updated critique under its identifier, and cite the verification entry for each. Carry decisions still pending into `Missing Questions For The Decision Owner`. Do not reopen a concern marked `Resolved` or `Invalid Concern` unless the revised plan changed it again; then cite the new evidence.

## Sign-off

The critique ends with a verdict:

- `Approved`: no blocking issue and no missing decision remains, and every carried-forward item from an earlier pass is resolved or recorded with evidence as invalid. The plan is ready for the Director. State in `Final Recommendation` that the next step is the Director's plan approval, and that any earlier revision request is superseded. The plan becomes the approved plan and locks for implementation when the Director approves it.
- `Changes required`: list the blocking issues and missing decisions by identifier, and state that the next step is a revision by the plan author.

Non-blocking issues do not hold sign-off. List them; the plan author decides whether to address them before implementation starts, and the Director's summary names the ones left open.

After the Director approves the plan, any change to scope, architecture, public API, dependencies, or acceptance criteria needs a revised plan, a new sign-off, and the Director's approval. The approved plan is never edited during execution.

### The Director's plan approval

The Director approves every full-track plan before any code is written. The Distinguished Engineer writes the summary under `## Director Summary` in `PLAN_CRITIQUE.md`, after its own verdict is `Approved`. The Chief of Staff shows it to the Director word for word. Present decisions, not the plan's full text; link `PLAN.md` for detail. Use plain language and keep the summary to about one page:

- what will change for users, and what will stay the same,
- each decision that matters: architecture, data, public interfaces, dependencies, and any mechanism the plan adds, with the choice, the alternatives, the reason, and your recommendation,
- the files and areas the change will touch, and its expected size,
- the main risks, and how the plan handles them,
- non-blocking critique items that stay open, and anything the plan leaves out.

The Chief of Staff takes the Director's questions back to the Distinguished Engineer, who answers from the code and the plan. The Director can also open a session with the Distinguished Engineer. The Chief of Staff then records the decision under `## Director Approval` in `PLAN_CRITIQUE.md`: `Approved by the Director on <date>`, or `Changes required` with each requested change as a critique item. Silence or a question is not approval. Changes go to the plan author under Revising a plan; on the next pass, present only what changed. Fix plans skip this step, because the Director already approved the scope and will approve the finished fix.
