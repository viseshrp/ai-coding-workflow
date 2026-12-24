# Skills and Sources

Every role reads this guideline. It sets where skill material comes from, how completely you read it, and what to do when a skill disagrees with your role file, a guideline, or another skill.

## Where skills come from

- Fetch skill procedures and their required companions only from `https://github.com/viseshrp/ai-skills-archive`.
- Resolve relative resource references to the explicitly linked archive copies. Do not follow upstream skill URLs, install a skill package, or substitute an official-source copy.
- If a required archive resource is absent or unreadable, stop and report its exact missing path.
- Keep optional related-skill mentions and provenance links inactive unless your role file or a guideline you were given explicitly authorizes the procedure.
- Target-library API and version documentation is governed by [engineering.md](engineering.md). It is not a substitute source for skill material, and skill material is not a substitute for it.
- Do not depend on local skill repositories, installed slash commands, or earlier prompt text.

## How to read a skill

- Use only the skills your role file and your guidelines link explicitly.
- Fetch and read each linked skill and required companion completely from its GitHub URL before use.
- A skill's instruction to read a companion only in part, or only when needed, does not relax this complete-read rule.
- Skip UI-only skills and sections for backend-only work, and skip UI links whenever UI work is out of scope. [ui.md](ui.md) sets when UI work is active, and its conditional links are exempt from any unconditional skill-fetch instruction. Keep all other required skill loading unchanged.
- Before inspecting a change in detail or using a skill, you may use repository metadata or changed file paths to decide which language-specific skills apply.
- Do not run optional bootstrap scripts.

## Who wins a disagreement

- Your role file, the guidelines it lists, the ticket, and the approved plan are the contract. Skills are supporting procedures only.
- If a skill conflicts with the contract, the contract wins.
- The linked skills come from different authors and were written for other workflows, so they can disagree with each other as well as with the contract. No linked skill outranks another. Use the contract to settle a disagreement between skills. Where the contract is silent, take the option that stays inside the approved scope and requires the smaller change.
- If a conflict is material, stop and ask instead of silently choosing.
- A skill's named tools, slash commands, sub-agents, MCP servers, hooks, modes, personas, output templates, file-saving steps, and approval, pause, or stop-turn routines apply only where your role file adopts them. Otherwise use your role file's method, outputs, and gates with the tools your environment provides.
- Do not use any skill to expand scope, add architecture changes, add tests outside your role's permission, add unrelated refactors, or override an explicit instruction in your assignment or from the Director.
- Use linked companions only within your role's scope. Companions do not authorize test writing outside the SDET role, implementation during review, optional bootstrap scripts, new artifacts, or unrelated hardening or optimization work.

## Known skill conflicts

These directives appear in skills the team links. Resolve them as follows wherever the skill applies. They are grouped by the activity in which they come up; an entry applies to every role doing that activity.

### Clarifying a ticket (`interview-me`, `grilling`, `grill-me`, `idea-refine`, `context-engineering`)

- `interview-me`, `grilling`, and `idea-refine` each set a different number of questions per message. Ask one question at a time in the question format in [planning.md](planning.md), whichever skill produced the question.
- Continue until the stop rules in [planning.md](planning.md) are met. `interview-me`'s confidence threshold does not end the interview early, and its instruction to stop the turn after the person confirms its restated intent does not apply: continue with the remaining questions and then the handoff.
- Use `idea-refine`'s variations and frameworks to test and sharpen the idea that was asked for. When a skill says to push beyond the request, offer the wider idea as an option to accept or reject; do not add it to scope.
- Do not carry a skill's list of assumptions or open questions into the plan as settled. Put each material one to the person who decides it, and resolve it or mark it intentionally deferred before finalizing.
- Write none of the skills' own output files: no intent statement under `docs/intent/`, idea one-pager under `docs/ideas/`, agent rules file such as `AGENTS.md`, or project map. Their content belongs in the ticket record and the plan.
- Use `context-engineering` to identify which repository context matters, and avoid context flooding. Do not create or edit a rules file, depend on an MCP server, or act on its "executing unless you redirect" pattern; wait for the answer.

### Planning (`spec-driven-development`, `planning-and-task-breakdown`, `definition-of-done.md`)

- Use only the specification and planning procedures of `spec-driven-development` and `planning-and-task-breakdown`; do not start their implementation stages or the skills they hand off to.
- Put all specification, plan, and task content in the single `PLAN.md` in the ticket folder; do not create a capability map file, `SPEC.md` or per-module spec files, `tasks/plan.md`, `tasks/todo.md`, tracker items, or an agent rules file such as `AGENTS.md`.
- Replace those skills' separate specification, plan, and task approval gates, and their instruction to stop the turn after writing the spec, with the single design-question batch in [planning.md](planning.md); after the answers, produce the complete plan in the same pass.
- Never proceed on a listed assumption: a skill's "correct me now or I'll proceed" or "executing unless you redirect" pattern is not confirmation, so put the assumption in the design-question batch and wait for the answer.
- Keep test authoring out of the engineering steps of the plan: turn a skill's testing-strategy section, per-task test files, or test-first step into verification with existing focused checks, and record missing tests as test work for Quality Engineering.
- Add no mid-execution review pause, feature flag, rollback path, decision record, or observability work beyond the logging rules in [engineering.md](engineering.md) to the plan because a skill template or `definition-of-done.md` lists one; include it only when the approved scope requires it.
- Apply `definition-of-done.md` as a completeness check inside [engineering.md](engineering.md); where they differ the guideline governs, including its comment rules over the checklist's "no comments needed" item.
- Do not commit the plan, and do not plan for the approved plan to be edited during execution; it changes only through a revised plan, a new sign-off, and the Director's approval.
- Under `verification-before-completion`, treat a fresh re-read of the plan against the checklists in [planning.md](planning.md) as the evidence for a planning claim; where the skill says to run the full command, run only the complete focused check that proves the claim, never the entire suite.
- Record documentation sources in the plan's source and documentation grounding section; do not plan source-citation comments in code unless the repository already uses them, and treat library usage that `source-driven-development` would label `UNVERIFIED` as a grounding gap to resolve or escalate, never as accepted usage.

### Critiquing a plan

- The linked review and simplification skills describe reviewing and changing code. Apply them to the plan as review criteria only, and perform none of their editing, test-running, mutation-check, or commit steps.
- Use the verdict, headings, and item identifiers in [planning.md](planning.md). `code-review-and-quality`'s comment labels, `Approve` or `Request changes` verdict, review template, and approve-when-imperfect standard do not replace them.
- Treat a skill's size and count thresholds, such as changed-line counts, function length, or nesting depth, as reasons to look closer. Raise an issue only with plan or repository evidence, and do not ask to split the work into several plans or pull requests.
- Backwards compatibility is top priority. Do not treat a compatibility path as dead code, or ask the plan to remove one, without caller and contract evidence.
- The comment rules in [documentation.md](documentation.md) decide comment questions. Do not ask the plan to drop comments those rules require or to add source-citation comments in code that the repository does not already use; documentation sources belong in the plan's source and documentation grounding section.
- Do not ask the plan to move test writing into the engineering steps because a skill expects tests to arrive with a change.
- Treat library usage that the plan marks unverified as a documentation-grounding issue; a label does not make it accepted usage.
- Under `verification-before-completion`, the evidence for a claim is the plan text and repository files inspected in this pass. Run a command only when a claim depends on its output, and keep it read-only and focused.

### Implementing and fixing (`incremental-implementation`, `definition-of-done.md`, `source-driven-development`, `verification-before-completion`, `receiving-code-review`, `test-driven-development`)

- Run each `incremental-implementation` increment as implement, run the focused existing checks, verify, complete the step's documentation checkpoint, then commit (one commit per item when you work from a list of accepted findings or work items). Never write a test to fill the skill's test step, and read its "run the test suite" and the stack-discovery section's full-suite step as the focused existing checks the plan or item names.
- Add a feature flag, rollback migration, or optional parameter only when the approved plan or an accepted finding specifies it.
- When an existing test fails only because of an approved behavior change, follow the rule in [engineering.md](engineering.md) for that case, which updates the test in the same increment; `incremental-implementation`'s rule that existing tests must pass after each increment does not authorize reverting the approved change or editing the test beyond that rule.
- Read `incremental-implementation`'s "no uncommitted changes remain" check as excluding plans, reviews, handoffs, and other working notes that are never committed.
- Under `verification-before-completion`, read "the full command" as the complete focused command that proves the claim, and skip its write-and-revert regression-test pattern because engineers author no tests.
- Put documentation sources in your handoff; add a source-citation comment only where the repository already uses that convention, and keep every comment within the comment rules in [documentation.md](documentation.md).
- Do not ship usage that `source-driven-development` would label `UNVERIFIED`: read the library source for the installed version as [engineering.md](engineering.md) describes, and stop and ask if the usage still cannot be grounded.
- Apply `definition-of-done.md` as a completion check inside [engineering.md](engineering.md); where they differ the guideline governs: test authoring is out of scope for engineers, the guideline's comment rules replace the checklist's "no comments needed" item, and decision records, feature flags, rollback work, and observability beyond the logging rules enter only when the approved plan or an accepted finding requires them.
- `test-driven-development`: an engineer uses only its stack-discovery and existing-test verification parts; do not author tests or invoke its test-first implementation cycle. Apply its JavaScript/TypeScript examples only to a matching stack. New tests belong to the SDETs under [testing.md](testing.md).
- Accepted findings are approved decisions. Use `receiving-code-review` to check each finding against the code before implementing it, and stop and ask under the stop rules in [engineering.md](engineering.md) when a finding is wrong, stale, or unclear. Do not reply in GitHub review threads, and do not remove code under the skill's unused-feature check unless a finding requires it.

### Reviewing code and verifying fixes (`code-review-and-quality`, `code-simplification`, `verification-before-completion`, `receiving-code-review`)

- Use the verdict, headings, finding fields, statuses, and destinations in [code-review.md](code-review.md). `code-review-and-quality`'s comment labels, `Approve` or `Request changes` verdict, and review template do not replace them.
- Report every supported finding. `code-review-and-quality`'s approve-when-imperfect standard, its advice to defer to the author's judgment, and its preference for a few high-conviction comments do not lower the review bar, drop a valid minor finding, or turn an unresolved finding into `Resolved`. Order findings by severity.
- Leave the working tree unchanged apart from your review report. Do not run `code-review-and-quality`'s mutation check that inverts a condition in the working tree, `code-simplification`'s change, test, and commit loop, or `verification-before-completion`'s write-and-revert regression pattern. Record the supported simplification or the missing proof in the report.
- Treat a skill's size and count thresholds, such as changed-line counts, file or function length, or nesting depth, as reasons to look closer. Report a finding only with evidence of a defect or contract mismatch, record a supported simpler design under `Suggestions`, and do not ask to split the branch or pull request.
- Backwards compatibility is top priority. Do not report a compatibility path as a dead-code artifact without caller and contract evidence that nothing depends on it.
- The comment rules in [documentation.md](documentation.md) decide comment findings. Do not flag an explanatory comment those rules require because a skill treats it as noise, and do not require source-citation comments in code unless the repository already uses that convention. Record documentation sources under the report's source documentation grounding section, and report usage marked unverified as a grounding finding.
- A skill's expectation that tests arrive with a change does not make missing tests a `Fix` finding. Judge them under the test review rules in [code-review.md](code-review.md) and record supported gaps as `Deferred to tests`.
- When verifying fixes, use `receiving-code-review` only to judge how the fix pass handled each finding: check its fixes and its reasons for not fixing against the code, without deferring to the reviewer or the fixer. Skip the skill's implementation steps and GitHub thread replies.
- When refreshing a review after fixes, do not add a finding from a skill's size threshold, a compatibility path it calls dead code, its view of comments, or its expectation that tests arrive with a change; record a new finding only under the severe-issue rule in [code-review.md](code-review.md).
- The rule in [code-review.md](code-review.md) that no agent reviews its own work is the independence requirement. `code-review-and-quality`'s multi-model review pattern adds no requirement for a different model.
- Under `verification-before-completion`, read "the full command" as the complete focused command that proves the claim. Do not run the entire suite.

### Code simplification in any read-only role or step

- `code-simplification`: do not run its change, test, and commit loop. Record the supported simplification instead.

### Writing and auditing tests

[testing.md](testing.md) holds the test-specific entries for `test-audit`, `python-testing`, `code-review-and-quality`, `source-driven-development`, and `verification-before-completion`.

### Security work

[security.md](security.md) holds the entries for `security-and-hardening` and `security-audit`.

### UI work and prototypes

[ui.md](ui.md) holds the entries for the UI skills and `prototype`.

### Documentation and release skills

`documentation-and-adrs`, `shipping-and-launch`, `git-workflow-and-versioning`, `ci-cd-and-automation`, and `observability-and-instrumentation` recommend changelogs, decision records, feature flags, staged rollouts, and new instrumentation. [documentation.md](documentation.md) and [platform-and-release.md](platform-and-release.md) set when each applies on this team.

## Writing

Every role applies [writing.md](writing.md) to everything it writes. If `no-ai-slop` or its `eval.md` cannot be read and applied, stop before writing Markdown and report the blocker.
