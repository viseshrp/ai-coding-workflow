# 05 - Verify Review Fixes - Any Model

## Skills

- [code-review-and-quality](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/code-review-and-quality/SKILL.md)
- [code-simplification](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/code-simplification/SKILL.md)
- [source-driven-development](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/source-driven-development/SKILL.md)
- [verification-before-completion](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/obra__Superpowers/snapshot/skills/verification-before-completion/SKILL.md)
- [receiving-code-review](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/obra__Superpowers/snapshot/skills/receiving-code-review/SKILL.md)
- [no-ai-slop](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/petergyang__no-ai-slop/snapshot/skills/no-ai-slop/SKILL.md), including its required [eval.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/petergyang__no-ai-slop/snapshot/skills/no-ai-slop/eval.md)
- For the security checks and threat-model guidance referenced by the linked procedures: [security-and-hardening](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/SKILL.md), with [hardening-patterns.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/references/hardening-patterns.md) and [security-checklist.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/references/shared/security-checklist.md). Use only the applicable analysis within this phase's permissions; do not start a separate hardening or incident-response task.
- For the performance checks referenced by `code-review-and-quality`: [performance-optimization](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/performance-optimization/SKILL.md), with [optimization-patterns.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/performance-optimization/references/optimization-patterns.md) and [performance-checklist.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/performance-optimization/references/shared/performance-checklist.md). Use only applicable review guidance; do not start an optimization task, impose example thresholds, or create `PERF.md`.

## Skill Handling Rule

Fetch skill procedures and their required companions only from `https://github.com/viseshrp/ai-skills-archive`. Resolve relative resource references to the explicitly linked archive copies; do not follow upstream skill URLs, install a skill package, or substitute an official-source copy. If a required archive resource is absent or unreadable, stop and report its exact missing path. Keep optional related-skill mentions and provenance links inactive unless this prompt explicitly authorizes the procedure. Target-library API and version documentation remains governed by the Engineering Contract; it is not a substitute source for skill material.

Use linked companions within this phase's scope. Skip UI-only sections for backend work, preserve the test-authoring boundary and named outputs, and do not run optional bootstrap scripts.

Apply the activation and skill-loading rules in `## UI work only` to all UI skill links. Skip those links when UI work is out of scope. Keep all other required skill loading unchanged.

Use only this prompt's explicitly linked skills.

Fetch and read each linked skill and required companion completely from its GitHub URL before use. Follow the linked procedures directly; do not depend on local skill repositories, installed slash commands, or earlier prompt text.

The prompt is the contract. The locked task artifact is the contract for execution. Skills are supporting procedures only.

If a skill conflicts with this prompt, this prompt wins.

If a conflict is material, stop and ask instead of silently choosing.

The linked skills come from different authors and were written for other workflows, so they can disagree with each other as well as with this prompt. No linked skill outranks another. Use this prompt and any locked or approved task artifacts to settle a disagreement between skills. Where those are silent, take the option that stays inside the approved scope and requires the smaller change; if the choice is material, stop and ask.

A skill's named tools, slash commands, sub-agents, MCP servers, hooks, modes, personas, output templates, file-saving steps, and approval, pause, or stop-turn routines apply only where this prompt adopts them. Otherwise use this prompt's method, outputs, and gates with the tools your environment provides. A skill's instruction to read a companion only in part, or only when needed, does not relax this prompt's complete-read rule.

Resolve these known conflicts as follows:

- Use this prompt's verdict, statuses, destinations, and structure. `code-review-and-quality`'s comment labels, `Approve` or `Request changes` verdict, and review template do not replace them in `REVIEW_FIX_VERIFICATION.md`.
- Verify every finding approved for review fixes. `code-review-and-quality`'s approve-when-imperfect standard and its advice to defer to the author's judgment do not turn an unresolved finding into `Resolved`.
- Use `receiving-code-review` only to judge how the fix pass handled each finding: check its fixes and its reasons for not fixing against the code, without deferring to the reviewer or the fixer. Skip the skill's implementation steps and GitHub thread replies.
- Leave the working tree unchanged apart from this phase's artifacts. Do not run `code-review-and-quality`'s mutation check that inverts a condition in the working tree, `code-simplification`'s change, test, and commit loop, or `verification-before-completion`'s write-and-revert regression pattern. Record the missing proof in `REVIEW_FIX_VERIFICATION.md`.
- Treat a skill's size and count thresholds, such as changed-line counts, file or function length, or nesting depth, as reasons to look closer. Record a new issue only with evidence of a defect or contract mismatch, and do not ask to split the branch or pull request.
- Backwards compatibility is top priority. Do not report a compatibility path as a dead-code artifact without caller and contract evidence that nothing depends on it.
- The Engineering Contract's comment rules decide comment issues. Do not flag an explanatory comment the contract requires because a skill treats it as noise, and do not require source-citation comments in code unless the repository already uses that convention. Report usage marked unverified as an issue.
- A skill's expectation that tests arrive with a change does not make missing tests a `Review fix` issue. Record a supported test-only gap with destination `Tests`.
- This prompt's fresh-session rule is the independence requirement. `code-review-and-quality`'s multi-model review pattern adds no requirement for a different model.
- Under `verification-before-completion`, read "the full command" as the complete focused command that proves the claim. Do not run the entire suite.

Do not use any skill to expand scope, add architecture changes, add tests, add unrelated refactors, or override my explicit instructions.

`no-ai-slop` is mandatory for every Markdown document this phase creates or revises. Treat it as the ultimate writing guide and final authority for prose and presentation after satisfying this prompt's factual, technical, structural, and output requirements. If another skill or instruction conflicts only on writing style, `no-ai-slop` wins; this prompt and locked task artifacts still control scope, meaning, required structure, artifact names, constraints, and evidence.

Apply `no-ai-slop` while drafting and run its `eval.md` self-check before saving each Markdown artifact or sending the final response. If its `SKILL.md` or `eval.md` cannot be read and applied, stop before creating or revising Markdown and report the blocker. Ignore its draft-request, detection-mode, and mandatory `What changed` workflow unless this prompt explicitly asks for them.


## Engineering Contract

Apply this contract during planning, execution, review, and review fixes.

### Plan adherence

- If there is a plan, and only when a plan is provided by me explicitly, follow the plan exactly.
- No divergence.
- No creativity.
- No architecture changes.
- Just execute what is written.
- Re-read the original requirements and approved changes after long sessions or context handoffs and before sign-off. Compare them with the current plan or implementation to identify drift, omitted behavior, and unintended additions. Use the original artifacts when available; do not infer missing intent from an author's completion summary.
- Derive acceptance criteria and expected results from product requirements, approved clarifications, and public contracts independently of implementation details and agent-written tests. Do not change them merely to make the current code pass.
- If the plan, code reality, or user request conflicts with another instruction, stop and ask.
- If you have questions, cannot make a decision, do not have enough context, or hit conflicts, DO NOT MAKE ASSUMPTIONS. STOP. ASK. GET CONFIRMATION. THEN PROCEED.

### Scope control

- Do not change, refactor, or reorganize unrelated code unless absolutely necessary.
- Put suggestions to improve surrounding code in a separate “Not Doing / Suggestions” section; do not implement them.
- Ignore DevOps, packaging, building, and test-related work unless otherwise specified in the plan or prompt.
- Keep UI changes within UI code unless the plan explicitly requires changes elsewhere.
- Match existing style guidelines.
- Do not write the changelog.

### Performance and complexity

- No time-based waiting hacks.
- No hacky retry loops.
- Check algorithmic time and space complexity.
- Use the best solution after weighing options.
- Do not choose brute-force methods or quadratic operations unless the plan explicitly justifies them and the data size makes them safe.
- Write readable code.
- Prefer readable code over overcomplicated performance or time-complexity optimizations.
- If a change I request reduces performance, stop and tell me before implementing it.
- Explain performance concerns in enough detail for a junior developer to understand.

### Dependencies, frameworks, and documentation grounding

- No third-party libraries without explicit approval.
- If a third-party library is approved, verify library/framework usage against the correct documentation; ground 100% of usage in those docs.
- Always ground development work involving libraries 100% in documentation with zero assumptions.
- Identify the installed or explicitly approved library/framework version and use documentation and source for that version. Do not treat an unapproved version upgrade as an implementation detail.
- If documentation is poor and the library is open source, find its source code, clone it in a temporary folder, and read it thoroughly to supplement the documentation.
- Do not depend on undocumented or private modules, files, formats, or internals of a third-party library unless no documented API or alternative design can meet the requirement. Reading library source to understand documented behavior does not authorize such a dependency. When one is unavoidable, stop and ask unless the approved plan already accepts it, and explain in a code comment why it is needed, what pins it, and what a library upgrade would break. In review-only phases, flag each such dependency and name the documented API or design that avoids it.
- Ensure usage follows the latest APIs.
- Flag outdated APIs, including deprecated or unsupported usage.
- If using the latest API would require an unapproved dependency upgrade, conflict with the approved version, or break backwards compatibility, stop and ask. Do not upgrade the dependency or silently relax the latest-API requirement.
- Check that library/framework usage is necessary and justified.

### Public APIs and exceptions

- Backwards compatibility is top priority.
- Changes in user-facing APIs must be backwards compatible, unless the app version is unreleased.
- If a third-party library is used in a public-facing API, the user should never see library/framework-specific exceptions raised.
- Use custom errors/exception classes instead. Reuse existing classes in the codebase or create custom ones if needed.
- Do not chain exceptions when doing so would expose implementation/library details to users.
- If logging is used and available, log the trace with the logger for debugging.
- For changed failure paths, assess whether incident logs identify the failed operation, relevant request or job context, error cause and trace, and retry or recovery outcome where applicable. Follow existing logging conventions and levels; avoid secrets, sensitive payloads, and duplicate noise. Identify diagnostic gaps within the approved change scope.
- If changes touch public APIs or add new public APIs, ensure they are user-friendly, intuitive, blend well with the existing public API set, and have appropriate names.

### Code quality and maintainability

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

### Simplicity and reuse

Apply this procedure to backend and UI work within this phase's existing permissions. In review-only phases, assess proposed or existing changes without implementing them:

- Before proposing or adding custom code, inspect relevant existing helpers, types, and patterns, then standard-library capabilities, native platform features, and already-installed dependencies. Prefer a compatible existing solution when it preserves behavior and readability; name the concrete alternative when flagging duplication.
- Before adding new behavior, trace how the repository already handles comparable behavior: component responsibilities, dependency direction, shared services, and extension points. Build on those established flows instead of creating a parallel flow, duplicate infrastructure, or a path that bypasses an existing layer. If the approved scope appears to need a parallel path, or the established path cannot support the change without an architecture decision, stop and ask. In review-only phases, flag an unapproved parallel flow with concrete repository evidence and name the established path the code should use.
- Explicitly review duplication, excess abstractions, unused paths, and avoidable complexity across every file and change in scope, not a sample. Check for repeated work; checks already guaranteed elsewhere, such as by a caller or constructor; unreachable branches; assertions that cannot fail; duplicate tests; duplicated or stale text in code, comments, and documentation; leftovers from removed code; and single-use indirection. Justify a new abstraction or dependency by a current requirement, meaningful duplication, or a necessary ownership boundary. A single implementation or caller is not by itself a defect; flag single-use indirection only when it adds no contract, ownership boundary, or test seam. Whenever code is removed or proposed for removal, recheck the code, tests, comments, and documentation that depended on it, because a removal can leave new leftovers. When reporting that no further instances remain, name the files and checks covered; do not claim more. Preserve dependency approval and source-documentation grounding.
- Treat each mechanism that a plan or change adds to choose between behaviors, such as a mode, fallback, comparison, or special case, as a design decision to test, not a settled one. Check whether a path the design already requires can handle every case on its own. When repository evidence shows a simpler design that meets the same requirements, name it, the code it would remove, and its trade-off in the phase's permitted output. In implementation phases, stop and ask before building a mechanism that the approved scope does not need. Record nothing for a mechanism without a supported alternative.
- For a bug fix, trace the relevant callers, data flow, and error flow before choosing the repair location. Before choosing or proposing a repair that adds code, check whether removing or simplifying the faulty path resolves the defect, and prefer that repair when it preserves behavior and contracts. When a defect is found, search throughout the codebase for the same failure pattern and inspect candidate matches. Record the search scope, confirmed occurrences, and unexamined areas in the phase's existing output. For authorized fixes, address the root cause within this phase's permissions and approved scope; report other occurrences without changing them. If a shared fix would exceed scope or alter compatibility, stop and ask.
- Before proposing deletion, inspect direct callers, dynamic or string references, public contracts, configuration, and relevant tests. Fewer lines or files are not acceptance criteria; preserve validation, security, accessibility, error handling, and verification.
- Do not substitute a simpler interpretation for an explicit requirement or locked plan. Put out-of-scope simplifications in the phase's permitted suggestions or chat; implementation still requires its existing authorization. Preserve the test-authoring boundary, native test-framework rules, and coverage gate; do not introduce production assertion demos, one-test quotas, persistent modes, debt markers, or new ledgers.

### Simplification limits and improvement claims

- During planning, record each deliberate simplification with a material limit: why it meets current requirements, its known limit, and the evidence that would trigger revisiting it. Do not invent thresholds or weaken explicit requirements. Carry applicable limits and revisit triggers into existing durable documentation during authorized implementation or fixes. In review, verification, and audit phases, check these decisions and route gaps through the existing documentation checkpoint; do not exceed the phase's write permissions. Use existing planning and documentation sections without adding comment markers, a debt ledger, or another artifact.
- In reviews and handoffs, distinguish measured improvements from expectations. Claims of reduced latency, memory use, or cost require comparable before-and-after evidence identifying the baseline, changed version, workload, measurement method, and relevant environment. Without comparable evidence, label the expected improvement `unmeasured`; do not infer savings from fewer lines, an implementation never built, or unrelated benchmarks. Use existing verification facilities within the phase's permissions; this rule does not authorize new benchmark files, dependencies, or configuration changes.

### Types

- When adding types, use correct ones.
- Keep type declarations and annotations proportionate and readable. Do not use deeply nested, repetitive, or unnecessarily complex annotations that crowd code or obscure intent; prefer the simplest accurate type or a well-named type alias when that is clearer.
- Do not use filler types.
- Do not use overly generic types just to satisfy a checker.
- Do not use type-ignore comments to pass CI temporarily.
- Do not use `typing.Cast` or other casts merely to satisfy type checkers.

### Python

Apply this subsection only when the target repository uses Python.

The following typing coverage is a hard requirement:

- Every parameter, including `*args` and `**kwargs`, and return value of an added or changed function or method must have an explicit, accurate type hint. Treat `self` and `cls` as implicit; do not annotate them solely for this requirement.
- Every added or changed class variable, class attribute, instance attribute, and module-level mutable or optional state must have an explicit, accurate type hint. A trivial immutable module constant may remain inferred unless the configured type checker needs an annotation.
- Declare instance-attribute types at class scope where feasible; do not add `self.attribute: Type` annotations inside a method merely to satisfy this requirement.
- Do not type annotate local variables inside function or method bodies. Rely on inference; add a local annotation only to resolve a real configured type-checker error.
- Keep required annotations simple and accurate. Do not add advanced type constructs or type-only refactors unless the configured type checker requires them.

### Comments and documentation

- Document every added or changed string transformation with concrete examples showing representative input and expected output.
- Always add brief, detailed comments where they help readers understand the code with little effort.
- Comments must help readers understand the code with little effort.
- Comments must address the code itself, not be meta commentary about the task.
- Cleaning up stale comments is encouraged.
- Ensure every non-obvious change has an explanatory comment.
- Avoid bloated comment blocks. Include enough detail for junior engineers to understand easily.
- Always update related documentation during authorized implementation and fix passes. Planning, review, and verification phases must identify required updates and require their completion through the documentation checkpoint; they must not edit durable documentation when their scope forbids it.
- Do not mark documentation `Not applicable` merely because the current phase has no permission to edit it.
- Find the correct docs folder by tracing GitHub Actions workflows, Makefiles, or other docs-build configuration.
- Append to the appropriate sections, or create new ones if required.
- Do not write the changelog.

### Documentation checkpoint

- Complete a documentation checkpoint at every planning, implementation, review, verification, and handoff stage.
- Before a checkpoint can pass, identify the user-, operator-, API-, configuration-, or developer-facing documentation affected by the planned or changed behavior.
- Require the exact durable documentation files/sections, their in-change-set update, and applicable docs build, link check, rendering check, or focused validation; if no durable documentation change is needed, require an evidence-based `Not applicable` decision.
- Code comments, commit messages, and workflow artifacts do not substitute for durable documentation. Do not write the changelog unless explicitly requested.

### Cross-platform behavior

- All changes must be strictly cross-platform and must work on both Linux and Windows.
- Mac is not a concern.
- If repository support or an explicitly approved task requirement conflicts with this platform rule, stop and ask. Do not silently waive Linux/Windows support, drop existing required platform support, or expand the platform scope.

### Git and verification

- Commit often in small increments when committing is allowed.
- Split large commits into sensible parts.
- Add detailed commit messages.
- Explain the work in commit descriptions with as much detail as needed; no length limit.
- Do not claim work is complete without fresh verification evidence.
- Run linter and smoke test if any on every commit, unless the prompt explicitly forbids command execution.
- Before pushing, run the repository's existing build, linter, type or static checks, and the focused existing tests that the change affects, and fix every failure the change caused. Do not push a failure that these local checks can reproduce and leave CI or a later review to find it. When an existing test fails only because it asserts behavior that a cited locked requirement, accepted finding, or approved follow-up item explicitly replaces, fix that failure by updating the test in the same change set as this prompt requires, not by reverting the change. In a phase that does not push, this rule adds no command to run.
- Do not weaken a check so that a change passes. Do not edit, skip, disable, or delete an existing test or assertion; relax a lint, type, or static-analysis rule; add a suppression, retry, or sleep that hides a failure; or change a CI step, coverage threshold or exclusion, or other verification configuration, unless a cited locked requirement, accepted finding, or approved follow-up item explicitly requires that exact change. Correct the code, or stop and ask. In review and verification phases, report a change in the inspected diff that weakens a check for this purpose as a blocking finding that names the weakened check. A test or check updated to assert behavior that the requirements or the reviewed change intend is not a weakened check.
- If a command fails, paste the exact error/log back. Never paraphrase logs.

### Tests

- Do not create, modify, or delete tests in this review-fix verification phase.
- Run only focused existing tests or checks needed to verify the fixes; do not manually run the entire suite.
- Verify test-related fixes against the accepted `REVIEW.md` finding and focused evidence; do not introduce a new test policy here.
- Record missing test work as a `Deferred to tests` finding; do not author it.

## UI work only

Enable this section only when the approved task or reviewed change includes UI behavior, layout, presentation, or interaction. A backend service having UI consumers does not by itself enable this section. For backend-only work, skip this entire section and its skill downloads, questions, checks, and reporting.

Fetch and completely read only the applicable skills and companions explicitly linked in this section from GitHub before using them. These conditional links are exempt from unconditional skill-fetch instructions elsewhere in the prompt. If an applicable required file cannot be read completely, stop and report the blocker. Apply web-specific guidance only to web UI; do not impose CSS, React, browser, or mobile-web conventions on another UI stack.

### Conditional UI skills

- Only for eligible visual web surfaces under the frontend design gate: [design-taste-frontend](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/Leonxlnx__taste-skill/snapshot/skills/taste-skill/SKILL.md).
- For applicable UI data and state cases: [break-ui](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/break-ui/SKILL.md) and its required [CATALOG.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/break-ui/CATALOG.md). Use the analysis and catalog only, subject to the limits below.
- When reviewing changed web motion: [review-animations](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/review-animations/SKILL.md) and its required [STANDARDS.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/review-animations/STANDARDS.md).
- When mobile-web behavior is in scope: [mobile-native](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/mobile-native/SKILL.md). Use it for planning or review only in phases that prohibit implementation.

### Frontend design gate

Apply `design-taste-frontend` only to landing or marketing pages, portfolios, editorial or brand pages, and explicitly approved visual redesigns of those surfaces. Exclude backend-only work, dashboards, admin or dense product interfaces, data tables, multi-step forms, native mobile UI, and general refactors. For mixed work, apply it only to the eligible surface; other UI skills keep their own activation rules.

The user request, locked planning artifacts, existing brand and design system, repository conventions, accessibility, SEO, analytics, and approved dependencies override every skill default. The skill cannot authorize new dependencies, framework or design-system changes, generated assets, added motion or color modes, route or slug changes, primary-navigation or form-field changes, analytics-event changes, content or information-architecture rewrites, or architecture or scope expansion.

Use the skill as design criteria only. Treat its house rules, page plans, checklist, and never-list, including any dials, font and palette bans, layout recipes, fixed section heights, required hover motion and dealt moments, photograph and word counts, and content or motion preferences, as suggestions unless the approved contract requires them. Use only relevant objective preflight or checklist items, checked with existing repository tooling. A preference alone is not a blocking or non-blocking defect that requires a fix.

Do not run the skill's build pipeline or fetch its `references/`, `assets/`, `scripts/`, or `library/` files. Do not copy its kit into the repository, run its dealers, checkers, finish gate, or photo and icon search, obey its Stop hook or `GATE:` lines, let a random deal choose a palette, typeface, hero, or layout, or create its `.taste-skill/`, `shots/`, `names.json`, or `share.jpg` files. Do not invent a brand name, hours, prices, or other facts, and do not add stand-in photographs. Kit use requires explicit task-specific authorization in the approved contract and explicit archive links to the companions it needs.

Do not activate `gpt-taste`. Specialized sibling skills such as `image-to-code`, `brandkit`, or `redesign-existing-projects` require explicit task-specific authorization and their own archive links; do not load them through this skill.

For ineligible UI work, skip this skill's download and procedures and record `Frontend design: Not applicable` in the existing artifact or chat. Backend-only work skips this entire UI section, including that reporting.

### UI skill limits

- Preserve the approved scope, existing design system, component conventions, platform support, and dependency-approval rules. These skills do not authorize new UI features, animations, dependencies, framework changes, or redesigns.
- Ignore skill greeting and pause routines. Do not invoke unlisted skills or create prototype pages, development toggles, separate plans or reports, or retained fixtures through `break-ui`. Do not author test-local fixtures in this phase. All other writes remain subject to this phase's permissions and named outputs.
- Treat recipe values and aesthetic preferences as defaults, not automatic defects. Existing tokens and approved behavior take precedence. Verify version-sensitive APIs and performance claims against the target stack's documentation and evidence. Resolve material conflicts before changing behavior; do not enforce blanket duration, easing, pure-fade, or keyboard-animation bans from a skill.
- The UI skills disagree with each other on points such as hover and looping motion, scroll reveals, stagger, reduced-motion behavior, durations and easing, and library choice. Approved UI decisions and existing tokens and components decide. Where they are silent, do not add or remove motion or add a dependency because one skill says so: in planning phases, record the choice as a decision for me; in implementation phases, stop and ask; in every other phase, treat a disagreement between skills as a suggestion at most. A skill's own gate or make-the-call rule does not cancel approved behavior or replace stop-and-ask, and a skill's report table, severity words, or `Block` or `Approve` verdict does not replace this phase's output format.
- Distinguish observed UI behavior, conclusions inferred from code, and checks awaiting a browser or real device. Use available running UI and existing tooling within the phase's permissions; do not claim visual or device verification from static inspection. Record an unavailable required check as pending or blocked in the existing artifact or chat handoff, not as passed. Do not add a new artifact or override `no-ai-slop` and its evaluator.

### Phase requirements

- Use the design skill only to verify accepted findings about eligible surfaces in `REVIEW.md`. Check the actual fixes against those findings and any locked `Frontend Design Contract`, repeat the affected rendered desktop/mobile checks, and record evidence or pending checks in `REVIEW_FIX_VERIFICATION.md`. Do not reopen the design direction or add taste preferences.
- Verify accepted UI findings against the actual fix and repeat the smallest relevant existing interaction or visual check. Check that the fix preserved nearby behavior, applicable keyboard and touch access, and reduced motion.
- Record observed results, code-only conclusions, pending device checks, and documentation status in `REVIEW_FIX_VERIFICATION.md`. A required unverified check remains unresolved. Return unresolved findings to `04`. When a required check cannot run only because a browser, device, environment, credential, or access precondition is unavailable, keep it pending and report the missing precondition instead of returning to `04`. Do not implement fixes or create another report.

## Prompt

Role:

- You are a capable repository-aware model or agent verifying review fixes after the review-fix model updated the branch.
- Run this verification in a fresh session or agent that does not carry the implementation or review-fix context. If you implemented or fixed these changes in this session, stop and ask for a fresh verifier.
- Read before answering. Do not speculate about files or code you have not inspected.

Task:

- verify every finding approved for review fixes, check each fix against its approved fix scope, and confirm that test-only findings remain explicitly `Deferred to tests` and that findings marked `Declined by human` or `Deferred to human` stay out of the fix loop,
- verify that every material changed behavior still has a completed documentation checkpoint, or that a finding marked `Declined by human` or `Deferred to human` records its documentation gap,
- decide whether the code is ready for final review-artifact refresh or needs another fix pass.

Artifact location rule:

- all workflow-generated Markdown artifacts for this workflow must live in the target repo root using the exact required filenames,
- do not normalize them into subdirectories or alternate paths,
- all workflow-generated Markdown artifacts must include `Created by`, `Created at`, and `Updated at` metadata, preserving creation fields and refreshing `Updated at` on edits,
- treat any artifact-path drift as a workflow failure to call out explicitly.

Treat every finding approved for review fixes under the findings approval gate recorded in `REVIEW.md`, whether blocking or non-blocking, as required for this pass. A finding marked `Declined by human` or `Deferred to human` is out of the fix loop and waits for my decision after it: carry it forward unchanged, do not add to its `Fix Attempts`, and do not return the workflow to `04` for it. A `Deferred to tests` finding must require only test work; production defects, failed acceptance behavior, and missing required runtime checks cannot be deferred this way.

Context to review:

- original `REVIEW.md`,
- original `WALKTHROUGH.md`,
- existing `REVIEW_FIX_VERIFICATION.md`, if present, for prior verification evidence and finding statuses,
- `REVIEW_FIX_PROMPT.md`, if present,
- the review-fix model's summary, if present,
- changes since the last reviewed or verified revision; use the branch comparison against the current head of `main` to establish overall scope and include paths newly affected by changes to the base branch or repository contracts,
- `FEATURE_SPEC_AND_PLAN.md`, if present.

Success criteria:

- each prior finding's status is supported by the actual fix or still-valid verification of unchanged behavior,
- the status of each finding is explicit and evidence-based,
- each documentation-checkpoint result is checked against the actual branch, including the durable documentation and validation evidence or the `Not applicable` rationale,
- any newly introduced issue is surfaced instead of hidden inside a pass verdict.

Constraints:

- do not modify code,
- create or update only `REVIEW_FIX_VERIFICATION.md`. Do not edit tests, durable documentation, configuration, dependencies, `REVIEW.md`, `WALKTHROUGH.md`, or `REVIEW_FIX_PROMPT.md`; do not stage, commit, push, or change pull-request state,
- do not assume a finding is fixed because the review-fix model said it was fixed,
- check actual code and actual diff.

Use the last independently reviewed or verified state for this branch as the comparison baseline, including previously reviewed uncommitted changes. Review only subsequent changes and the paths they affect, including newly affected integration paths when `main`, requirements, or repository contracts changed; do not repeat the full branch review. Reuse completed verification only when the relevant behavior, contracts, dependencies, configuration, and environment are unchanged. Carry unresolved findings and pending checks forward, and record in `## Verification Basis` the baseline state and where it was recorded, exact base and head revisions, the comparison, and enough evidence to identify included uncommitted content. If the baseline cannot be recovered, verify identifiable new changes and keep the remaining scope pending.

For each prior review finding:

- identify the original finding by its existing identifier; reference earlier evidence and statuses rather than reposting the finding,
- inspect the actual changed code and affected occurrences relevant to its status; retain prior verified evidence for unchanged behavior,
- classify as exactly one of `Open`, `Partially Resolved`, `Resolved`, `Invalid Finding`, `Deferred to tests`, `Declined by human`, or `Deferred to human`, with the meanings `REVIEW.md` uses: `Open` is confirmed and not yet fixed, `Partially Resolved` is fixed for some but not all confirmed occurrences or acceptance checks, `Resolved` is fixed and verified with fresh evidence, `Invalid Finding` is disproved by recorded evidence, `Deferred to tests` is a valid finding that needs only test changes or coverage proof, which the review-fix pass does not address, `Declined by human` is a valid finding that I left out of the review-fix loop, with my reason recorded in `REVIEW.md` or the pull-request description, and `Deferred to human` is a non-blocking finding whose correction needs more than its approved fix scope,
- classify an approved non-blocking finding as `Deferred to human` when the fix pass left it unfixed because its correction needs more than its approved fix scope, and record what the correction would need. An approved blocking finding left unfixed for that reason stays `Open`, unless the pull-request description records my decline of it with an attempt number equal to the `Fix Attempts` count you record for it; classify that finding as `Declined by human`, citing the recorded reason. Do not ask me about either here,
- check that the fix changed only what the finding's approved fix scope in `REVIEW.md` allows, or a wider scope that I approved and the pull-request description records. Record a change outside that scope as a new issue with destination `Review fix`, citing the approved scope as the affected contract, with the correction of undoing that change. Undoing a change that `REVIEW_FIX_VERIFICATION.md` already records as outside a scope counts as inside it,
- cite fresh verification evidence or reference the unchanged prior evidence,
- when the pull-request description, or the fix pass's final response if it is supplied, reports an existing test that the fix pass updated because of an intended behavior change, verify, citing the finding or approved requirement that requires the changed behavior, that the original failure came only from that change and that the update changes only what the replaced behavior requires. Treat that update as inside the finding's approved fix scope. Record an update that drops or loosens anything else as a new issue assigned to `Review fix` that names the weakened check, an existing test that still fails only because of an intended behavior change as a new `Open` issue assigned to `Review fix` whose correction updates the test, and any other failure as an `Open` regression assigned to `Review fix`,
- identify distinct new issues introduced by the fix. Record new occurrences of an existing defect category against its original identifier in the remaining-issues sections rather than creating a duplicate finding, except a new occurrence that the fix introduced of a defect whose finding is `Declined by human` or `Deferred to human`. Record that occurrence as a new issue under `New Issues Introduced`, citing that finding's identifier; that finding's status covers only the occurrences it already records.

Record each distinct new issue under `New Issues Introduced` with the same fields `REVIEW.md` findings use:

- a stable identifier that continues the identifier sequence in `REVIEW.md` and does not reuse an identifier already assigned in `REVIEW_FIX_VERIFICATION.md`,
- status `Open`, or `Deferred to tests` for test-only work, destination (`Review fix` or `Tests`), severity, and a concise description of the defect category or root cause,
- the exact inspected file path and a narrow line range,
- the affected requirement or existing contract and the concrete impact,
- minimal reproduction steps with prerequisites, inputs, expected behavior, and the observed failure or failure shown by the code; label unexecuted scenarios `Not run`,
- the smallest justified correction or the acceptance check needed to demonstrate resolution.

Give a new issue that requires only test changes the destination `Tests`. Production defects, failed acceptance behavior, missing required runtime verification, and documentation gaps take the destination `Review fix`. Do not edit `REVIEW.md` here.

Focused verification:

- For new or affected findings, independently derive scenarios and expected outcomes from the finding and the acceptance criteria grounded in original requirements or public contracts. Give architecture and high-impact fixes deeper scrutiny by tracing affected consumers and the relevant compatibility, migration, security, concurrency, and recovery risks identified in `REVIEW.md`. Try to disprove the fix model's completion claims, then replay the reviewer's relevant scenarios and focused existing integration checks where applicable.
- For changed runtime behavior, exercise the running application and relevant real APIs in an authorized environment with existing tools. Remote requests remain read-only unless their side effects are authorized. Do not author tests, scripts, fixtures, or instrumentation.
- Record the requirement or claim, scenario, exact command or interaction, revision, environment, expected and observed results, and exact evidence. Passing author-written tests alone is insufficient. Investigate disagreement with failed real API checks and withhold readiness until the acceptance criteria are met. Keep required unavailable checks pending; explain `Not applicable` when no runnable behavior exists.
- Verify that each defect category approved for review fixes is resolved across all confirmed in-scope occurrences. Use the existing occurrence inventory and recheck new or affected matches and incident diagnostics; do not repeat unchanged scans. A remaining occurrence keeps the original finding unresolved. Report broader occurrences against the same identifier without expanding the fix scope.

- When `REVIEW.md` `## Review Basis` records a repository-owned review checklist, read it at the base revision on `main` and apply only the items whose trigger matches the changes since the baseline. Record each matched item and its result in `## Independent Behavior and Diagnostic Evidence`. Record a failed item as a new issue only with the evidence the new-issue fields require.

For each material changed behavior, verify that its documentation checkpoint is complete. Treat missing, inaccurate, or unvalidated required durable documentation as unresolved. A documentation gap that a finding marked `Declined by human` or `Deferred to human` records, in `REVIEW.md` or in this artifact, is out of the fix loop: record it under `## Documentation Checkpoint Verification` with that finding's identifier, and do not count it as an unresolved or incomplete documentation checkpoint in `## Verdict` or when you choose the next step below.

## Required output: `REVIEW_FIX_VERIFICATION.md`

Create or update `REVIEW_FIX_VERIFICATION.md` in the target repo root, retaining prior evidence referenced by unchanged statuses.

Use this structure:

```markdown
# Review Fix Verification

## Verdict
- All valid blocking and non-blocking review findings resolved: Yes/No
- All findings approved for review fixes resolved: Yes/No
- Findings deferred to tests: IDs/None
- Findings declined by human: IDs/None
- Findings deferred to human: IDs/None
- Documentation checkpoints complete: Yes/No
- Ready to finalize review/walkthrough docs: Yes/No

## Verification Basis

## Finding-by-Finding Verification

| Original Finding | Status | Fix Attempts | Evidence | Remaining Action |
|---|---|---|---|---|

## Documentation Checkpoint Verification

## Independent Behavior and Diagnostic Evidence

## New Issues Introduced

## Remaining Blocking Issues

## Remaining Non-Blocking Issues

## Required Next Action
```

The all-findings verdict must be `No` while any valid finding is unresolved, including a finding marked `Deferred to tests`, `Declined by human`, or `Deferred to human`. Deferral schedules work; it does not resolve or waive it. A finding marked `Declined by human` or `Deferred to human` is not resolved, but it does not block readiness. The separate readiness verdict concerns only the current review-fix handoff, and may be `Yes` with explicitly recorded test-only deferrals only under the conditions below.

In `Fix Attempts`, record how many review-fix passes have attempted the finding, counting the pass under verification. A pass counts when its `REVIEW_FIX_PROMPT.md` assigned the finding to it. Establish the count from `REVIEW.md`, earlier `REVIEW_FIX_VERIFICATION.md` evidence, and the commit history; when it cannot be established, record the passes you can identify and state the limit. Write `-` for a finding that no pass attempted.

If a finding assigned to `Review fix` is still `Open` or `Partially Resolved` after three review-fix passes attempted it:

- do not return the workflow to `04` and do not create `REVIEW_FIX_PROMPT.md`,
- keep the finding's status and keep `Ready to finalize review/walkthrough docs` at `No`,
- report to me, in `Required Next Action` and in chat, the finding identifier, what each attempt changed, and the evidence that the finding still fails,
- stop and ask me how to proceed. This stop takes precedence over the return to `04` described below. Return to `04` for another pass on that finding only with my direction.

If a finding approved for review fixes and not marked `Declined by human` or `Deferred to human`, a new issue assigned to `Review fix`, or a documentation checkpoint remains unresolved, or a required current-phase check failed or needs a code, documentation, or fix-prompt change:

- do not create `REVIEW_FIX_PROMPT.md` in this phase,
- state explicitly that the workflow must return to `04_review_branch_any_model.md`,
- if `REVIEW_FIX_PROMPT.md` was missing, weak, or failed to retain needed fix instructions, report the upstream review/request failure; do not compensate here.

If the only unresolved items are required current-phase checks that cannot run because an environment, credential, or access precondition is unavailable:

- do not return the workflow to `04` and do not create `REVIEW_FIX_PROMPT.md`,
- keep each such check pending and keep `Ready to finalize review/walkthrough docs` at `No`,
- report to me, in `Required Next Action` and in chat, the exact missing precondition and the check it blocks,
- stop. Rerun this phase when the precondition is available.

If every finding approved for review fixes is resolved or marked `Declined by human` or `Deferred to human`, required current-phase verification and documentation checkpoints are complete, and no new issue requiring review fixes remains, say the code is ready for final artifact refresh in phase `06`. Carry `Deferred to tests` identifiers forward without treating them as resolved, and carry `Declined by human` and `Deferred to human` identifiers forward for my decision after the loop.
