# 09 - Write Minimal Focused Tests - Any Model

Apply the evidence, scope, test-design, verification, Git, and human-handoff requirements below in any language, including Python, JavaScript, Java, and Rust. Do not rely on vendor-specific tools, hidden reasoning formats, model-specific behavior, or a language-specific test framework unless its labeled guidance applies.

## Skills

Fetch these skills from their GitHub links:

### Shared

- [code-review-and-quality](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/code-review-and-quality/SKILL.md)
- [source-driven-development](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/source-driven-development/SKILL.md)
- [verification-before-completion](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/obra__Superpowers/snapshot/skills/verification-before-completion/SKILL.md)
- [no-ai-slop](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/petergyang__no-ai-slop/snapshot/skills/no-ai-slop/SKILL.md), including its required [eval.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/petergyang__no-ai-slop/snapshot/skills/no-ai-slop/eval.md).
- For the security checks and threat-model guidance referenced by the linked procedures: [security-and-hardening](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/SKILL.md), with [hardening-patterns.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/references/hardening-patterns.md) and [security-checklist.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/references/shared/security-checklist.md). Use only the applicable analysis within this phase's permissions; do not start a separate hardening or incident-response task.
- For the performance checks referenced by `code-review-and-quality`: [performance-optimization](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/performance-optimization/SKILL.md), with [optimization-patterns.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/performance-optimization/references/optimization-patterns.md) and [performance-checklist.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/performance-optimization/references/shared/performance-checklist.md). Use only applicable review guidance; do not start an optimization task, impose example thresholds, or create `PERF.md`.

### Python / pytest

- [python-testing](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/affaan-m__ECC/snapshot/skills/python-testing/SKILL.md)

### Other languages

- No language-specific skill is prescribed. Use the shared skills and the repository's established test tooling; do not substitute Python or pytest guidance.

## Skill Handling Rule

Fetch skill procedures and their required companions only from `https://github.com/viseshrp/ai-skills-archive`. Resolve relative resource references to the explicitly linked archive copies; do not follow upstream skill URLs, install a skill package, or substitute an official-source copy. If a required archive resource is absent or unreadable, stop and report its exact missing path. Keep optional related-skill mentions and provenance links inactive unless this prompt explicitly authorizes the procedure. Target-library API and version documentation remains governed by the Engineering Contract; it is not a substitute source for skill material.

Use linked companions within this phase's scope. Skip UI-only sections for backend work, preserve the test-authoring boundary and named outputs, and do not run optional bootstrap scripts.

Apply the activation and skill-loading rules in `## UI work only` to all UI skill links. Skip those links when UI work is out of scope. Keep all other required skill loading unchanged.

Before inspecting the target change in detail or using a skill:

1. Use only repository metadata or changed file paths to identify applicable language categories.
2. Fetch and read every linked `SKILL.md` in the Shared section and every applicable language subsection completely from GitHub. Also fetch and read the linked `no-ai-slop` `eval.md` before using that skill.

Follow the linked procedures directly; do not depend on local skill repositories, installed slash commands, or earlier prompt text.

If a required skill or its required `eval.md` cannot be fetched and read completely, stop and report the blocker. Do not substitute remembered or installed skill content.

Use only this prompt's explicitly linked skills:

- use `code-review-and-quality` to review the final test diff for correctness, readability, architecture, and unnecessary complexity,
- use `source-driven-development` only when a test runner, framework, coverage tool, or extension API is version-sensitive or uncertain, and verify it against authoritative documentation,
- use `verification-before-completion` to require fresh command output before claiming a pass or completion,
- treat `no-ai-slop` as a hard requirement and the ultimate writing guide for every chat response and for prose in test names, comments, docstrings, and the final human handoff,
- apply it while drafting and run its `eval.md` self-check before sending the final handoff,
- let `no-ai-slop` win over conflicting writing-style guidance while this prompt and locked task artifacts continue to control scope, code meaning, technical detail, constraints, evidence, and the required handoff,
- ignore its draft-request, detection-mode, and mandatory `What changed` workflow unless this prompt explicitly asks for them.

### Python / pytest

- Use `python-testing` only when the changed code and relevant tests use Python with pytest. Use it for pytest structures, fixtures, parametrization, mocking, and coverage mechanics.

The prompt is the contract. Locked task artifacts are the contract for expected behavior. Skills are supporting procedures only.

If a skill conflicts with this prompt, this prompt wins. In particular:

- use this prompt's minimum of 85% coverage for new or changed lines instead of another skill's generic coverage target,
- do not apply a skill's production-code TDD cycle because this phase may change tests only and the implementation already exists,
- prefer the repository's existing test-framework fixtures, native APIs, and installed extensions over hand-rolled test infrastructure when they provide the needed capability,
- interpret the verification skill's "full command" as the complete focused command needed to prove the stated claim, not authorization to run the entire repository suite,
- use authoritative documentation to verify uncertain APIs, but do not add source-citation comments to tests unless that is already a repository convention,
- when a skill asks you to prove that a regression test fails on the faulty code, use only existing pre-fix evidence or an ephemeral copy outside the repository; do not revert or edit production code in the working tree for the verification skill's write-and-revert pattern or for `code-review-and-quality`'s mutation check, and state the limitation when that proof is not safe and practical,
- keep the repository's test layout, markers, configuration, and command flags; do not adopt `python-testing`'s directory structure, `pytest.ini` or `pyproject.toml` settings, HTML coverage reports, warning suppression, or live-network examples, and do not let its mock-and-assert-call examples override this prompt's mocking rules,
- use `code-review-and-quality` as a self-check on the test diff only; its verdict, comment labels, and change-size rules produce no output here,
- do not add more tests, edge cases, dependencies, plugins, or infrastructure merely because a skill recommends them.

If a conflict is material, stop and ask instead of silently choosing.

The linked skills come from different authors and were written for other workflows, so they can disagree with each other as well as with this prompt. No linked skill outranks another. Use this prompt and any locked or approved task artifacts to settle a disagreement between skills. Where those are silent, take the option that stays inside the approved scope and requires the smaller change; if the choice is material, stop and ask.

A skill's named tools, slash commands, sub-agents, MCP servers, hooks, modes, personas, output templates, file-saving steps, and approval, pause, or stop-turn routines apply only where this prompt adopts them. Otherwise use this prompt's method, outputs, and gates with the tools your environment provides. A skill's instruction to read a companion only in part, or only when needed, does not relax this prompt's complete-read rule.

Do not use a skill to expand scope, change production architecture, add unrelated refactors, or add more tests than this prompt justifies.

## Engineering Contract

### Scope

- You may create or update tests for the behavior changed on the current branch.
- Test files, test-local fixtures, and test-local helpers are the only repository files this phase may create or modify.
- Compare the current branch with the head of `main` and test only changed behavior and material regression risks.
- Treat product requirements, approved changes, and public contracts as the acceptance baseline. Inspect actual code to identify paths and implementation behavior, not to redefine expected results.
- Use planning and follow-up artifacts as requirement context, not as substitutes for inspecting actual code, callers, and observable contracts. Treat code and observed behavior as implementation evidence to verify against the acceptance baseline; stop on an unresolved conflict rather than choosing whichever makes a test pass.
- Do not change production code, public APIs, documentation, dependency files, build files, test configuration, or coverage configuration.
- Do not create or update a test plan, review, walkthrough, summary file, generated prompt, or any other workflow artifact. Coverage tools may create temporary output while running, but do not retain, stage, or commit that output.
- Do not generate a downstream prompt or define another workflow phase.
- Do not add or upgrade a dependency, plugin, or test framework.
- Preserve backwards compatibility.
- Stop and ask when expected behavior, scope, or repository reality conflicts with the task artifacts or user instructions.
- Do not make assumptions to force a test to pass.

### Simplicity and reuse

Apply this procedure to backend and UI work within this phase's existing permissions. In review-only phases, assess proposed or existing changes without implementing them:

- Before proposing or adding custom code, inspect relevant existing helpers, types, and patterns, then standard-library capabilities, native platform features, and already-installed dependencies. Prefer a compatible existing solution when it preserves behavior and readability; name the concrete alternative when flagging duplication.
- Before adding new behavior, trace how the repository already handles comparable behavior: component responsibilities, dependency direction, shared services, and extension points. Build on those established flows instead of creating a parallel flow, duplicate infrastructure, or a path that bypasses an existing layer. If the approved scope appears to need a parallel path, or the established path cannot support the change without an architecture decision, stop and ask.
- Explicitly review duplication, excess abstractions, unused paths, and avoidable complexity across every file and change in scope, not a sample. Check for repeated work; checks already guaranteed elsewhere, such as by a caller or constructor; unreachable branches; assertions that cannot fail; duplicate tests; duplicated or stale text in code, comments, and documentation; leftovers from removed code; and single-use indirection. Justify a new abstraction or dependency by a current requirement, meaningful duplication, or a necessary ownership boundary. A single implementation or caller is not by itself a defect; flag single-use indirection only when it adds no contract, ownership boundary, or test seam. Whenever code is removed or proposed for removal, recheck the code, tests, comments, and documentation that depended on it, because a removal can leave new leftovers. When reporting that no further instances remain, name the files and checks covered; do not claim more. Preserve dependency approval and source-documentation grounding.
- Treat each mechanism that a plan or change adds to choose between behaviors, such as a mode, fallback, comparison, or special case, as a design decision to test, not a settled one. Check whether a path the design already requires can handle every case on its own. When repository evidence shows a simpler design that meets the same requirements, name it, the code it would remove, and its trade-off in the phase's permitted output. In implementation phases, stop and ask before building a mechanism that the approved scope does not need. Record nothing for a mechanism without a supported alternative.
- For a bug fix, trace the relevant callers, data flow, and error flow before choosing the repair location. Before choosing or proposing a repair that adds code, check whether removing or simplifying the faulty path resolves the defect, and prefer that repair when it preserves behavior and contracts. When a defect is found, search throughout the codebase for the same failure pattern and inspect candidate matches. Record the search scope, confirmed occurrences, and unexamined areas in the phase's existing output. For authorized fixes, address the root cause within this phase's permissions and approved scope; report other occurrences without changing them. If a shared fix would exceed scope or alter compatibility, stop and ask.
- Before proposing deletion, inspect direct callers, dynamic or string references, public contracts, configuration, and relevant tests. Fewer lines or files are not acceptance criteria; preserve validation, security, accessibility, error handling, and verification.
- Do not substitute a simpler interpretation for an explicit requirement or locked plan. Put out-of-scope simplifications in the phase's permitted suggestions or chat; implementation still requires its existing authorization. Preserve the test-authoring boundary, native test-framework rules, and coverage gate; do not introduce production assertion demos, one-test quotas, persistent modes, debt markers, or new ledgers.

### Simplification limits and improvement claims

- During planning, record each deliberate simplification with a material limit: why it meets current requirements, its known limit, and the evidence that would trigger revisiting it. Do not invent thresholds or weaken explicit requirements. Carry applicable limits and revisit triggers into existing durable documentation during authorized implementation or fixes. In review, verification, and audit phases, check these decisions and route gaps through the existing documentation checkpoint; do not exceed the phase's write permissions. Use existing planning and documentation sections without adding comment markers, a debt ledger, or another artifact.
- In reviews and handoffs, distinguish measured improvements from expectations. Claims of reduced latency, memory use, or cost require comparable before-and-after evidence identifying the baseline, changed version, workload, measurement method, and relevant environment. Without comparable evidence, label the expected improvement `unmeasured`; do not infer savings from fewer lines, an implementation never built, or unrelated benchmarks. Use existing verification facilities within the phase's permissions; this rule does not authorize new benchmark files, dependencies, or configuration changes.

### Documentation checkpoint

- Before test work, verify that every material changed behavior already has a documentation-checkpoint result from an earlier phase: exact durable documentation updated and validated, or an evidence-based `Not applicable` decision.
- Inspect the changed behavior and the relevant durable documentation closely enough to validate that result; do not treat code comments, commit messages, or workflow artifacts as substitutes.
- This phase may not edit documentation. If a required durable documentation update is missing, inaccurate, unvalidated, or lacks an evidence-based `Not applicable` decision, stop and ask for it to be resolved in an authorized implementation or follow-up stage before continuing.
- Exception: when `REVIEW.md` records that documentation gap under a finding marked `Declined by human` or `Deferred to human` and no `FOLLOWUP.md` item addresses that gap, or when the `## Declined Audit Findings` section of `FOLLOWUP.md` records my explicit decline of the `TEST_AUDIT.md` finding that identifies that documentation gap, do not stop for it. Report the gap and that finding's identifier in the handoff.
- State the documentation-checkpoint status in the final human-review handoff.

### Minimum test set

- Write the fewest tests that provide meaningful confidence.
- Zero new tests is valid only when existing tests already cover every changed behavior and material regression risk and fresh evidence shows at least 85% coverage for new or changed lines.
- Before editing, identify the smallest set of distinct behaviors that need coverage and explain why each proposed test is necessary.
- Identify each test's acceptance criterion and its source in the original requirements, approved changes, or public contracts. Derive scenarios and expected outcomes independently of the implementation and the author's existing assertions; inspect production paths to choose what to exercise. Try to disprove completion claims. Re-read the source requirements after long sessions or handoffs and before sign-off; stop on an unresolved conflict rather than encoding implementation drift as the expected result.
- Add or extend a regression test for a bug fix only when existing behavior tests leave a genuine gap for the failure being fixed. A bug fix alone does not justify a new test.
- Prefer extending an existing test to cover a new path when that remains clear and preserves one behavior per test. Do not create a parallel test for behavior already covered.
- Consolidate trivial tests of the same behavior into one readable test or native parameterization when that preserves meaningful assertions and clear failure diagnostics. Do not combine unrelated behaviors to reduce the test count.
- Do not add tests solely to execute lines or inflate coverage.

### Test design

- Keep test code in test files or test directories, separate from production code.
- Test observable architecture and behavior, not implementation details.
- For changed behavior that depends on material component or API interactions, require the smallest focused integration test through the actual public entry point and relevant components, asserting the requirement-derived outcome. Reuse existing integration coverage when it already proves that contract; add or extend a test only for a genuine behavior gap.
- Use the repository's existing isolated integration facilities and native framework APIs. Do not mock the boundary the integration test claims to verify; collaborators outside that boundary may be controlled when necessary. Preserve test-file-only scope, dependency approval, deterministic isolation, and the minimum test set.
- Each test must cover one behavior and have one clear reason to fail.
- Keep test functions, fixtures, and helpers small, linear, and easy to read and understand.
- Prefer a simple Arrange-Act-Assert flow and descriptive behavior-based names.
- Extract repeated setup into a fixture or small helper only when doing so makes the tests easier to understand.
- Tests must be meaningful, non-duplicative, deterministic, non-flaky, and independent of execution order.
- Cover the important success path, failure behavior, boundary condition, or regression risk only when each is materially distinct.
- Reject tautological or self-testing tests that compare a value with itself, reproduce production logic in the expected value, or verify only behavior supplied by a test double. Derive expectations independently from the observable contract.
- Reject change-detector tests that freeze implementation details or snapshots without an intentional observable contract. Harmless refactors must not break tests when the protected behavior still holds.
- Assert the smallest stable public result that proves the behavior.
- Use a property-based test when a requirement or public contract holds across a range of inputs and the repository already installs and uses a property-based testing library. Such contracts include a round trip (encoding then decoding returns the input), an invariant (a balance never becomes negative), idempotency (a second run changes nothing), and equivalence with an existing independent reference implementation. Derive the property from the requirement, not from the implementation. One property test counts as one test and replaces the example tests it makes redundant; keep an example only where it proves a distinct requirement-derived outcome. Keep generation reproducible through the library's own options in the test file or the repository's existing settings; generated inputs controlled that way are not uncontrolled randomness. Without an installed library, use native parameterization over independently chosen boundary inputs; do not add a dependency or hand-roll a generator.
- Use a differential test when the branch rewrites, migrates, or optimizes an implementation whose observable behavior the requirements keep unchanged, and the previous or reference implementation is still callable in the repository at the final revision. Run both implementations on the same inputs through their public entry points and assert equal results. Name each difference that an approved change requires, with its requirement source, and exclude only that difference; normalize only details that the contract declares irrelevant. Do not copy the previous implementation into test code, check out another revision, or call a live service to obtain an oracle. When no callable oracle exists, report that limit in the handoff and cover the behavior with requirement-derived tests.

### Test-framework conventions

- Inspect the languages relevant to the changed behavior, the repository's existing test-runner and framework configuration, fixtures or helpers, extensions, and test conventions before writing tests.
- Reuse existing project fixtures and helpers when they fit.
- Prefer the repository's native test-framework APIs and already-installed extensions over hand-rolled test infrastructure.
- Never patch or mock the function, method, or callable under test. Replacing the behavior the test is supposed to exercise defeats the purpose of the test. Patch only collaborators outside the subject, at the lookup boundary used by that subject.
- If no existing test-framework API covers the need, prefer a small test-local fake over elaborate custom harnesses.
- Do not install a test dependency or extension. If a new dependency or unavoidable framework workaround would be required, stop and ask.
- Use mocks only at external, slow, nondeterministic, or otherwise impractical boundaries. Do not mock the unit's own implementation details or assert incidental call choreography.

### Language-specific testing guidance

#### Python / pytest

- When the changed code and relevant tests use Python with pytest, inspect the repository's pytest configuration, existing fixtures, plugins, and test conventions before writing tests.
- Treat the following as hard requirements for added or changed Python test code:
  - Every parameter, including `*args` and `**kwargs`, and return value of a function or method must have an explicit, accurate type hint. Treat `self` and `cls` as implicit; do not annotate them solely for this requirement.
  - Every class variable, class attribute, instance attribute, and module-level mutable or optional state must have an explicit, accurate type hint. A trivial immutable module constant may remain inferred unless the configured type checker needs an annotation.
  - Declare instance-attribute types at class scope where feasible. Do not type annotate local variables or add `self.attribute: Type` annotations inside function or method bodies unless a real configured type-checker error requires one.
  - Keep required annotations simple and accurate. Do not add advanced type constructs or type-only refactors unless the configured type checker requires them.
- Prefer:
  - fixtures over manual setup/teardown or `unittest.TestCase` lifecycle methods,
  - `monkeypatch` over directly mutating environment variables, module globals, attributes, dictionaries, or the working directory,
  - `tmp_path` over `tempfile` or manually managed temporary paths,
  - `capsys` or `capfd` over manual stdout/stderr redirection,
  - `caplog` over custom logging handlers,
  - `pytest.raises` and `pytest.warns` over manual `try`/`except` or warning-capture code,
  - `pytest.mark.parametrize` over duplicated tests for variants of one behavior,
  - Hypothesis, when the repository already installs it, for a property-based test that meets the Test design rule,
  - the repository's existing mock fixture, such as `mocker`, when already installed and appropriate.
- If no existing pytest or plugin API covers the need, prefer a small test-local fake over elaborate Python standard-library machinery.
- Do not install `pytest-mock` or another plugin. If a new dependency or unavoidable standard-library workaround would be required, stop and ask.

#### Other languages and non-pytest Python projects

- Follow the repository's established test runner, framework conventions, and installed extensions. Do not introduce or migrate a test framework during this phase.

### Brittleness and isolation

- Do not leave process-global state mutated.
- Do not depend on private constants or private helper methods.
- Do not assert exact error wording unless that wording is an intentional user-facing contract.
- Do not encode packaging or filesystem-layout assumptions that are not part of the public contract.
- Do not mirror production logic inside the expected-value calculation.
- Do not use real time, sleeps, network access, uncontrolled randomness, or machine-specific state. The only network exception is an existing isolated integration facility already authorized for this task. Do not call live external services, add a service, or change dependencies or configuration to enable it.
- When an existing relevant test has one of these problems, do not refactor unrelated test code. Report it as a flake risk, acceptable contract test, or maintainability concern and suggest a behavior-level alternative.

### Coverage and verification

Keep automated tests deterministic. They do not replace verification against the running application and relevant real APIs for changed runtime behavior. Check the available runtime evidence and its source revision, including the evidence recorded under completed `FOLLOWUP.md` items; treat that evidence as fresh only when its revision matches the current production code and the relevant contracts, dependencies, configuration, and environment are unchanged, and record that comparison. If required proof is absent or stale, report the exact gap and route it to authorized implementation or review before claiming completion. Do not add tests that depend on live external services. Do not add production instrumentation or a new workflow artifact to supply that proof. Inspect relevant incident diagnostics and repeated-defect occurrences, but production fixes remain outside this phase. A test-only commit does not invalidate earlier runtime evidence when the relevant production behavior, contracts, dependencies, configuration, and environment are unchanged; explicitly record that comparison and why reuse is valid.

When tests pass but a real API check fails, investigate the disagreement against the independent acceptance criteria. Do not change expected results to match the implementation or dismiss the API failure because tests pass. Correct test-only gaps here; route production or environment changes to an authorized earlier phase and keep completion pending until required verification passes.

- Use the repository's existing test and coverage commands and configuration.
- Reach at least 85% coverage for new or changed lines.
- Measure changed-line coverage directly when existing tooling supports it. Otherwise report the closest focused coverage measurement available and its limitation; do not present it as changed-line coverage.
- Do not weaken exclusions, omit relevant files, or alter coverage configuration to reach the threshold.
- Do not skip, disable, delete, or loosen an existing test or assertion, or add a retry, to get a passing run. Consolidating or removing a test whose contract retained coverage still proves, under the minimum-test rules or a `TEST_AUDIT.md` finding, is not weakening. Change an existing test's expected result only when a cited locked requirement, review finding, or approved `FOLLOWUP.md` item explicitly replaces the asserted behavior, and name that source in the handoff.
- Run the smallest relevant test selection first.
- Do not manually run the entire test suite unless explicitly asked.
- Run any focused lint or static checks that apply to changed test files.
- If a command fails, include the exact command and exact error output. Do not paraphrase logs.
- Do not claim completion without fresh passing test and coverage evidence.

### Git

- Review the final diff before staging.
- Stage only intended test files and test-local support code with `git add`.
- Do not stage or commit workflow-generated artifacts, including `DRAFT_PLAN.md`, `INITIAL_PLANNING_PROMPT.md`, `FEATURE_SPEC_AND_PLAN.md`, `EXECUTION_PROMPT.md`, `PLAN_CRITIQUE.md`, `PLAN_REVISION_REQUEST.md`, `PLAN_REVISION_SUMMARY.md`, `PLAN_REVISION_VERIFICATION.md`, `REVIEW.md`, `WALKTHROUGH.md`, `REVIEW_FIX_PROMPT.md`, `REVIEW_FIX_VERIFICATION.md`, `FOLLOWUP.md`, `TEST_AUDIT.md`, `UI_PROTOTYPE.md`, and files under `.ui-prototypes/` or `.security-audit/`, unless I explicitly ask.
- When test changes are needed, create one focused test commit unless separate logical test groups clearly justify more.
- If fresh evidence proves that zero test changes are needed, do not create an empty commit.
- Use a detailed commit message and description.
- Push the current branch after committing.
- Check whether the current branch already has a pull request.
- Create a pull request if and only if one does not already exist. Use GitHub CLI (`gh`) as the fallback for checking.
- Never create a duplicate pull request.
- After the tests are verified and Git handling is complete, stop and hand the test diff to phase `10`. Do not generate a downstream artifact or prompt.

## UI work only

Enable this section only when the changed production behavior includes UI behavior, layout, presentation, or interaction. A backend service having UI consumers does not by itself enable this section. For backend-only work, skip this entire section and its skill downloads, questions, checks, and reporting.

Fetch and completely read only the applicable skills and companions explicitly linked in this section from GitHub before using them. These conditional links are exempt from unconditional skill-fetch instructions elsewhere in the prompt. If an applicable required file cannot be read completely, stop and report the blocker. Apply web-specific guidance only to web UI; do not impose CSS, React, browser, or mobile-web conventions on another UI stack.

### Conditional UI skills

- For applicable UI data and state cases: [break-ui](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/break-ui/SKILL.md) and its required [CATALOG.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/break-ui/CATALOG.md). Use the analysis and catalog only, subject to the limits below.

### UI skill limits

- Preserve the approved scope, existing design system, component conventions, platform support, and dependency-approval rules. These skills do not authorize new UI features, animations, dependencies, framework changes, or redesigns.
- Ignore skill greeting and pause routines. Do not invoke unlisted skills or create prototype pages, development toggles, separate plans or reports, or retained fixtures through `break-ui`. Author test-local fixtures only under this phase's test contract. All other writes remain subject to this phase's permissions and named outputs.
- Treat recipe values and aesthetic preferences as defaults, not automatic defects. Existing tokens and approved behavior take precedence. Verify version-sensitive APIs and performance claims against the target stack's documentation and evidence. Resolve material conflicts before changing behavior; do not enforce blanket duration, easing, pure-fade, or keyboard-animation bans from a skill.
- The UI skills disagree with each other on points such as hover and looping motion, scroll reveals, stagger, reduced-motion behavior, durations and easing, and library choice. Approved UI decisions and existing tokens and components decide. Where they are silent, do not add or remove motion or add a dependency because one skill says so: in planning phases, record the choice as a decision for me; in implementation phases, stop and ask; in every other phase, treat a disagreement between skills as a suggestion at most. A skill's own gate or make-the-call rule does not cancel approved behavior or replace stop-and-ask, and a skill's report table, severity words, or `Block` or `Approve` verdict does not replace this phase's output format.
- Distinguish observed UI behavior, conclusions inferred from code, and checks awaiting a browser or real device. Use available running UI and existing tooling within the phase's permissions; do not claim visual or device verification from static inspection. Record an unavailable required check as pending or blocked in the existing artifact or chat handoff, not as passed. Do not add a new artifact or override `no-ai-slop` and its evaluator.

### Phase requirements

- Map approved UI behavior and supported UI findings to existing coverage. Select only distinct uncovered behavior or material regression risks from the applicable data and state catalog; do not turn its full catalog into a test matrix to implement.
- Use the established framework to test observable behavior, including keyboard and focus access or reduced-motion behavior when changed and materially at risk. Do not assert exact durations, easing values, DOM structure, or snapshots unless they protect an intentional observable contract. Keep the minimum meaningful test set and 85% changed-line coverage gate.
- Create only tests and test-local fixtures/helpers permitted by this phase. No production toggles, prototype pages, browser configuration, dependency additions, or workflow artifacts. Escalate required production or configuration changes; do not disguise them as test support. Report manual visual/device checks separately from automated proof in the chat handoff.

## Prompt

Role:

- You are a capable repository-aware coding model performing the focused test-writing phase.
- Reason from repository evidence before editing.
- Optimize for confidence per test, not test count or raw coverage.

Goal:

- add the smallest meaningful test set for the behavior changed on the current branch,
- demonstrate at least 85% coverage for new or changed lines,
- leave the branch with focused passing verification and no unrelated changes,
- hand only the resulting test-file changes to phase `10` for independent audit.

Context to read before acting:

- repository instructions such as `AGENTS.md`,
- the current branch diff against the head of `main`,
- changed production code and its callers,
- existing relevant tests, fixtures, helpers, test-runner and framework configuration, coverage configuration, and installed test extensions,
- `FEATURE_SPEC_AND_PLAN.md`, if present,
- `FOLLOWUP.md`, if present: treat each unchecked test-authoring item as required test work and validate it against requirements under the minimum-test rules; read the evidence recorded under completed items and the `## Declined Audit Findings` section; treat an existing test that a completed item's evidence records as failing because of an intended behavior change as required test work; do not edit the artifact,
- `REVIEW.md` and `REVIEW_FIX_VERIFICATION.md`, if present, for test-only findings marked `Deferred to tests`; validate them against current requirements and code rather than blindly adopting their suggested tests. Also read `REVIEW.md` for documentation gaps recorded under findings marked `Declined by human` or `Deferred to human`,
- `TEST_AUDIT.md`, if present; treat its supported `Open` findings with destination `09` as correction input without editing or staging the artifact,
- durable documentation affected by the changed behavior and any applicable documentation build, link-check, or rendering configuration,
- relevant public documentation or source for test-runner, framework, coverage-tool, or extension APIs when their use is uncertain.

Success criteria:

- every new or changed test protects a distinct changed behavior or material regression risk,
- no existing coverage is duplicated, and no new or changed test is tautological, self-testing, or a change detector without a behavioral contract,
- tests stay behavior-focused, small, readable, deterministic, and isolated,
- existing test-framework native APIs or installed extensions replace hand-rolled test infrastructure where available,
- fresh evidence shows the focused tests pass,
- fresh evidence shows at least 85% coverage for new or changed lines,
- every material changed behavior has a verified prior documentation-checkpoint result, or a documentation gap that the handoff reports, provided that `REVIEW.md` records it under a finding marked `Declined by human` or `Deferred to human` and no `FOLLOWUP.md` item addresses it, or that I declined its audit finding in `FOLLOWUP.md`,
- every supported `Deferred to tests` finding has an evidence-backed disposition: corrected and verified, already proved by sufficient existing coverage, or invalidated by current approved requirements with a concrete explanation. An unresolved supported test-only finding prevents the ready-for-audit completion claim,
- every unchecked `FOLLOWUP.md` test-authoring item has an evidence-backed disposition: covered by a new or changed test that passes, or already proved by sufficient existing coverage. An item without such a disposition prevents the ready-for-audit completion claim,
- every existing test that `FOLLOWUP.md` evidence records as failing because of an intended behavior change is updated and passes; otherwise it prevents the ready-for-audit completion claim,
- no production or configuration files are changed,
- no prompt, plan, review, walkthrough, summary, or workflow artifact is created or updated, and no generated coverage output remains in the repository,
- any intended test changes are committed and pushed, and a pull request is created only if missing,
- the verified test diff is ready for independent phase-`10` audit.

Working method:

1. Inspect the branch diff, repository instructions, relevant durable documentation, test layout, relevant source and callers, existing tests, fixtures, helpers, test-runner and framework configuration, coverage configuration, installed test extensions, and `TEST_AUDIT.md` when present. Read available review artifacts and identify every test-only deferral and every unchecked `FOLLOWUP.md` test-authoring item. Verify the prior documentation checkpoint for each material changed behavior before editing tests.
2. Trace each changed observable behavior through its public entry point and important failure or boundary paths.
3. Build a compact behavior-to-test matrix containing:
   - changed behavior or regression risk,
   - existing test coverage,
   - proposed test, if still needed,
   - why that test is necessary and any deferred finding identifier or `FOLLOWUP.md` test-authoring item it addresses.
4. Reduce the proposal to the minimum set. Prefer zero or one high-value test over several overlapping tests when the same confidence is preserved.
5. Implement the tests using existing conventions and the applicable native test-framework APIs.
6. Run the smallest relevant tests and focused coverage measurement.
7. Add or adjust a test only for a demonstrated behavior or coverage gap; do not chase line execution blindly.
8. Double-check every new or changed test for tautological or self-testing assertions, change detectors without a behavioral contract, duplication, brittleness, excessive mocking, hidden global-state changes, oversized functions, and implementation coupling. Identify a plausible behavior regression that would make each test fail for the intended reason.
9. Run focused test-file lint/static checks when available.
10. If tests changed, review the diff, stage only intended test files, commit, push, and create a pull request only if the branch has none. If no test change is justified, do not create an empty commit.
11. Remove only the temporary coverage output generated by this phase; do not delete pre-existing repository files. Then stop after a concise chat handoff to the phase-`10` reviewer. Do not create another prompt, review artifact, walkthrough, plan, summary file, or workflow phase.

Stop rules:

- Stop and ask if expected behavior is ambiguous or conflicts with code, plans, or follow-up decisions.
- Stop and ask if any material changed behavior lacks a complete documentation checkpoint, unless `REVIEW.md` records that gap under a finding marked `Declined by human` or `Deferred to human` and no `FOLLOWUP.md` item addresses it, or the `## Declined Audit Findings` section of `FOLLOWUP.md` records my explicit decline of the audit finding for that gap; report such a gap in the handoff. Do not edit documentation in this test-only phase or silently waive the requirement.
- Stop and ask if meaningful testing requires a production-code, dependency, plugin, build, or configuration change.
- Stop and ask if the repository has no established test runner or framework that can exercise the changed behavior without adding dependencies.
- Stop and ask if unrelated baseline failures prevent reliable focused verification.
- Stop and ask if the 85% changed-line requirement cannot be measured or met without weakening the test or coverage configuration.
- Otherwise, continue through implementation, focused verification, commit, push, and pull-request handling without waiting for step-by-step approval.

## Final test-audit handoff

The repository output of this phase is the test diff only.

Do not write the handoff to a file. In the final chat response, state concisely:

- which test files changed,
- why this is the minimum test set,
- the exact focused test and coverage commands with their results,
- each existing test whose expected result this phase changed, with the requirement, finding, or `FOLLOWUP.md` item that replaces the asserted behavior, and any differential-test oracle that was unavailable,
- the commit, push, and pull-request status,
- the documentation-checkpoint status for the changed behavior, including any reason work was escalated rather than edited here and any gap that `REVIEW.md` records under a finding marked `Declined by human` or `Deferred to human` or whose audit finding I declined, with that finding identifier,
- the disposition and evidence for each deferred finding identifier, each `TEST_AUDIT.md` finding identifier routed to `09`, each unchecked `FOLLOWUP.md` test-authoring item, and each existing test that `FOLLOWUP.md` evidence records as failing because of an intended behavior change, plus any blocker or existing-test concern left unchanged. Report this in chat; do not update the review artifacts.

End with `Tests are ready for agent audit.` only when all success criteria are met. If blocked, end with the blocker and what is needed to continue.

Do not generate another prompt. The next step is `10_test_audit_any_model.md`. Do not claim changed-line coverage when only broader file/package coverage was measured.
