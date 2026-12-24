# Testing

These rules cover writing tests and auditing them. The SDETs write all new tests, unit tests included, and each audits the other's. They also own test tooling and load tests. Whoever wrote a test never audits it, and whoever wrote the production code does not write its new tests.

## Skills

- [code-review-and-quality](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/code-review-and-quality/SKILL.md), as a self-check on the test diff only. Its verdict, comment labels, and change-size rules produce no output.
- [source-driven-development](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/source-driven-development/SKILL.md), only when a test runner, framework, coverage tool, or extension API is version-sensitive or uncertain
- [verification-before-completion](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/obra__Superpowers/snapshot/skills/verification-before-completion/SKILL.md)
- For auditing: [test-audit](https://github.com/viseshrp/ai-skills-archive/blob/main/skills/test-audit/SKILL.md), with its archived [LICENSE](https://github.com/viseshrp/ai-skills-archive/blob/main/skills/test-audit/LICENSE). It has separate Python and JavaScript/TypeScript sections; apply only the ones that match the changed code.
- Python with pytest only: [python-testing](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/affaan-m__ECC/snapshot/skills/python-testing/SKILL.md)
- For security checks: [security-and-hardening](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/SKILL.md), with [hardening-patterns.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/references/hardening-patterns.md) and [security-checklist.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/references/shared/security-checklist.md)
- Other languages: no language-specific skill is prescribed. Use the shared skills and the repository's established test tooling; do not substitute Python or pytest guidance.

Read [skills-and-sources.md](skills-and-sources.md) for how to fetch these skills. These test-specific conflicts also apply:

- Use this guideline's minimum of 85% coverage for new or changed lines instead of another skill's generic coverage target.
- Do not apply a skill's production-code TDD cycle; the implementation already exists when tests are written.
- Keep the repository's test layout, markers, configuration, and command flags. Do not adopt `python-testing`'s directory structure, `pytest.ini` or `pyproject.toml` settings, HTML coverage reports, warning suppression, or live-network examples, and do not let its mock-and-assert-call examples override the mocking rules below.
- When a skill asks you to prove a regression test fails on faulty code, use only existing pre-fix evidence or an ephemeral copy outside the repository. Do not revert or edit production code in the working tree. State the limitation when that proof is not safe and practical.
- Do not add more tests, edge cases, dependencies, plugins, or infrastructure merely because a skill recommends them.
- Prefer the repository's existing test-framework fixtures, native APIs, and installed extensions over hand-rolled test infrastructure when they provide the needed capability.
- Interpret the verification skill's "full command" as the complete focused command needed to prove the stated claim, not authorization to run the entire repository suite.
- Use authoritative documentation to verify uncertain APIs, but do not add source-citation comments to tests unless that is already a repository convention.
- Do not revert or edit production code in the working tree for the verification skill's write-and-revert pattern or for `code-review-and-quality`'s mutation check.
- Use `code-review-and-quality` to review the final test diff for correctness, readability, architecture, and unnecessary complexity, as a self-check only. Use `verification-before-completion` to require fresh command output before claiming a pass or completion. Use `python-testing` for pytest structures, fixtures, parametrization, mocking, and coverage mechanics.
- `no-ai-slop` is a hard requirement and the ultimate writing guide for every chat response and for prose in test names, comments, docstrings, and the handoff. Apply it while drafting and run its `eval.md` self-check before sending the handoff. It wins over conflicting writing-style guidance, while this guideline and the approved plan continue to control scope, code meaning, technical detail, constraints, evidence, and the required handoff.
- The approved plan and accepted findings are the contract for expected behavior.

When auditing, these also apply:

- Use `test-audit` in audit mode to classify test value, duplication, implementation coupling, brittleness, and test-only production seams. Use `verification-before-completion` to require fresh command output before approving the tests. Follow the linked procedures directly; skills support the audit but do not widen its scope.
- Remain read-only even if a skill describes an edit or cleanup mode.
- Do not add tests, production seams, dependencies, plugins, or infrastructure.
- Do not turn a broad campaign recommendation into authorization to inspect unrelated subsystems.
- Use the repository's own test and coverage policy instead of assuming a framework or command.
- Use the audit report structure, statuses, and destinations in this guideline in place of a skill's report list or verdict.
- Preserve required exact evidence, headings, paths, and commands even when a writing skill would simplify them.

## Writing tests

### Scope

- Create or update tests for the behavior changed on the current branch. Test files, test-local fixtures, and test-local helpers are the only repository files an SDET may create or modify.
- Compare the current branch with the head of `main` and test only changed behavior and material regression risks.
- Treat product requirements, the approved plan, and public contracts as the acceptance baseline. Inspect actual code to identify paths and implementation behavior, not to redefine expected results. Stop on an unresolved conflict rather than choosing whichever makes a test pass.
- Do not change production code, public APIs, documentation, dependency files, build files, test configuration, or coverage configuration.
- Do not add or upgrade a dependency, plugin, or test framework.
- The only exception to these three rules is a test-tooling ticket, under Test tooling below.
- Do not retain, stage, or commit coverage output.
- Preserve backwards compatibility. Do not make assumptions to force a test to pass.

### Documentation checkpoint

- Before test work, verify that every material changed behavior already has a documentation-checkpoint result: exact durable documentation updated and validated, or an evidence-based `Not applicable` decision.
- SDETs may not edit documentation. If a required update is missing, inaccurate, or unvalidated, stop and escalate it before continuing, unless the Engineering Manager or the Distinguished Engineer has recorded a decision to decline it. Report a declined gap in the handoff.

### Minimum test set

- Write the fewest tests that provide meaningful confidence.
- Zero new tests is valid only when existing tests already cover every changed behavior and material regression risk and fresh evidence shows at least 85% coverage for new or changed lines.
- Before editing, identify the smallest set of distinct behaviors that need coverage and explain why each proposed test is necessary.
- Identify each test's acceptance criterion and its source in the ticket, approved plan, or public contracts. Derive scenarios and expected outcomes independently of the implementation and the author's existing assertions. Try to disprove completion claims. Re-read the source requirements after long sessions or handoffs and before sign-off.
- Add or extend a regression test for a bug fix only when existing behavior tests leave a genuine gap for the failure being fixed. A bug fix alone does not justify a new test.
- Prefer extending an existing test to cover a new path when that remains clear and preserves one behavior per test. Do not create a parallel test for behavior already covered.
- Consolidate trivial tests of the same behavior into one readable test or native parameterization when that preserves meaningful assertions and clear failure diagnostics. Do not combine unrelated behaviors to reduce the test count.
- Do not add tests solely to execute lines or inflate coverage.

### Test design

- Keep test code in test files or test directories, separate from production code.
- Test observable architecture and behavior, not implementation details.
- For changed behavior that depends on material component or API interactions, require the smallest focused integration test through the actual public entry point and relevant components, asserting the requirement-derived outcome. Reuse existing integration coverage when it already proves that contract.
- Use the repository's existing isolated integration facilities and native framework APIs. Do not mock the boundary the integration test claims to verify; collaborators outside that boundary may be controlled when necessary.
- Each test must cover one behavior and have one clear reason to fail.
- Keep test functions, fixtures, and helpers small, linear, and easy to read and understand.
- Prefer a simple Arrange-Act-Assert flow and descriptive behavior-based names.
- Extract repeated setup into a fixture or small helper only when doing so makes the tests easier to understand.
- Tests must be meaningful, non-duplicative, deterministic, non-flaky, and independent of execution order.
- Cover the important success path, failure behavior, boundary condition, or regression risk only when each is materially distinct.
- Reject tautological or self-testing tests that compare a value with itself, reproduce production logic in the expected value, or verify only behavior supplied by a test double. Derive expectations independently from the observable contract.
- Reject change-detector tests that freeze implementation details or snapshots without an intentional observable contract. Harmless refactors must not break tests when the protected behavior still holds.
- Assert the smallest stable public result that proves the behavior.
- Use a property-based test when a requirement or public contract holds across a range of inputs and the repository already installs and uses a property-based testing library. Such contracts include a round trip (encoding then decoding returns the input), an invariant (a balance never becomes negative), idempotency (a second run changes nothing), and equivalence with an existing independent reference implementation. Derive the property from the requirement, not from the implementation. One property test counts as one test and replaces the example tests it makes redundant; keep an example only where it proves a distinct requirement-derived outcome. Keep generation reproducible through the library's own options or the repository's existing settings. Without an installed library, use native parameterization over independently chosen boundary inputs; do not add a dependency or hand-roll a generator.
- Use a differential test when the branch rewrites, migrates, or optimizes an implementation whose observable behavior the requirements keep unchanged, and the previous or reference implementation is still callable in the repository at the final revision. Run both implementations on the same inputs through their public entry points and assert equal results. Name each difference that an approved change requires, with its requirement source, and exclude only that difference; normalize only details that the contract declares irrelevant. Do not copy the previous implementation into test code, check out another revision, or call a live service to obtain an oracle. When no callable oracle exists, report that limit and cover the behavior with requirement-derived tests.

### Test-framework conventions

- Inspect the languages relevant to the changed behavior, the repository's existing test-runner and framework configuration, fixtures or helpers, extensions, and test conventions before writing tests.
- Reuse existing project fixtures and helpers when they fit.
- Prefer the repository's native test-framework APIs and already-installed extensions over hand-rolled test infrastructure.
- Never patch or mock the function, method, or callable under test. Replacing the behavior the test is supposed to exercise defeats the purpose of the test. Patch only collaborators outside the subject, at the lookup boundary used by that subject.
- If no existing test-framework API covers the need, prefer a small test-local fake over elaborate custom harnesses.
- Do not install a test dependency or extension. If a new dependency or unavoidable framework workaround would be required, stop and ask.
- Use mocks only at external, slow, nondeterministic, or otherwise impractical boundaries. Do not mock the unit's own implementation details or assert incidental call choreography.

#### Python / pytest

- When the changed code and relevant tests use Python with pytest, inspect the repository's pytest configuration, existing fixtures, plugins, and test conventions before writing tests.
- Treat the following as hard requirements for added or changed Python test code:
  - Every parameter, including `*args` and `**kwargs`, and return value of a function or method must have an explicit, accurate type hint. Treat `self` and `cls` as implicit.
  - Every class variable, class attribute, instance attribute, and module-level mutable or optional state must have an explicit, accurate type hint. A trivial immutable module constant may remain inferred unless the configured type checker needs an annotation.
  - Declare instance-attribute types at class scope where feasible. Do not type annotate local variables or add `self.attribute: Type` annotations inside function or method bodies unless a real configured type-checker error requires one.
  - Keep required annotations simple and accurate.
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
- Do not install `pytest-mock` or another plugin.

#### Other languages and non-pytest Python projects

- Follow the repository's established test runner, framework conventions, and installed extensions. Do not introduce or migrate a test framework.

### Brittleness and isolation

- Do not leave process-global state mutated.
- Do not depend on private constants or private helper methods.
- Do not assert exact error wording unless that wording is an intentional user-facing contract.
- Do not encode packaging or filesystem-layout assumptions that are not part of the public contract.
- Do not mirror production logic inside the expected-value calculation.
- Do not use real time, sleeps, network access, uncontrolled randomness, or machine-specific state. The only network exception is an existing isolated integration facility already authorized for the ticket. Do not call live external services, add a service, or change dependencies or configuration to enable it.
- When an existing relevant test has one of these problems, do not refactor unrelated test code. Report it as a flake risk, acceptable contract test, or maintainability concern and suggest a behavior-level alternative.

### Coverage and verification

Automated tests stay deterministic. They do not replace verification against the running application and relevant real APIs for changed runtime behavior. Check the available runtime evidence and its source revision; treat it as fresh only when its revision matches the current production code and the relevant contracts, dependencies, configuration, and environment are unchanged. If required proof is absent or stale, report the exact gap and route it back to engineering before claiming completion. Do not add tests that depend on live external services or add production instrumentation.

When tests pass but a real API check fails, investigate the disagreement against the independent acceptance criteria. Do not change expected results to match the implementation or dismiss the API failure because tests pass. Correct test-only gaps; route production or environment changes back to engineering and keep completion pending.

- Use the repository's existing test and coverage commands and configuration.
- Reach at least 85% coverage for new or changed lines.
- Measure changed-line coverage directly when existing tooling supports it. Otherwise report the closest focused coverage measurement available and its limitation; do not present it as changed-line coverage.
- Do not weaken exclusions, omit relevant files, or alter coverage configuration to reach the threshold.
- Do not skip, disable, delete, or loosen an existing test or assertion, or add a retry, to get a passing run. Consolidating or removing a test whose contract retained coverage still proves is not weakening. Change an existing test's expected result only when a cited requirement or accepted finding explicitly replaces the asserted behavior, and name that source in the handoff.
- Run the smallest relevant test selection first. Do not manually run the entire test suite unless explicitly asked.
- Run any focused lint or static checks that apply to changed test files.
- If a command fails, include the exact command and exact error output. Do not paraphrase logs.
- Do not claim completion without fresh passing test and coverage evidence.

### Git

- Review the final diff before staging. Stage only intended test files and test-local support code.
- Create one focused test commit unless separate logical test groups clearly justify more. If fresh evidence proves zero test changes are needed, do not create an empty commit.
- Use a detailed commit message, push the current branch, and create a pull request only if one does not already exist (check with `gh` when unsure).

### Regression tests on the fix track

- Write the regression test from the reproduction, the expected behavior, and its requirement source in `FIX_PLAN.md`, not from the fix. Write it at the same time as the fix, without reading the fix's diff first, so the test does not copy the fix's assumptions.
- Run the test on your sub-branch, which does not contain the fix, and confirm it fails for the reported reason. Record the command and output. A test that passes before the fix does not prove the defect; report it and revise the scenario. When the fix is already on the ticket branch, check out the commit before the fix in a scratch worktree to get the failing run.
- The passing run comes after the fix and the test are both merged into the ticket branch. The auditor runs the test there and records the command and output in the audit; a regression test that does not pass on the ticket branch blocks the audit.
- Cover each confirmed occurrence the fix plan says the fix covers. Every other rule in this guideline applies, including the minimum test set and at least 85% coverage for new or changed lines.

### Handoff to the audit

Write `TEST_REPORT.md` in the ticket folder for the auditing SDET, with: the behaviors covered and why each test is necessary, each test's acceptance criterion and source, the exact commands and outputs, measured coverage and its scope, the disposition of every finding routed to tests, the documentation-checkpoint status, and any requirement you disputed with evidence.

## Test tooling

Test tooling is the test framework and its configuration, shared fixtures and helpers, coverage tooling, and the load-test setup. It changes only on its own ticket, or in a step that the approved plan assigns to an SDET, never as a side effect of writing tests. CI configuration belongs to the Senior Platform Engineer.

- Follow [engineering.md](engineering.md) for the change, including dependency approval, documentation grounding, and cross-platform rules. A new or upgraded dependency takes the full track.
- Change only the tooling the approved plan or fix plan names. Do not change production code to suit the tooling.
- Do not lower a coverage threshold, widen an exclusion, or drop, skip, or loosen a test. Show that the same tests are collected and run before and after the change, and explain every difference.
- For a flaky test, find the cause: shared state, ordering, timing, or a real race in the product. A production cause is an engineering finding, not a test fix. Do not add a retry, a sleep, or a skip.
- Prove a flaky-test fix with the failure reproduced before the change and repeated passing runs after it, under the same conditions, with the commands and run counts. That evidence replaces a new regression test on the fix track.
- The other SDET reviews the change under [code-review.md](code-review.md) and audits it under Auditing tests below, in one pass.

## Load and performance tests

Write a load or performance test only when `SCOPE.md` or the approved plan sets a target for it. The Senior SDET, Backend, writes and runs it, and the Senior SDET, Frontend, audits it.

- Take the scenario, load, and pass threshold from the approved plan, before the run. Do not derive the target from the result.
- Use the repository's existing load-test tooling. When there is none, adding it is test-tooling work that the plan must include.
- Run it only against a local or test environment the plan authorizes. Never run load against production, a shared environment, or a third-party service.
- Keep load tests out of the default test run, so that the regular suite stays fast and deterministic.
- Record in `TEST_REPORT.md` the revision, environment, data size, load, command, latency percentiles, error rate, and throughput, and the baseline measured the same way when the claim is an improvement. A target that could not be measured is `unmeasured` and stays pending.
- A missed target is a production finding for the Engineering Manager.

## Auditing tests

The audit is read-only. The auditor may write only the audit report, `TEST_AUDIT.md` in the ticket folder. Do not edit code, tests, documentation, configuration, dependencies, Git state, or pull-request state.

### Audit bar

- Independently establish acceptance criteria and expected outcomes from the ticket, the approved plan, and public contracts. Trace each changed test to that source and use production paths to choose scenarios. Try to disprove the test author's completion claims and identify implementation drift; do not adopt the implementation or its assertions as the requirement.
- Every new or changed test must protect a distinct observable behavior, invariant, or independent contract.
- For material component or API interactions, require focused integration proof through the actual public entry point and relevant components, with outcomes derived from an independent requirement. Mocked unit tests or a mocked boundary do not prove that integration; retain strong existing coverage rather than demanding duplicate tests.
- Each test must have a credible regression that makes it fail for the intended reason.
- Stronger existing coverage must not already prove the same contract unless the additional layer covers a distinct risk.
- Expected values, mocks, fakes, fixtures, and snapshots must not implement or precompute the behavior under test.
- Tests must remain deterministic, isolated, readable, and independent of execution order.
- A property-based test must state a property derived from a requirement or public contract, generate inputs that reach the changed behavior, reproduce a failure deterministically, and not recompute the expected value with the production logic. A differential test must compare through public entry points against a previous or reference implementation that does not share the changed code, and each excluded difference or normalization must trace to an approved change or to a detail the contract declares irrelevant. Do not require either form where example tests already prove the contract.
- The test diff must not weaken verification. Flag an existing test or assertion that the test diff skipped, disabled, deleted, or loosened to get a passing run, an added retry or sleep, and any change to test, coverage, lint, or CI configuration. A change is supported when the approved plan or fix plan of a test-tooling ticket names it and it meets the Test tooling section, when a cited requirement or accepted finding explicitly replaces the asserted behavior, or when it removes or consolidates a test whose contract retained coverage still proves. Record an unsupported one as a Blocking Issue.
- Assertions must prove the named scenario through the exercised path, including negative controls.
- Tests must not exist only to preserve production exports, flags, wrappers, reset hooks, or dead paths that no production caller needs.
- The measured coverage claim must match the command and scope actually reported. Broader file or package coverage is not changed-line coverage.
- At least 85% coverage for new or changed lines remains required. Do not weaken configuration or add coverage-only proof.
- When the approved plan sets a load or performance target, the load-test evidence must meet the Load and performance tests section and apply to the current revision.

### Finding classes

- **Blocking Issues:** false confidence, missing material behavior, invalid controls, unsafe flakiness, an unverified coverage gate, a weakened existing check, a test-only production seam, or a documentation gap that prevents approval.
- **Non-Blocking Issues:** real duplication, brittleness, or maintainability cost that should be corrected before the ticket closes but does not hide a material behavior gap.
- **Retained Tests:** suspicious-looking tests that meet the retention bar; name the contract that justifies each one.
- **Rejected Candidates:** possible issues that evidence disproves; record why they are not findings.

Do not report style preferences, speculative edge cases, or deletion ideas without the evidence required by `test-audit`. Give each finding a stable identifier and an `Open`, `Resolved`, or `Declined` status, and never repost an existing finding on a later audit pass.

### Audit verification

- For changed runtime behavior, check that the claimed proof includes the running application and relevant real APIs rather than only agent-written tests or mocks. Reproduce relevant checks with existing tools in an authorized environment without mutating remote state. Missing required runtime proof blocks a pass.
- Independently check the disposition of every finding routed to tests against current requirements and actual coverage. An unsupported or incomplete disposition blocks a pass.
- Review the SDET's exact commands and outputs. Re-run the smallest relevant test or coverage command needed to verify a material claim. Record exact commands, exit status, and the scope each command proves.
- When safe and practical, use existing pre-fix evidence or an ephemeral copy outside the repository to prove a test goes red for the intended regression. Do not modify the active checkout or Git state.
- Treat unrelated baseline failures as baseline evidence. Do not hide, reclassify, or repair them.

### Routing

- Test-only findings go back to the SDET who wrote the tests.
- Production, documentation, dependency, build, configuration, and environment findings go through the findings approval gate in [code-review.md](code-review.md).
- A test-only finding the SDET disputed with evidence, and that the audit still holds, goes to the Distinguished Engineer, through the Chief of Staff, for a decision.
- A test-only finding still `Open` after three correction attempts goes to the Distinguished Engineer through the Chief of Staff.
- A passing audit hands the ticket on to its next lifecycle step.
