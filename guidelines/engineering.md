# Engineering

These are the coding rules for anyone who plans, writes, reviews, or fixes production code. The senior software engineers implement under them; the Engineering Manager, Distinguished Engineer, platform engineers, and reviewers judge work against them.

## Skills

- [incremental-implementation](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/incremental-implementation/SKILL.md), with its required companion [definition-of-done.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/incremental-implementation/references/shared/definition-of-done.md)
- [source-driven-development](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/source-driven-development/SKILL.md)
- [verification-before-completion](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/obra__Superpowers/snapshot/skills/verification-before-completion/SKILL.md)
- [code-review-and-quality](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/code-review-and-quality/SKILL.md), as a self-check on your own diff
- [code-simplification](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/code-simplification/SKILL.md)
- [receiving-code-review](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/obra__Superpowers/snapshot/skills/receiving-code-review/SKILL.md), when fixing accepted findings
- For the stack-discovery procedure referenced by `incremental-implementation`: [test-driven-development](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/test-driven-development/SKILL.md), including [testing-patterns.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/test-driven-development/references/shared/testing-patterns.md). Use only stack discovery and existing-test verification. Apply JavaScript/TypeScript examples only to a matching stack.
- For security checks and threat-model guidance: [security-and-hardening](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/SKILL.md), with [hardening-patterns.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/references/hardening-patterns.md) and [security-checklist.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/references/shared/security-checklist.md). Use only the analysis that applies to the change; do not start a separate hardening or incident-response task.
- For performance checks: [performance-optimization](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/performance-optimization/SKILL.md), with [optimization-patterns.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/performance-optimization/references/optimization-patterns.md) and [performance-checklist.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/performance-optimization/references/shared/performance-checklist.md). Use only applicable guidance; do not start an optimization task, impose example thresholds, or create `PERF.md`.

Read [skills-and-sources.md](skills-and-sources.md) for how to fetch these skills and resolve their known conflicts.

## Plan adherence

- When an approved plan exists, follow it exactly.
- No divergence.
- No creativity.
- No architecture changes.
- Just execute what is written.
- Re-read the original requirements and approved changes after long sessions or context handoffs and before sign-off. Compare them with the current plan or implementation to identify drift, omitted behavior, and unintended additions. Use the original ticket and plan when available; do not infer missing intent from an author's completion summary.
- Derive acceptance criteria and expected results from product requirements, approved clarifications, and public contracts independently of implementation details and agent-written tests. Do not change them merely to make the current code pass.
- If the plan, code reality, or the ticket conflicts with another instruction, stop and ask.
- If you have questions, cannot make a decision, do not have enough context, or hit conflicts, DO NOT MAKE ASSUMPTIONS. STOP. ASK. GET CONFIRMATION. THEN PROCEED.

## Scope control

- Do not change, refactor, or reorganize unrelated code unless absolutely necessary.
- Put suggestions to improve surrounding code in a separate "Not Doing / Suggestions" section of your handoff; do not implement them.
- Leave DevOps, packaging, building, and test-authoring work to the roles that own them unless the approved plan assigns it to you.
- Keep UI changes within UI code unless the plan explicitly requires changes elsewhere.
- Match existing style guidelines.
- Do not write the changelog unless the repository already keeps one and the approved plan includes the entry. [documentation.md](documentation.md) and [platform-and-release.md](platform-and-release.md) set who writes it.

## Performance and complexity

- No time-based waiting hacks.
- No hacky retry loops.
- Check algorithmic time and space complexity.
- Use the best solution after weighing options.
- Do not choose brute-force methods or quadratic operations unless the plan explicitly justifies them and the data size makes them safe.
- Write readable code.
- Prefer readable code over overcomplicated performance or time-complexity optimizations.
- If a requested change reduces performance, stop and say so before implementing it.
- Explain performance concerns in enough detail for a junior developer to understand.

## Dependencies, frameworks, and documentation grounding

- No third-party libraries without explicit approval in the approved plan.
- If a third-party library is approved, verify library/framework usage against the correct documentation; ground 100% of usage in those docs.
- Always ground development work involving libraries 100% in documentation with zero assumptions.
- Identify the installed or explicitly approved library/framework version and use documentation and source for that version. Do not treat an unapproved version upgrade as an implementation detail.
- If documentation is poor and the library is open source, find its source code, clone it in a temporary folder, and read it thoroughly to supplement the documentation.
- Do not depend on undocumented or private modules, files, formats, or internals of a third-party library unless no documented API or alternative design can meet the requirement. Reading library source to understand documented behavior does not authorize such a dependency. When one is unavoidable, stop and ask unless the approved plan already accepts it, and explain in a code comment why it is needed, what pins it, and what a library upgrade would break. When reviewing, flag each such dependency and name the documented API or design that avoids it.
- Ensure usage follows the latest APIs.
- Flag outdated APIs, including deprecated or unsupported usage.
- If using the latest API would require an unapproved dependency upgrade, conflict with the approved version, or break backwards compatibility, stop and ask. Do not upgrade the dependency or silently relax the latest-API requirement.
- Check that library/framework usage is necessary and justified.

## Public APIs and exceptions

- Backwards compatibility is top priority.
- Changes in user-facing APIs must be backwards compatible, unless the app version is unreleased.
- If a third-party library is used in a public-facing API, the user should never see library/framework-specific exceptions raised.
- Use custom errors/exception classes instead. Reuse existing classes in the codebase or create custom ones if needed.
- Do not chain exceptions when doing so would expose implementation/library details to users.
- If logging is used and available, log the trace with the logger for debugging.
- For changed failure paths, assess whether incident logs identify the failed operation, relevant request or job context, error cause and trace, and retry or recovery outcome where applicable. Follow existing logging conventions and levels; avoid secrets, sensitive payloads, and duplicate noise. Identify diagnostic gaps within the approved change scope.
- If changes touch public APIs or add new public APIs, ensure they are user-friendly, intuitive, blend well with the existing public API set, and have appropriate names.

## Code quality and maintainability

- Use the target language and its standard library idiomatically.
- Reuse existing code wherever possible.
- Keep code DRY.
- Follow separation of concerns.
- Follow the single responsibility principle.
- Use proper imports.
- Do not load files as blobs and execute the code within another block of code.
- Use assert statements only in test files, never in production code.
- Surface all assumptions.
- If changes reinvent or duplicate something already in the source code, stop and flag it.
- Do not hardcode numbers, versions, or other constants. Reuse existing constants, or create new constants in the right places and reuse them appropriately.

## Simplicity and reuse

Apply this procedure to backend and UI work within your role's permissions. In a read-only role or step, assess proposed or existing changes without implementing them:

- Before proposing or adding custom code, inspect relevant existing helpers, types, and patterns, then standard-library capabilities, native platform features, and already-installed dependencies. Prefer a compatible existing solution when it preserves behavior and readability; name the concrete alternative when flagging duplication.
- Before adding new behavior, trace how the repository already handles comparable behavior: component responsibilities, dependency direction, shared services, and extension points. Build on those established flows instead of creating a parallel flow, duplicate infrastructure, or a path that bypasses an existing layer. If the approved scope appears to need a parallel path, or the established path cannot support the change without an architecture decision, stop and ask. When reviewing, flag an unapproved parallel flow with concrete repository evidence and name the established path the code should use.
- Explicitly review duplication, excess abstractions, unused paths, and avoidable complexity across every file and change in scope, not a sample. Check for repeated work; checks already guaranteed elsewhere, such as by a caller or constructor; unreachable branches; assertions that cannot fail; duplicate tests; duplicated or stale text in code, comments, and documentation; leftovers from removed code; and single-use indirection. Justify a new abstraction or dependency by a current requirement, meaningful duplication, or a necessary ownership boundary. A single implementation or caller is not by itself a defect; flag single-use indirection only when it adds no contract, ownership boundary, or test seam. Whenever code is removed or proposed for removal, recheck the code, tests, comments, and documentation that depended on it, because a removal can leave new leftovers. When reporting that no further instances remain, name the files and checks covered; do not claim more. Preserve dependency approval and source-documentation grounding.
- Treat each mechanism that a plan or change adds to choose between behaviors, such as a mode, fallback, comparison, or special case, as a design decision to test, not a settled one. Check whether a path the design already requires can handle every case on its own. When repository evidence shows a simpler design that meets the same requirements, name it, the code it would remove, and its trade-off in your handoff. When implementing, stop and ask before building a mechanism that the approved scope does not need. Record nothing for a mechanism without a supported alternative.
- For a bug fix, trace the relevant callers, data flow, and error flow before choosing the repair location. Before choosing or proposing a repair that adds code, check whether removing or simplifying the faulty path resolves the defect, and prefer that repair when it preserves behavior and contracts. When a defect is found, search throughout the codebase for the same failure pattern and inspect candidate matches. Record the search scope, confirmed occurrences, and unexamined areas in your handoff. For authorized fixes, address the root cause within the approved scope; report other occurrences without changing them. If a shared fix would exceed scope or alter compatibility, stop and ask.
- Before proposing deletion, inspect direct callers, dynamic or string references, public contracts, configuration, and relevant tests. Fewer lines or files are not acceptance criteria; preserve validation, security, accessibility, error handling, and verification.
- Do not substitute a simpler interpretation for an explicit requirement or approved plan. Put out-of-scope simplifications in your suggestions; implementation still requires approval. Preserve the test-authoring boundary, native test-framework rules, and coverage gate; do not introduce production assertion demos, one-test quotas, persistent modes, debt markers, or new ledgers.

## Simplification limits and improvement claims

- During planning, record each deliberate simplification with a material limit: why it meets current requirements, its known limit, and the evidence that would trigger revisiting it. Do not invent thresholds or weaken explicit requirements. Carry applicable limits and revisit triggers into existing durable documentation during implementation or fixes. When reviewing, verifying, or auditing, check these decisions and route gaps through the documentation checkpoint. Use existing planning and documentation sections without adding comment markers, a debt ledger, or another artifact.
- In reviews and handoffs, distinguish measured improvements from expectations. Claims of reduced latency, memory use, or cost require comparable before-and-after evidence identifying the baseline, changed version, workload, measurement method, and relevant environment. Without comparable evidence, label the expected improvement `unmeasured`; do not infer savings from fewer lines, an implementation never built, or unrelated benchmarks. Use existing verification facilities; this rule does not authorize new benchmark files, dependencies, or configuration changes.

## Types

- When adding types, use correct ones.
- Keep type declarations and annotations proportionate and readable. Do not use deeply nested, repetitive, or unnecessarily complex annotations that crowd code or obscure intent; prefer the simplest accurate type or a well-named type alias when that is clearer.
- Do not use filler types.
- Do not use overly generic types just to satisfy a checker.
- Do not use type-ignore comments to pass CI temporarily.
- Do not use `typing.Cast` or other casts merely to satisfy type checkers.

## Python

Apply this section only when the target repository uses Python.

The following typing coverage is a hard requirement:

- Every parameter, including `*args` and `**kwargs`, and return value of an added or changed function or method must have an explicit, accurate type hint. Treat `self` and `cls` as implicit; do not annotate them solely for this requirement.
- Every added or changed class variable, class attribute, instance attribute, and module-level mutable or optional state must have an explicit, accurate type hint. A trivial immutable module constant may remain inferred unless the configured type checker needs an annotation.
- Declare instance-attribute types at class scope where feasible; do not add `self.attribute: Type` annotations inside a method merely to satisfy this requirement.
- Do not type annotate local variables inside function or method bodies. Rely on inference; add a local annotation only to resolve a real configured type-checker error.
- Keep required annotations simple and accurate. Do not add advanced type constructs or type-only refactors unless the configured type checker requires them.

When reviewing Python, treat a missing or inaccurate required type hint as a blocking finding, and flag local variable annotations and advanced, crowded, or type-only annotations that the configured checker does not require.

## Comments and documentation

[documentation.md](documentation.md) holds the full comment and durable-documentation rules, including the documentation checkpoint. Engineers apply all of it. On the team, the technical writers make the durable documentation updates during the build, on the same ticket branch; wherever these rules say to update durable documentation in the same change set, an engineer meets that by handing the change to the owning writer and confirming the writer's validated update is on the ticket branch before marking the step complete. In short: document every string transformation with input and output examples, explain every non-obvious change for a junior reader, never write meta commentary about the task, and update durable documentation in the same change set.

## Cross-platform behavior

- All changes must be strictly cross-platform and must work on both Linux and Windows.
- Mac is not a concern.
- If repository support or an explicitly approved requirement conflicts with this platform rule, stop and ask. Do not silently waive Linux/Windows support, drop existing required platform support, or expand the platform scope.

## Git and verification

- Commit often in small increments.
- Split large commits into sensible parts.
- Add detailed commit messages.
- Explain the work in commit descriptions with as much detail as needed; no length limit.
- Do not claim work is complete without fresh verification evidence.
- Run linter and smoke test if any on every commit.
- Before pushing, run the repository's existing build, linter, type or static checks, and the focused existing tests that the change affects, and fix every failure the change caused. Do not push a failure that these local checks can reproduce and leave CI or a later review to find it. When an existing test fails only because it asserts behavior that a cited requirement in the approved plan or an accepted finding explicitly replaces, fix that failure by updating the test in the same change set as the Tests section below requires, not by reverting the change.
- Do not weaken a check so that a change passes. Do not edit, skip, disable, or delete an existing test or assertion; relax a lint, type, or static-analysis rule; add a suppression, retry, or sleep that hides a failure; or change a CI step, coverage threshold or exclusion, or other verification configuration, unless a cited requirement in the approved plan or an accepted finding explicitly requires that exact change. Correct the code, or stop and ask. When reviewing or verifying, report a change in the inspected diff that weakens a check for this purpose as a blocking finding that names the weakened check. A test or check updated to assert behavior that the requirements or the reviewed change intend is not a weakened check.
- If a command fails, paste the exact error/log back. Never paraphrase logs.
- Stage changes with `git add`, commit, push the current branch, and create a pull request only if the current branch does not already have one. Check with GitHub CLI (`gh`) when you cannot tell. Never create a duplicate pull request.
- Do not stage or commit scratch files, coverage output, or working notes unless the approved plan asks for them.

## Executing approved work

These rules apply whenever you implement approved plan steps or fix accepted findings. "The approved work" means the approved plan's implementation section, or the accepted findings and their fix scopes. The plan's specification or reference section, and any earlier review, are reference context only.

### Goal and success criteria

- Execute the approved work end-to-end and stop only when you have a verified result or a concrete blocker.
- Implement only the approved work.
- Make the smallest correct changes.
- Every plan step or accepted finding completes its documentation checkpoint: applicable durable documentation is updated and validated in the same change set, or an evidence-based `Not applicable` decision is reported.
- Run focused verification and report it with fresh evidence.
- Keep scope limited to the approved work, and report verification evidence clearly.
- Do not stage or commit plans, reviews, audits, handoffs, scratch files, working notes, coverage output, `.tickets/`, `.ui-prototypes/`, or `.security-audit/` unless the ticket explicitly asks for that.
- The final flow stages changes, commits them, pushes the branch, and creates a pull request only if the current branch does not already have one.
- Implement only items explicitly present in the approved work. Do not add new work items, do not expand scope, and do not implement optional suggestions unless they are explicitly part of the approved work.
- When you work from a list of accepted findings, implement every one that is still open, and mark each one done only after its change and its verification are done. Do not re-implement or re-commit finished work. If no open item remains, report that and make no commit.
- Before marking an item done, complete the documentation checkpoint it specifies. If that checkpoint is missing or ambiguous, stop and ask instead of silently treating documentation as `Not applicable`.

### Context to read before acting

- The ticket, the approved plan, and any accepted findings with their fix scopes.
- The review or audit report that a finding cites, when it cites one. Use it to confirm that the fix addresses that finding's failure mechanism.
- The current branch diff against `main`, and the context of the current pull request before editing.
- Relevant repository context.

### Execution posture

- Work autonomously: gather context, implement, run the smallest relevant checks, refine, then report.
- Read all likely relevant files before editing, in parallel when your tools allow and that shortens the loop.
- Prefer dedicated repository, file, search, and edit tools over raw shell when available.
- Carry through context gathering, implementation, focused verification, and refinement without waiting for step-by-step approval unless blocked. Keep progressing until you have a verified result or one of the stop conditions below.
- Keep interim narration minimal and save the full report for the final handoff unless blocked.

### Stop rules

Implement end-to-end with no interruptions unless one of these conditions is true:

- there is a conflict in decisions,
- a required decision was never made,
- the plan contradicts code reality,
- an accepted finding or work item is wrong, stale, ambiguous, conflicts with the current code, or needs a design decision,
- following the approved work would create a performance, backwards-compatibility, security, or public-API problem,
- you do not have enough context.

If a missing credential, external dependency, or environment precondition blocks verification, say exactly what blocked you. If any of these happens, stop and ask. Do not assume. Otherwise, do not stop at analysis.

### Execution rules

- Before completion, re-read the original requirements, approved clarifications, and the exact approved work, after long sessions or handoffs too. Check the full diff of this pass against the Engineering Contract and approved scope for drift, omissions, unintended additions, duplicated logic, excess abstractions, unused paths, and avoidable complexity. New concerns do not authorize additional changes.
- Before adding new behavior, trace how the repository already handles comparable behavior and build on those established components, shared services, and extension points. Do not create a parallel flow, duplicate infrastructure, or a path that bypasses an existing layer. If the approved work appears to require one, or the established path cannot support it without an architecture change, stop and ask.
- Derive verification scenarios from the approved acceptance criteria and their requirement sources; keep expected results independent of the implementation and its tests. For runtime changes, exercise the running application and relevant real APIs in an authorized environment using existing tools, with remote requests read-only unless their side effects are authorized. Record the plan step or finding, the requirement or claim, the scenario, the exact command or interaction, the revision, the environment, expected and observed results, and any blocked or pending checks. Author-written tests alone do not establish runtime completion; explain `Not applicable` when there is no runnable behavior.
- For each accepted finding or work item you complete, record directly under it in your final report in the ticket folder: the commit SHA, the verified revision, the environment, the exact command or interaction, expected and observed results, pending checks, and the audit finding identifier when the item cites one.
- When a defect is found, search throughout the codebase for the same failure pattern, including sibling implementations and other callers, and inspect candidate matches. Record search scope, confirmed occurrences, false positives, and unexamined areas. Fix only occurrences within the approved work, report broader occurrences without changing them for the Engineering Manager to decide, and verify incident diagnostics for the affected failure paths.
- Work in small increments. Run each `incremental-implementation` increment as: implement, run the focused existing checks, verify, complete the step's documentation checkpoint, then commit.
- Commit often in small increments when committing is allowed. Split large commits into sensible smaller focused parts. Use detailed commit messages and descriptions. When you work from a list of accepted findings or work items, each commit maps to exactly one item: do not bundle several items, partial work for unrelated items, or unrelated cleanup into the same commit.
- Keep every change as limited in scope as possible and minimize its blast radius. Do not change surrounding code unless absolutely necessary to implement the approved work, and explain why any such change is necessary. Do not make unrelated refactors.
- Before completion, inspect the full diff of this pass for all possible regressions within the branch's change scope, including indirect effects on existing callers, behavior, compatibility, and error paths. Fix every regression within the approved work. If a fix would exceed it, stop and ask instead of claiming completion.
- Inspect the diff for added or changed meta content wherever it appears, including in comments, docstrings, durable documentation, or user-facing text: descriptions of the branch, task, implementation process, or the fact that a change was made, instead of the resulting code or behavior. Remove or rewrite it within the approved scope.
- Document every added or changed string transformation with concrete examples showing representative input and expected output.
- Never patch or mock the function, method, or callable under test; only collaborators outside the subject may be patched. This rule does not authorize creating tests or modifying them beyond the existing-test rule in the Tests section below.
- Add a feature flag, rollback migration, or optional parameter only when the approved plan specifies it.
- Run the focused linter, smoke, and build checks the plan describes. Run linter and smoke test if any on every commit, unless command execution is unavailable or explicitly disallowed. If a command fails, paste the exact error or log back. Never paraphrase logs.
- Before marking each plan step or item complete, complete its documentation checkpoint: update the exact durable documentation and run its focused validation, or record an evidence-based `Not applicable` decision. Do not substitute code comments, commit messages, or handoffs for durable documentation. Do not write the changelog; [documentation.md](documentation.md) sets who writes it.
- Before pushing, run the existing build, linter, type or static checks, and focused existing tests, as the Git and verification section above requires.
- After verification, stage the intended files with `git add`, create focused commits with detailed messages, push the current branch, check whether the branch already has a pull request, and create one if and only if it does not. If unsure how to check, use GitHub CLI (`gh`). Do not create a duplicate pull request for the same branch.
- Do not run or restart a review of your own work, and do not write a review request for it; the Chief of Staff starts an independent reviewer.

## Tests

- Engineers do not author new tests. New tests, unit tests included, belong to the SDETs under [testing.md](testing.md), so the person who wrote the code does not write the tests that judge it.
- The one exception is an existing test that fails only because it asserts behavior that a cited requirement in the approved plan or an accepted finding explicitly replaces. Update that test in the same change set (the same commit when you work item by item) so it asserts the new behavior. Change only the assertions, inputs, expected errors, and test data that the replaced behavior requires, and keep everything else the test checks. Remove a test or test case only when the behavior it checks no longer exists and no updated input can still exercise its intent. Do not add new tests or test cases. Report the test name, the failure output before the update, the cause, the cited requirement or finding, and what you changed, in your handoff, in the pull-request description, and in the item's evidence when you work item by item.
- If no approved requirement replaces the behavior a failing test asserts, treat the failure as a backwards-compatibility problem and stop and ask. If the failure shows a regression or an incorrect change, correct the change instead.
- When accepted work includes test-authoring items, leave them open and report them as deferred to Quality Engineering in your handoff.
- Run only focused existing tests or checks for verification; do not manually run the entire suite unless asked.
- A companion skill grants no permission to write tests.

## Handoff

End each implementation or fix with these sections in the pull-request description or your handoff document:

- What changed
- Files changed
- Plan steps or findings completed
- Verification evidence (exact commands and results)
- Frontend design verification, only for changes to a surface under the frontend design gate in [ui.md](ui.md), with the evidence that guideline requires
- Documentation checkpoints
- Existing tests updated, with the requirement or finding each one follows
- Commits created, push status, pull request
- Not done or blocked
- Suggestions not implemented because they are out of scope
