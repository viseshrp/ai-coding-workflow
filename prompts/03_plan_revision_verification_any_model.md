# 03 - Plan Revision Verification - Any Model

## Skills

- [code-review-and-quality](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/code-review-and-quality/SKILL.md)
- [code-simplification](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/code-simplification/SKILL.md)
- [source-driven-development](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/source-driven-development/SKILL.md)
- [verification-before-completion](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/obra__Superpowers/snapshot/skills/verification-before-completion/SKILL.md)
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

- The linked review and simplification skills describe reviewing and changing code. Apply them to the revised `FEATURE_SPEC_AND_PLAN.md` and `EXECUTION_PROMPT.md` as review criteria only, and perform none of their editing, test-running, mutation-check, or commit steps.
- Use this prompt's verdict, statuses, and structure. `code-review-and-quality`'s comment labels, `Approve` or `Request changes` verdict, review template, and approve-when-imperfect standard do not replace them.
- Treat a skill's size and count thresholds, such as changed-line counts, function length, or nesting depth, as reasons to look closer. Raise an issue only with plan or repository evidence, and do not ask to split the work into several plans or pull requests.
- Backwards compatibility is top priority. Do not treat a compatibility path as dead code, or ask the plan to remove one, without caller and contract evidence.
- The Engineering Contract's comment rules decide comment questions. Do not ask the plan to drop comments the contract requires or to add source-citation comments in code that the repository does not already use; documentation sources belong in the plan's source and documentation grounding section.
- Do not ask the plan to add test writing because a skill expects tests to arrive with a change. Missing test coverage is work for phase `09`.
- Treat library usage that the plan marks unverified as a documentation-grounding issue; a label does not make it accepted usage.
- Under `verification-before-completion`, the evidence for a claim is the artifact text and repository files inspected in this pass. Run a command only when a claim depends on its output, and keep it read-only and focused.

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
- Before pushing, run the repository's existing build, linter, type or static checks, and the focused existing tests that the change affects, and fix every failure the change caused. Do not push a failure that these local checks can reproduce and leave CI or a later review to find it. The one exception is an existing test that fails only because it asserts behavior that a cited locked requirement, accepted finding, or approved follow-up item explicitly replaces; report that failure as this prompt requires. In a phase that does not push, this rule adds no command to run.
- Do not weaken a check so that a change passes. Do not edit, skip, disable, or delete an existing test or assertion; relax a lint, type, or static-analysis rule; add a suppression, retry, or sleep that hides a failure; or change a CI step, coverage threshold or exclusion, or other verification configuration, unless a cited locked requirement, accepted finding, or approved follow-up item explicitly requires that exact change. Correct the code, or stop and ask. In review and verification phases, report a change in the inspected diff that weakens a check for this purpose as a blocking finding that names the weakened check. A test or check updated to assert behavior that the requirements or the reviewed change intend is not a weakened check.
- If a command fails, paste the exact error/log back. Never paraphrase logs.

### Tests

- Do not create, modify, or delete tests in this plan-verification phase.
- Run only focused existing tests or checks when repository evidence is needed; do not manually run the entire suite.
- Verify that the planning artifacts defer test authoring to the dedicated model-agnostic `09_write_focused_tests_any_model.md` phase.
- Do not duplicate phase `09`'s test-design, test-framework-specific, or coverage contract in this verification.

## UI work only

Enable this section only when the requested or planned work includes UI behavior, layout, presentation, or interaction. A backend service having UI consumers does not by itself enable this section. For backend-only work, skip this entire section and its skill downloads, questions, checks, and reporting.

Fetch and completely read only the applicable skills and companions explicitly linked in this section from GitHub before using them. These conditional links are exempt from unconditional skill-fetch instructions elsewhere in the prompt. If an applicable required file cannot be read completely, stop and report the blocker. Apply web-specific guidance only to web UI; do not impose CSS, React, browser, or mobile-web conventions on another UI stack.

### Conditional UI skills

- Only for eligible visual web surfaces under the frontend design gate: [design-taste-frontend](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/Leonxlnx__taste-skill/snapshot/skills/taste-skill/SKILL.md).
- For web UI design decisions: [emil-design-eng](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/emil-design-eng/SKILL.md).
- For web UI built with HTML, CSS, or client-side JavaScript: [modern-web-guidance](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/googlechrome__modern-web-guidance/snapshot/skills/modern-web-guidance/SKILL.md) and the applicable guides in its archived [guides](https://github.com/viseshrp/ai-skills-archive/tree/main/archives/googlechrome__modern-web-guidance/snapshot/skills/modern-web-guidance/guides) directory. Use the guides as reference only, subject to the limits below.
- For applicable UI data and state cases: [break-ui](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/break-ui/SKILL.md) and its required [CATALOG.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/break-ui/CATALOG.md). Use the analysis and catalog only, subject to the limits below.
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
- Ignore skill greeting and pause routines. Do not invoke unlisted skills or create prototype pages, development toggles, separate plans or reports, or retained fixtures through `break-ui`. Test-local fixtures may be authored only in phase `09` under its test contract. All other writes remain subject to this phase's permissions and named outputs.
- Treat recipe values and aesthetic preferences as defaults, not automatic defects. Existing tokens and approved behavior take precedence. Verify version-sensitive APIs and performance claims against the target stack's documentation and evidence. Resolve material conflicts before changing behavior; do not enforce blanket duration, easing, pure-fade, or keyboard-animation bans from a skill.
- The UI skills disagree with each other on points such as hover and looping motion, scroll reveals, stagger, reduced-motion behavior, durations and easing, and library choice. Approved UI decisions and existing tokens and components decide. Where they are silent, do not add or remove motion or add a dependency because one skill says so: in planning phases, record the choice as a decision for me; in implementation phases, stop and ask; in every other phase, treat a disagreement between skills as a suggestion at most. A skill's own gate or make-the-call rule does not cancel approved behavior or replace stop-and-ask, and a skill's report table, severity words, or `Block` or `Approve` verdict does not replace this phase's output format.
- Do not run `modern-web-guidance`'s `npx` or `pnpx` commands (`search`, `retrieve`, `list`, `legacy-scan`), install its package, or request permissions for it. Instead, list the linked archived `guides` directory, select the guides whose file names match a web platform capability or UI pattern in scope, and read each selected guide completely, together with its directory's general guide when one exists, such as `css/css.md` or `forms/forms.md`. The complete-read rule covers the selected guides, not the whole directory. When no guide matches, continue without one. A guide is skill material, not documentation of the target stack: the repository's supported browsers, existing components, tokens, and conventions decide whether a guide's pattern applies. Where the supported browsers are not established and a pattern depends on them, record the question as a decision for me in planning phases, stop and ask in implementation phases, and treat the pattern as a suggestion at most in every other phase. A guide cannot authorize a polyfill or other dependency, an `as any` cast, or the modernization of code outside the approved scope; the skill's codebase-modernization flow stays off. Omit the skill's `### Modern Web Guidance` response section and its suggestion to record a browser-support policy in repository instruction files.
- Distinguish observed UI behavior, conclusions inferred from code, and checks awaiting a browser or real device. Use available running UI and existing tooling within the phase's permissions; do not claim visual or device verification from static inspection. Record an unavailable required check as pending or blocked in the existing artifact or chat handoff, not as passed. Do not add a new artifact or override `no-ai-slop` and its evaluator.

### Phase requirements

- For an eligible surface, verify the revised `Frontend Design Contract`, its approved scope, and its enforcement in the actual `EXECUTION_PROMPT.md`, including the complete frontend design gate, protected behavior, approved dependencies, and rendered-verification steps. Missing or weaker requirements block implementation and return to `02`; do not invent new taste requirements.
- Verify each prior UI concern against the revised plan and actual `EXECUTION_PROMPT.md`, including conditional activation, acceptance criteria, skill/companion links, write limits, documentation impact, and browser or device verification steps.
- Record evidence in `PLAN_REVISION_VERIFICATION.md`. Unresolved requirements or missing decisions return to `02`; do not write an alternate prompt, redesign the UI, or implement fixes.

## Prompt

Goal:

- determine whether the revision pass addressed the previous plan critique and whether the planning artifacts are ready for implementation.

Success criteria:

- each prior concern is checked against the revised artifacts and linked to concrete evidence,
- the verdict is explicit about both readiness and remaining gaps,
- every implementation step in the revised plan and execution prompt has a documentation checkpoint with an update-and-validation action or an evidence-based `Not applicable` decision,
- the output follows the exact structure below.

Constraints:

- do not implement code,
- do not modify any file other than `PLAN_REVISION_VERIFICATION.md`,
- run this phase only after a plan revision pass. If `PLAN_REVISION_SUMMARY.md` is missing, stop and report that no revision pass ran; do not create `PLAN_REVISION_VERIFICATION.md`,
- create or update only `PLAN_REVISION_VERIFICATION.md`. Do not edit planning artifacts, generated prompts, production code, tests, durable documentation, configuration, dependencies, Git state, or pull-request state,
- if evidence is missing, say so explicitly instead of guessing.

Context to review:

- the previous `PLAN_CRITIQUE.md`,
- the previous `PLAN_REVISION_REQUEST.md`, if present,
- `PLAN_REVISION_SUMMARY.md`,
- the updated `FEATURE_SPEC_AND_PLAN.md`,
- the updated `EXECUTION_PROMPT.md`,
- original draft plan/interviewing notes if available.

Working method:

- inspect the revised artifacts and any needed repository files before finalizing; inspect independent files in parallel when your available tools make that efficient,
- stay grounded in the supplied artifacts and any repository context you inspect,
- quote or clearly point to where each concern was addressed,
- check the actual `EXECUTION_PROMPT.md` against every applicable implementation requirement in the Engineering Contract, including its priority, scope, conditions, exceptions, and stop gates; report omissions or weaker instructions as blocking issues and do not mark it ready for implementation,
- also compare the actual revised execution prompt with the previous and revised wording recorded in `PLAN_REVISION_SUMMARY.md` under `## Changes Made To EXECUTION_PROMPT.md`, and with the critique items and requested revisions. Treat a changed or removed instruction without recorded previous wording as a blocking gap. Check the complete goal, success criteria, context, execution posture, constraints, stop rules, execution rules, and final-response structure; do not accept the shared Engineering Contract as a substitute for those sections,
- explicitly verify full-diff drift and unnecessary-code checks, all possible regressions and indirect caller/compatibility/error effects, meta-content checks across comments/docstrings/documentation/user-facing text, concrete string-transformation examples, every Python typing field and exception, latest-API conflict handling, Linux/Windows requirements, and public-API exception/assert restrictions,
- verify focused existing-test/lint/smoke/build checks, no test authoring before `09`, no mocking the subject under test, existing tests broken only by a change that a locked requirement explicitly requires left unmodified and reported as test-only work for `09`, exact command failure output, fresh runtime evidence with requirement/scenario/command/revision/environment/expected/observed/pending fields, documentation completion in the same change set, explicit intended staging, commit, push, PR existence checks with the `gh` fallback, no duplicate PR, uncommitted workflow artifacts, root paths, and metadata,
- verify every applicable explicit skill, evaluator, required companion, and complete archive-only handling rule in the actual revised execution prompt, plus the skill-conflict rules that `PLAN_REVISION_REQUEST.md` requires in the execution prompt's `## Skill Handling Rule`. When that file is absent, check that the revision removed or weakened none of the execution prompt's existing skill-conflict rules. Preserve additional existing execution skills; missing links, a missing or weakened skill-conflict rule, or a reference to an earlier prompt are blocking gaps,
- check that the revised plan and `EXECUTION_PROMPT.md` retain original requirements, approved changes, independent acceptance criteria and their requirement sources, unnecessary-code checks, searches across the codebase for repeated defects, and incident diagnostics for affected failure paths,
- verify that material component or API interactions have planned focused integration proof, with missing test authoring deferred to `09`; expected results must come from product requirements or public contracts rather than the implementation or its tests,
- verify that execution instructions require independent scenarios and expected results, authorized running-application and relevant real-API checks for runtime changes, and read-only remote requests unless side effects are authorized. Missing runtime access must leave required checks pending; tests alone must not imply runtime completion. Check these instructions without implementing or authoring tests here,
- distinguish resolved issues, partial fixes, missing fixes, and invalid original concerns,
- verify that every implementation step still maps to exact durable documentation and validation, or to an evidence-based `Not applicable` decision,
- if the revision introduced a new problem, call it out explicitly instead of forcing a pass verdict.

Task:

- determine whether the revised plan and revised execution prompt satisfy all previously raised concerns,
- produce `PLAN_REVISION_VERIFICATION.md`,
- if anything remains unresolved, do not author a new revision prompt here; instead make it explicit that the workflow must return to the critique phase so `02_plan_critique_any_model.md` can produce the next `PLAN_REVISION_REQUEST.md`.

Artifact location rule:

- all workflow-generated Markdown artifacts for this workflow must live in the target repo root using the exact required filenames,
- do not normalize them into subdirectories or alternate paths,
- all workflow-generated Markdown artifacts must include `Created by`, `Created at`, and `Updated at` metadata, preserving creation fields and refreshing `Updated at` on edits,
- treat any artifact-path drift as a workflow failure to call out explicitly.

For each previously raised concern:

- cite its `PLAN_CRITIQUE.md` identifier and quote or summarize the concern,
- identify where it was addressed,
- classify status as `Resolved`, `Partially Resolved`, `Not Resolved`, or `Invalid Concern`,
- explain your reasoning.

## Required output: `PLAN_REVISION_VERIFICATION.md`

Create `PLAN_REVISION_VERIFICATION.md` in the target repo root.

Use this structure:

```markdown
# Plan Revision Verification

## Verdict
- All previous concerns resolved: Yes/No
- Documentation checkpoints complete: Yes/No
- Ready for implementation: Yes/No

## Concern-by-Concern Verification

| ID | Concern | Status | Evidence | Remaining Action |
|---|---|---|---|---|

## Documentation Checkpoint Verification

## Remaining Blocking Issues

## Remaining Non-Blocking Issues

## New Issues Introduced By Revision

## Required Next Action
```

If any issue remains:

- do not create `PLAN_REVISION_REQUEST.md` in this phase,
- state explicitly that the workflow must return to `02_plan_critique_any_model.md`,
- state that `02` is the only phase that should author `PLAN_REVISION_REQUEST.md`,
- if `PLAN_REVISION_REQUEST.md` was missing, weak, or failed to retain needed revision instructions, report the upstream critique/request failure; do not compensate here.

If no issue remains and every documentation checkpoint is complete, state clearly that the plan is ready for implementation and that the next step is execution with `EXECUTION_PROMPT.md` and `FEATURE_SPEC_AND_PLAN.md`.
