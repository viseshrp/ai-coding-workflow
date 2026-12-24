# AGENTS.md

## Purpose

This repository is a prompt-pack and workflow repository, not an application codebase.

Its primary job is to store and maintain a multi-phase AI coding workflow as copy-paste-ready Markdown prompts. Most work here is prompt curation, wording maintenance, workflow consistency, artifact naming consistency, and source-material preservation.

Future agents should optimize for:

- preserving workflow semantics,
- preserving phase boundaries,
- preserving self-contained prompts,
- keeping repeated policy blocks synchronized when intentionally duplicated,
- making only narrowly scoped, reviewable documentation changes.

## What This Repo Is

- A canonical set of phase-specific prompts under `prompts/`.
- A small source-material archive under `sources/`.
- A historical/refactored archive document under `archived/`.
- A model-agnostic agent team under `team/` and the reusable baseline guidelines it works by under `guidelines/`.
- A repository whose main outputs are Markdown prompt artifacts, not runnable code.

## What This Repo Is Not

- Not an app or library.
- Not a place to generate runtime workflow artifacts by default.
- Not a place for speculative architecture changes.
- Not a place to introduce automation, codegen, or prompt indirection unless explicitly requested.

## Primary Rule For Agents

Treat the prompt pack as a product. The prompt wording, artifact names, review gates, and phase boundaries are the behavior.

If you change wording that changes behavior, you are changing product logic.

## Repository Map

- `README.md`
  - Short quick start for the agent team and the phase prompts.
- `AGENTS.md`
  - This repository-level maintenance guide.
- `.gitattributes`
  - Text normalization; preserve LF-friendly text files.
- `prompts/01_...md` through `prompts/10_...md`
  - Canonical main-workflow phase prompts.
- `prompts/11_optional_complexity_audit_any_model.md`, `prompts/12_optional_ui_prototyping_any_model.md`, and `prompts/13_optional_security_audit_any_model.md`
  - Independent opt-in phases; their numbers do not extend the main workflow after phase `10`.
- `sources/current_skill_set.txt`
  - Preserved historical skill inventory. Its name does not make it a current synchronization target.
- `sources/original_scrappy_prompts.txt`
  - Earlier/raw source material.
- `sources/*.pdf`
  - Reference material that informed the workflow.
- `sources/chat_exports/`
  - Preserved chat/export context.
- `archived/agentic_coding_prompt_pack_refactored.md`
  - Historical consolidated/refactored prompt-pack document for reference/audit, not the main editable surface.
- `team/`
  - The agent team: `team/README.md` (org chart, Director charter, technical direction, how the Chief of Staff runs the team, scoping, the full and fix tracks, loops, independence rules, decision rights, escalation, status format), one role file per agent, grouped by team, and `team/templates/` with a skeleton for each ticket document whose headings no guideline lists in full.
- `guidelines/`
  - Reusable baseline guidelines that role files tell each agent to read. Each one copies rules from the phase prompts; `guidelines/README.md` indexes them.
- `scripts/check_team.py` and `.github/workflows/team-check.yml`
  - The team consistency check, added on explicit request, and the CI workflow that runs it: links, role hierarchy and sections, vendor names, archive skill links in `prompts/`, `team/`, and `guidelines/` against the archive's `main` tree, untouched `sources/`, and prompt-to-guideline synchronization.
- `.agents/` and `.codex/`
  - Not present in the repository. Do not create them unless explicitly asked.

## Canonical Editing Surface

Default to editing only:

- `prompts/*.md`
- `team/**/*.md`
- `guidelines/*.md`
- `scripts/check_team.py` and `.github/workflows/team-check.yml`, only to keep the check in step with the team and this file
- `README.md`
- `AGENTS.md`

Never edit, rename, or rewrite anything under `archived/` unless the user explicitly asks for archive work.

Do not create or populate `.agents/` or `.codex/` unless explicitly asked.

## Immutable Source Material - Hard Rule

Everything under `sources/` is immutable original or reference input. NEVER create, edit, rewrite, rename, move, format, normalize, regenerate, or delete a file under `sources/`.

This prohibition includes:

- `sources/original_scrappy_prompts.txt`,
- `sources/current_skill_set.txt`, despite its name,
- every file under `sources/chat_exports/`,
- every PDF and any future file placed under `sources/`.

Do not include `sources/` in repository-wide replacements, threshold updates, formatting passes, skill synchronization, archive refreshes, or wording cleanup. Read these files when provenance is needed, but apply derived changes only to canonical prompts, `README.md`, or `AGENTS.md`.

If a task appears to require changing a source file, stop and ask instead of modifying it. A broad request such as "change all mentions" does not override this rule.

## Core Product Constraints

These are the main design constraints that define this repo:

- No skill router. Each prompt lists its skills with explicit GitHub links, including required skill dependencies. Generated prompts must embed their complete skill links and handling rules. Fetch linked skills and required companions from GitHub; do not depend on local skill repositories, installed slash commands, or earlier prompt text.
- No conflict of intent. The linked skills come from different authors and were written for other workflows. No phase may leave a skill directive in conflict with the phase contract or with another linked skill. Every `## Skill Handling Rule`, checked-in or generated, states that no linked skill outranks another, how to settle a disagreement, and that phase's known conflicts with their resolutions.
- Prompts are intentionally self-contained, even when that creates duplication. This applies to `prompts/`. Role files under `team/` load the baseline guidelines under `guidelines/` by link on purpose; that indirection is the design of the team and does not extend to phase prompts.
- Phases are independent. A phase prompt depends on another phase only through an artifact that phase produced and this phase reads, or a chat handoff it is given. It names that artifact and describes its content, not the phase that wrote it or how that phase works. Apart from naming its own next step in its handoff or routing, a phase does not say which later phase owns work it leaves undone, describe what another phase does, or explain how a later phase makes a deferral safe. It states its own boundary instead, such as `Do not author tests`. Status and destination values in review artifacts name the kind of work, not a phase number; a routing destination that names a phase's own next step, such as `TEST_AUDIT.md`'s `09` and `07`, is a handoff. Generated prompts follow the same rule. Removing a description of another phase is not a lost requirement when this phase keeps its own boundary and the owning phase keeps the rule. `README.md` and this file describe the whole workflow and may name every phase.
- Prompts are language-agnostic by default. Put language-specific guidance in clearly labeled subsections organized by language, and apply it only when the target repository uses that language or framework.
- Every checked-in phase prompt and every generated downstream prompt must include `no-ai-slop` and its `eval.md`. For every Markdown document a phase creates or revises, make them a hard requirement and the ultimate writing guide. They are the final authority for prose and presentation after the prompt's factual, technical, structural, and output requirements are satisfied. Require the model to apply the skill while drafting, run the evaluator before saving each Markdown artifact, and stop before writing Markdown if either file cannot be read and applied. Let `no-ai-slop` win over conflicting writing-style guidance, but never let it change scope, meaning, required structure, artifact names, constraints, or evidence. Ignore its draft-request, detection-mode, and mandatory `What changed` workflow unless the phase explicitly asks for them.
- The prompt is the contract for the target model in that phase.
- Each workflow phase should have exactly one prompt input. If the previous phase generates that prompt, the generated artifact is the only prompt for the next phase and should replace any separate checked-in prompt for that same step.
- Repeated policy blocks are duplicated on purpose; do not replace them with references like "same as prompt 07".
- The workflow is model-agnostic. Any capable repo-aware model or agent may run every phase, including generated-prompt passes. Do not name a specific model or vendor in prompts, generated prompts, filenames, or artifact names.
- The default planning artifact is a combined `FEATURE_SPEC_AND_PLAN.md` plus a separate `EXECUTION_PROMPT.md`.
- `SPEC.md` plus `IMPLEMENTATION_PLAN.md` is not the default in the current pack; it is only a fallback or special case.
- The main planning pass, plan-revision pass, implementation pass, and review-fix pass are driven by generated artifact prompts, not by separate checked-in prompt files.
- Execution phases must require the model to stage changes with `git add`, create commit(s), push the current branch, and create a pull request only if the current branch does not already have one.
- If an execution prompt needs a fallback way to check whether a pull request already exists for the current branch, it should use GitHub CLI (`gh`) only for that fallback rather than inventing duplicate-prone behavior.
- Execution phases must also require the model not to stage or commit workflow-generated artifacts such as `DRAFT_PLAN.md`, `INITIAL_PLANNING_PROMPT.md`, `FEATURE_SPEC_AND_PLAN.md`, `EXECUTION_PROMPT.md`, `PLAN_CRITIQUE.md`, `PLAN_REVISION_REQUEST.md`, `PLAN_REVISION_SUMMARY.md`, `PLAN_REVISION_VERIFICATION.md`, `REVIEW.md`, `WALKTHROUGH.md`, `REVIEW_FIX_PROMPT.md`, `REVIEW_FIX_VERIFICATION.md`, `FOLLOWUP.md`, `TEST_AUDIT.md`, `UI_PROTOTYPE.md`, and files under `.ui-prototypes/` or `.security-audit/` unless the user explicitly asks for that. The execution lists in `01`, `04`, `08`, and `09` carry this full set; keep them synchronized.
- Documentation is a required checkpoint at every planning, implementation, review, verification, and handoff stage. Each checkpoint must explicitly record either the durable documentation files/sections updated and their validation evidence, or an evidence-based `Not applicable` decision. Implementation and fix phases must complete applicable documentation in the same change set; phases `09` and `10` may only verify and escalate a gap because their scopes forbid documentation edits. Phase `09` reports, without stopping on, a gap that `REVIEW.md` records under a `Declined by human` or `Deferred to human` finding and no `FOLLOWUP.md` item addresses, or whose `TEST_AUDIT.md` finding the human declined in the `## Declined Audit Findings` section of `FOLLOWUP.md`. A gap recorded under such a review finding does not count as an unresolved checkpoint in `05` or as a missed issue in `06`, and the review-fix pass leaves it unfixed; phase `10` records no new finding for it unless a `FOLLOWUP.md` item addresses it, but still withholds its pass statement.
- The final test-writing phase must require the fewest meaningful tests, small readable test functions/helpers, the repository's native test-framework APIs where available, and at least 85% coverage for new or changed lines.
- Before using its skills, phase `09` must fetch and completely read each shared and applicable language-specific `SKILL.md` and the required `no-ai-slop` evaluator from their GitHub links.
- Phase `09` may change test files only. It must not generate another prompt, plan, review, walkthrough, summary, or workflow artifact, and it must not retain, stage, or commit generated coverage output.
- Phase `10` is a read-only independent test audit by any capable repository-aware agent. It must fetch and completely read the generic `test-audit` skill, its applicable Python or JavaScript/TypeScript sections, the other explicitly linked skills, and the required `no-ai-slop` evaluator.
- Phase `10` may create or update only `TEST_AUDIT.md`. It must not edit code, tests, documentation, configuration, dependencies, Git state, or pull-request state.
- Phase `10` routes test-only findings back to `09` and other findings to phase `07`, where only `AGREE`d items enter `FOLLOWUP.md` for `08`. A test-only finding that `09` reported as unsupported with evidence, and that `10` still holds, also goes to `07` for a human decision. So does a test-only finding that is still `Open` after three phase-`09` correction attempts. Human review of the audited test diff is the terminal workflow step after phase `10` passes.
- Runtime artifacts such as `DRAFT_PLAN.md`, `FEATURE_SPEC_AND_PLAN.md`, `REVIEW.md`, `FOLLOWUP.md`, `TEST_AUDIT.md`, and similar files are outputs described by prompts. They are not part of the default checked-in source set for this repo.

## Canonical Workflow Phases

The numbered prompt files define the workflow order and should stay in sequence.

1. `01_initial_exploration_any_model.md`
   - Clarifies a vague idea.
   - Reads `UI_PROTOTYPE.md` and the selected `.ui-prototypes/<slug>/` files as read-only design input when optional phase `12` ran, and carries the selection into both generated artifacts.
   - Produces `DRAFT_PLAN.md` and `INITIAL_PLANNING_PROMPT.md`.
   - The planning prompt produced here is the final paste-ready prompt for the main planning pass.
   - The main planning phase is driven by that generated artifact rather than by a separate checked-in prompt file.
2. `02_plan_critique_any_model.md`
   - Critiques the locked planning artifacts.
   - Produces `PLAN_CRITIQUE.md`. Produces `PLAN_REVISION_REQUEST.md` only when `Ready to execute` is `No`, or when it is `Yes` and the human asks to address non-blocking issues.
   - Sets `Ready to execute: Yes` only when no blocking issue and no missing user decision remains and, on a later pass, every carried-forward item is resolved or recorded with evidence as invalid. A `Yes` verdict locks the plan: the next step is execution with `EXECUTION_PROMPT.md`, any earlier `PLAN_REVISION_REQUEST.md` is superseded, and phase `03` does not run.
   - The generated `PLAN_REVISION_REQUEST.md` is the final paste-ready prompt for the plan revision pass.
   - That revision pass may update only `FEATURE_SPEC_AND_PLAN.md` and `EXECUTION_PROMPT.md` and must produce `PLAN_REVISION_SUMMARY.md`, which records the previous and revised wording (or `Removed`) of every changed or removed `EXECUTION_PROMPT.md` instruction.
   - On re-entry from `03`, it and its generated revision prompt read `PLAN_REVISION_VERIFICATION.md`, the prior `PLAN_CRITIQUE.md`, and `PLAN_REVISION_SUMMARY.md`. It updates `PLAN_CRITIQUE.md` in place and carries forward every unresolved, remaining, or new issue and pending user decision.
   - Gives each critique item a stable identifier, such as `PC-1`, keeps it across passes, and writes `PLAN_CRITIQUE.md` to the target repository root rather than answering only in chat. `PLAN_REVISION_SUMMARY.md` and `PLAN_REVISION_VERIFICATION.md` refer to critique items by that identifier.
3. `03_plan_revision_verification_any_model.md`
   - Runs only after a plan revision pass. If `PLAN_REVISION_SUMMARY.md` is missing, it stops, reports that no revision pass ran, and creates no `PLAN_REVISION_VERIFICATION.md`.
   - Verifies that the revision addressed the critique, using `PLAN_CRITIQUE.md`, `PLAN_REVISION_SUMMARY.md`, and the revised planning artifacts. It compares the revised `EXECUTION_PROMPT.md` with the previous and revised wording recorded in `PLAN_REVISION_SUMMARY.md` and with the critique; a changed or removed instruction without recorded previous wording is a blocking gap.
   - Produces `PLAN_REVISION_VERIFICATION.md`.
   - If issues remain, the workflow returns to `02`; this phase does not author an alternate `PLAN_REVISION_REQUEST.md`.
   - Locked execution is then driven by the generated `EXECUTION_PROMPT.md` plus `FEATURE_SPEC_AND_PLAN.md`; there is no separate checked-in execution prompt file. A `Ready to execute: Yes` verdict in `02` locks the plan directly, without `03`.
4. `04_review_branch_any_model.md`
   - Reviews implemented changes.
   - Runs in a fresh session or agent without the implementation or review-fix context, and stops and asks for a fresh reviewer otherwise.
   - Produces `REVIEW.md`, `WALKTHROUGH.md`, and `REVIEW_FIX_PROMPT.md`.
   - Defines the finding statuses `Open`, `Partially Resolved`, `Resolved`, `Invalid Finding`, `Deferred to tests`, `Declined by human`, and `Deferred to human`; on a later pass, adopts new issues recorded by `05` into `REVIEW.md` under their assigned identifiers without reposting them.
   - Records a `Pre-existing` defect, one the base code already has and the branch does not introduce, worsen, newly reach, or depend on, under `Suggestions` with that label, outside the verdict and `REVIEW_FIX_PROMPT.md`.
   - Applies only the matching items of a repository-owned review checklist, when repository instructions identify one, read at the base revision on `main`. Creates no checklist and treats a missing one as no finding.
   - On the first pass, stops at a findings approval gate after `REVIEW.md` and `WALKTHROUGH.md` and before `REVIEW_FIX_PROMPT.md`; a later pass reruns it only for `Review fix` findings that `REVIEW.md` holds as `Open` or `Partially Resolved` with no approved fix scope when the pass starts, such as a severe missed issue that `06` records. It lists the `Review fix` findings with a proposed fix scope for each, blocking ones included and non-blocking ones left out by default, and waits for the human. It records each approved fix scope in `REVIEW.md` and marks each left-out finding `Declined by human` with the human's reason. Later passes that follow `05` ask nothing: a new issue that a fix introduced, or an existing finding that a fix reopened or added an occurrence to, takes that fix's scope in addition to its own, a non-blocking finding whose correction exceeds its scope becomes `Deferred to human`, and only a blocking one stops to ask.
   - The generated `REVIEW_FIX_PROMPT.md` is the final paste-ready prompt for the review-fix pass. It lists only the approved findings with their approved fix scopes. A fix that would go beyond its scope is left undone and reported for a non-blocking finding, and stops to ask for a blocking one; a decline there is recorded in the pull-request description with the finding's attempt number.
5. `05_verify_review_fixes_any_model.md`
   - Verifies the review-fix pass.
   - Runs in a fresh session or agent without the implementation or review-fix context, and stops and asks for a fresh verifier otherwise.
   - Produces `REVIEW_FIX_VERIFICATION.md`, recording its baseline and compared revisions under `## Verification Basis`, using `04`'s finding statuses verbatim and recording each new issue introduced by a fix with `04`'s finding fields and an identifier that continues `REVIEW.md`'s sequence.
   - Checks each fix against its approved fix scope and records a change outside it as a new issue whose correction undoes it; undoing a change it already recorded as outside a scope counts as inside that scope. Marks a non-blocking finding left unfixed for scope `Deferred to human` and a blocking one whose decline the pull-request description records `Declined by human`, and carries `Declined by human` and `Deferred to human` findings forward unchanged. Records a new occurrence that a fix introduced of a declined or deferred finding's defect as a new issue that cites that finding.
   - If approved review-fix findings or required current-phase checks remain unresolved and need a code, documentation, or fix-prompt change, the workflow returns to `04`; test-only `Deferred to tests` findings stay tracked in the review artifacts. When the only unresolved items are required checks blocked by an unavailable environment, credential, or access precondition, it keeps them pending, reports the exact missing precondition to the human, and stops instead of returning to `04`; rerun `05` when the precondition is available. This phase does not author an alternate `REVIEW_FIX_PROMPT.md`.
   - Records `Fix Attempts` for each finding. When a `Review fix` finding is still unresolved after three review-fix passes attempted it, it stops and asks the human instead of returning to `04`; `04` assigns that finding to another `REVIEW_FIX_PROMPT.md` only with the human's direction.
6. `06_refresh_review_and_walkthrough_any_model.md`
   - Refreshes final `REVIEW.md` and `WALKTHROUGH.md` after fixes.
   - Lists each `Deferred to human` and `Declined by human` finding in its handoff to `07`, so the human can raise any of them there.
   - When it discovers a severe missed issue, including missing durable documentation, it records the issue in `REVIEW.md` as a new finding with `04`'s finding fields, status, and destination rules, and stops and asks. For a `Review fix` finding it also states that the workflow returns to `04`, whose incremental pass produces the next `REVIEW_FIX_PROMPT.md`; a test-only finding is recorded as `Deferred to tests`. A documentation gap that `REVIEW.md` or `REVIEW_FIX_VERIFICATION.md` records under a `Declined by human` or `Deferred to human` finding is not a missed issue; `06` lists that finding in its handoff.
7. `07_human_code_walkthrough.md`
   - Starts human review with a brief prose overview of the code and explains success/error flows alongside semantic blocks.
   - Proposes a review depth for each file, which the human confirms: `Full` for files that touch public interfaces, security boundaries, persistent data, money, concurrency, or error recovery, or when that is unclear, and `Summary` for the rest. A `Summary` file gets one response with its changed signatures, what changed and why, inputs and outputs, side effects, success and error paths, and supported concerns; `deeper` switches it to `Full`. Both depths keep the documentation checkpoint, `RESOLVE`, and Viewed-state verification.
   - Reviews a `Full` file in small semantic blocks, one per response, with excerpts for references defined outside the block, and discusses the human's questions before continuing.
   - Explains each block in a fixed response format: a concrete sample of the data the block works on, with the value of each argument and constant the block does not define; a numbered section per symbol with its code and bold-labeled bullets for the overview, the change, an example run that steps over the lines with the sample's values, the other paths, and worked numbers; and a closing line that asks whether the block is clear and names the next block for `next`. The example run comes from reading the code and is not runtime evidence.
   - Does not tutor, quiz, or grade the human. When every file is resolved, it waits for the final go-ahead, which is the human's explicit statement in chat that the walkthrough is complete.
   - Does not bring up `REVIEW.md` findings itself. When the human raises one, including from `06`'s unfixed-findings list, it checks the concern against the code, and the item enters `FOLLOWUP.md` only after `AGREE`.
   - Creates `FOLLOWUP.md` only from explicitly agreed items and explicitly declined audit findings. When the first walkthrough agrees no item, it creates no `FOLLOWUP.md`, skips `08`, and hands off to `09`.
   - On re-entry from `10`, discusses routed `TEST_AUDIT.md` findings against the code and records only `AGREE`d corrections, citing the finding identifier. It records a finding the human explicitly declines by identifier, with the human's reason, under `## Declined Audit Findings` in `FOLLOWUP.md`. If every routed finding is declined, `08` and `09` are skipped and the workflow goes to the next phase-`10` pass.
8. `08_implement_human_followup_any_model.md`
   - Implements only unchecked human-approved `FOLLOWUP.md` implementation items. Leaves checked items and the `## Declined Audit Findings` section unchanged, leaves test-authoring items unchecked, and makes no commit when no unchecked implementation item remains.
   - Records verification evidence directly under each completed item in `FOLLOWUP.md`, and reads `TEST_AUDIT.md` when an item cites a finding identifier.
9. `09_write_focused_tests_any_model.md`
   - Writes the smallest meaningful focused test set for the final branch state.
   - Treats each unchecked `FOLLOWUP.md` test-authoring item as required test work and reports its disposition in chat without editing `FOLLOWUP.md`.
   - Is explicitly model- and language-agnostic and must not rely on vendor-specific behavior, tooling, or a language-specific framework outside its labeled guidance.
   - Fetches and completely reads its relevant skills and required evaluator from their GitHub links before using them.
   - Requires at least 85% coverage for new or changed lines.
   - Uses a property-based test only with an already-installed library, and a differential test only with a previous or reference implementation still callable in the repository. Never skips, disables, deletes, or loosens an existing test, or adds a retry, to get a passing run.
   - Changes test files only and generates no downstream prompt or workflow artifact.
   - Hands the resulting test diff to phase `10` for independent audit.
10. `10_test_audit_any_model.md`
   - Reviews the final test diff and the production seams it requires.
   - Is explicitly model- and language-agnostic, with Python and JavaScript/TypeScript guidance supplied by the linked generic `test-audit` skill.
   - Remains read-only except for creating or updating `TEST_AUDIT.md`.
   - Keeps stable finding identifiers and `Open`, `Resolved`, or `Declined by human` statuses across audit passes, and never reposts an existing finding.
   - Verifies and records the disposition of each unchecked `FOLLOWUP.md` test-authoring item; an unsupported or incomplete disposition blocks a pass.
   - Audits property-based and differential tests against their requirement source and oracle independence, and records an unsupported weakening of an existing test or of test, coverage, lint, or CI configuration as a Blocking Issue.
   - Marks a finding `Declined by human` only when the `## Declined Audit Findings` section of `FOLLOWUP.md` records the human's decline.
   - Routes test-only findings to `09` and other supported findings to `07`, routes a test-only finding that `09` disputed with evidence and that the audit still holds to `07`, routes a test-only finding that is still `Open` after three phase-`09` correction attempts to `07`, and hands a passing audit to the human reviewer, which ends the workflow.

### Optional independent phases

11. `11_optional_complexity_audit_any_model.md`
    - Runs only on an explicit repository complexity-audit request, including backend work.
    - Uses `ponytail-audit` and its `ponytail-review` companion to produce evidence-backed findings in chat.
    - Remains read-only, including files, documentation, Git, and pull-request state. Creates no report artifact or downstream prompt.
    - Ranks findings by maintenance benefit, confidence, and risk; selected findings return to `01` or the existing human-approval path before implementation.
12. `12_optional_ui_prototyping_any_model.md`
    - Runs only on an explicit UI-prototyping request before planning; does not follow phase `10`.
    - Uses `prototype`, its required `PICKER.md`, `emil-design-eng`, and `modern-web-guidance` with its applicable archived guides for isolated web UI variants. Resolve a compatible approach before building native UI prototypes.
    - May write only owned preview files under `.ui-prototypes/<slug>/` and `UI_PROTOTYPE.md` in the target repository root. Does not change production code, tests, durable documentation, dependencies, configuration, Git, or pull-request state.
    - Requires browser evidence and explicit human selection. Keeps selection pending when no choice was made, and verification pending when required checks could not run.
    - Hands the selected direction and `UI_PROTOTYPE.md` to `01` when planning is requested. Selection does not authorize production integration or automatic cleanup.
13. `13_optional_security_audit_any_model.md`
    - Runs only on an explicit repository security-audit or penetration-style review request, including backend work; does not follow phase `10`.
    - Uses `security-audit` in its full audit mode with its required companions, report schema, and two validators, plus the domain companions that reconnaissance selects.
    - Writes only to `.security-audit/run-<N>/` in the target repository root. Keeps the rest of the repository, its documentation, ignore rules, Git, and pull-request state read-only, and reports whether version control ignores the directory.
    - Stops before reconnaissance when the environment lacks fresh-context delegation, a local Node.js runtime for the validators, or a writable `.security-audit/` directory. Runs target code only inside the sandbox the skill requires; otherwise the audit stays source-only and decisive runtime facts become `needs_validation`.
    - Puts only independently verified records in `findings.json`, gives severity only to `confirmed` records, and ends either with both validators passing or with `run_status: "incomplete"` and its reason.
    - Selected findings, cited by fingerprint, return to `01` or the existing human-approval path before implementation.

These phases are optional entry points, not a continuation of the main workflow. Human review after a passing phase `10` remains terminal. Keep the three independent phases out of the main workflow's sequential diagram and required run instructions. Phase `12` is exploration, so the execution-phase commit, push, and PR requirements do not apply to it. Keep prototype files and `UI_PROTOTYPE.md` out of later commits unless explicitly requested. Phase `13` commits nothing either. Keep files under `.security-audit/` out of later commits unless explicitly requested; the execution phases' do-not-commit lists name that directory.

Do not renumber these files casually.

If a new phase is added, preserve the numbered sequence and update all places that enumerate the prompt list.

### Handoffs

Every phase and generated prompt ends by naming the next step, so the workflow can continue in a fresh session without chat history: `01` names the planning pass, and the planning pass names `02`. `02` names execution on `Yes`, or the revision pass and then `03` on `No`. The revision pass names `03`, and `03` names execution or `02`. Execution names a fresh-session `04`. `04` names the review-fix pass and `05`, or `06` when no approved `Review fix` finding is unresolved. The review-fix pass names a fresh-session `05`. `05` names `06` or `04`, or stops for a human decision at the three-attempt limit, and `06` names `07` or `04`. `07` names `08`, `09`, or the next `10` pass. `08` names `09`, `09` names `10`, and `10` names `09`, `07`, or human review. `10` reads `REVIEW.md`, `REVIEW_FIX_VERIFICATION.md`, and `FOLLOWUP.md` for deferred and follow-up items, and asks for phase `09`'s chat handoff when it is not supplied.

A handoff names the next step; it does not describe how that step works. A phase that is re-entered, such as `04` after `05` or `06`, learns what happened from the artifacts it reads, not from a description of the phase that sent it back.

## Prompt Anatomy

Most phase prompts follow a predictable structure:

1. Title and any copy-paste-safe phase context that belongs inside the prompt artifact itself.
2. `## Skills`
3. `## Skill Handling Rule`
4. Optional `## Engineering Contract`
5. Optional artifact-policy sections such as default planning artifact reduction.
6. `## Prompt`
7. Required outputs or required final response sections.

When editing a prompt:

- preserve the structure unless the task explicitly changes the prompt format,
- preserve copy-paste friendliness,
- keep non-prompt repo-usage notes out of the prompt body unless they are part of the actual contract for the target model,
- keep instructions concrete,
- keep artifact names exact,
- avoid hidden dependencies on other files beyond what the prompt explicitly names.

### Lossless prompt maintenance

Wording cleanup must preserve every original requirement and all later authorized additions. Do not compress explicit checklists, evidence fields, examples, exceptions, conditions, priorities, stop rules, skill links and companions, output structures, or phase permissions into a summary. Preserve intentionally repeated, self-contained contracts; removing repetition is not a reason to remove detail from a standalone prompt or its generated downstream prompt.

Before changing a repeated rule, compare all applicable copies and generated-prompt instructions with the pre-change version. Resolve a conflict explicitly within the existing scope instead of silently relaxing a requirement, model role, platform obligation, verification gate, or write boundary. Writing-style guidance cannot shorten contractual detail or change meaning.

For a multi-commit cleanup or restoration, audit every affected commit against the session's starting version as well as the final diff. Trace removed requirements to their complete retained or restored wording, or to an explicit user-authorized change. Inspect complete generated planning, revision, execution, and review-fix prompts separately; a producer's claim that its output is complete is insufficient. Keep verification fixtures outside the prompt-pack repository and do not add runtime workflow artifacts to the canonical source set.

## Synchronization Map

Several sections are intentionally repeated across prompts. If you edit one, search for all copies and decide whether all copies must change in the same patch.

### `## Skill Handling Rule`

Present in all prompt files `01` through `13`.

Expectation:

- Keep the rule semantically aligned everywhere.
- The exact phrasing can vary slightly only if the phase genuinely requires it.
- Match handling instructions to the phase: include downstream-prompt rules only in prompt producers, skill-specific restrictions only where that skill is linked, and artifact-writing instructions only where files may be written. Keep shared constraints aligned without copying inapplicable procedures.
- Do not weaken the rule in one phase without a deliberate reason.
- Keep the skill-against-skill rule identical in every phase `01` through `13`: no linked skill outranks another; the prompt and any locked or approved task artifacts settle a disagreement; where they are silent, the option inside the approved scope with the smaller change applies; a material choice stops and asks. Keep the adjacent rule with it: a skill's named tools, slash commands, sub-agents, MCP servers, hooks, modes, personas, output templates, file-saving steps, and approval, pause, or stop-turn routines apply only where the prompt adopts them, and a skill's partial-read instruction does not relax the complete-read rule.
- Keep each phase's known-conflict list specific to the skills that phase links. Phases `01` through `08` carry it under `Resolve these known conflicts as follows:`, phases `09` and `10` under `In particular:`, and phases `11` through `13` in prose. The generated planning, execution, revision, and review-fix Skill Handling Rules carry the lists for their own skills. `02` also requires the revised `EXECUTION_PROMPT.md` to retain the execution list, and `03` verifies it against the list in `PLAN_REVISION_REQUEST.md`.
- A known-conflict entry names the skill, the conflicting directive, and the phase rule that replaces it. Ground each entry in the archived skill text. When a linked skill or its archived snapshot changes, re-read the skill and its required companions completely and update every phase that links it; an entry that attributes to a skill a directive its archived snapshot does not contain is a defect. General wording kept to cover more than one snapshot, such as `any dials`, is acceptable.
- Phase `13` is the one phase that adopts a skill's own output files, sub-agents, and scripts: `security-audit`'s run files, delegated hunters, critics, and verifiers, and two validators, all confined to `.security-audit/run-<N>/` in the target repository root. Keep its resolutions together: full audit mode without the skill's mode question; the complete-read rule covering the core files and the selected domain companions; a `skill/` copy of the archive files as the skill directory; the in-repository output directory in place of the skill's home-directory default, with the ignore check reported instead of enforced and no ignore rule edited; this prompt's stop rules over the skill's never-stop-mid-phase rule, with `run_status: "incomplete"` recorded first; scratch-only harnesses that are not test authoring; described, never applied, remediation; severities and verdicts that are not review finding statuses; and no repository contents sent out for dependency advisories. Do not copy this adoption into another phase.
- Keep these recurring resolutions aligned where their skills are linked: one question at a time in `01`; no skill-owned output files; no assume-and-proceed pattern; no test authoring, feature flag, rollback, observability, or architecture-record work added on a skill's say-so; `code-review-and-quality`'s labels, verdict, approval standard, size thresholds, mutation check, and dead-code view of compatibility paths; `code-simplification`'s editing loop in read-only phases; `source-driven-development`'s citation comments and `UNVERIFIED` label; `verification-before-completion`'s full-command and write-and-revert wording; `incremental-implementation`'s increment cycle; `definition-of-done.md` under the Engineering Contract; `receiving-code-review`'s implementation steps and GitHub thread replies; and each skill's role in `07`.

### Archive-only skill dependencies

Every skill mentioned in the workflow must be sourced from `viseshrp/ai-skills-archive`. Before using an applicable skill, fetch and completely read its `SKILL.md`, all required evaluators (including `eval.md`), and all required dependencies and companion resources recursively from that archive repository. Include explicit archive links for those resources in every prompt that uses the skill, including generated prompts. Do not load skill material from upstream or official repositories, installed local copies, or memory. Preserve conditional activation rules, including skipping UI-only skills for backend-only work.

All executable skill references and required companions must use explicit links into `https://github.com/viseshrp/ai-skills-archive`, including evaluators, checklists, patterns, examples, and procedures referenced by another skill. Verify archived paths and dependency links before handoff, with `python3 scripts/check_team.py`, which checks every archive link in `prompts/`, `team/`, and `guidelines/`; resolve relative resource references to their archive copies. If a required resource is missing, report the exact path and stop rather than fetching an upstream or official-source replacement. Keep source metadata and optional related-skill mentions inactive. This source rule governs skill material, not the target-library API/version documentation already required by the Engineering Contract.

Keep dependency loading separate from permission to act: companions do not authorize test writing outside `09`, implementation during review, optional bootstrap scripts, new artifacts, or unrelated hardening or optimization work. Apply UI-only reference sections only when UI work is active. Generated prompts must carry the complete applicable archive links, dependency scope limits, and archive-only handling rule.

### Universal plain-language skill

`no-ai-slop` is required in:

- every checked-in phase prompt from `01` through `13`,
- the generated planning prompt specified by `01`,
- the generated execution prompt specified by `01`,
- the generated revision prompt specified by `02`,
- the generated review-fix prompt specified by `04`.

Each phase must link both `SKILL.md` and `eval.md`. For every Markdown document the phase creates or revises, `no-ai-slop` is a hard requirement and the ultimate writing guide. It is the final authority for prose and presentation after the prompt's factual, technical, structural, and output requirements are satisfied. Apply its editing principles while drafting, run its evaluator before saving each Markdown artifact or sending the final response, and stop before creating or revising Markdown if either file cannot be read and applied. Let it win over conflicting writing-style guidance, but preserve the prompt's control over scope, meaning, required structure, artifact names, constraints, and evidence. Ignore the draft-request, detection-mode, and mandatory `What changed` workflow unless the phase explicitly asks for them.

### `## Engineering Contract`

Present in:

- `prompts/01_initial_exploration_any_model.md` (downstream contract to embed)
- `prompts/02_plan_critique_any_model.md`
- `prompts/03_plan_revision_verification_any_model.md`
- `prompts/04_review_branch_any_model.md`
- `prompts/05_verify_review_fixes_any_model.md`
- `prompts/06_refresh_review_and_walkthrough_any_model.md`
- `prompts/08_implement_human_followup_any_model.md`
- `prompts/09_write_focused_tests_any_model.md`
- `prompts/10_test_audit_any_model.md`
- `prompts/11_optional_complexity_audit_any_model.md`
- `prompts/12_optional_ui_prototyping_any_model.md`
- `prompts/13_optional_security_audit_any_model.md`

Expectation:

- This is the main cross-phase policy block.
- Changes here are high-impact and must be propagated deliberately.
- If you change policy semantics, review every copy before finishing.
- Keep implementation requirements aligned with review criteria: compatibility priority, justified dependencies, idiomatic code, readable types, string-transformation examples, and scope-limited regression and meta-content checks. Embed applicable requirements in generated execution/fix prompts and phase `08`; preserve the existing exceptions and test-authoring boundaries. Verify the actual generated contracts before handoff rather than relying on the producer instructions alone.
- Keep the two closing `### Git and verification` rules identical in `01` through `06` and `08`: run the existing build, lint, static, and focused existing-test checks before pushing, and do not weaken a check so that a change passes. Carry both into the generated execution prompt's execution rules, the generated review-fix prompt's focused verification, and phase `08`'s execution rules; `02` requires the revised `EXECUTION_PROMPT.md` to retain them. Review and verification phases report an unauthorized weakened check as a blocking finding; a test or check updated to assert intended behavior, and a consolidated or removed test whose contract retained coverage still proves, are not weakened checks. Phases `09` and `10` carry the test-specific versions. An existing test that fails only because a cited intended behavior change replaces what it asserts is the one case where a pass edits a test to get a passing run: the pass that made the change updates it in the same change set, limited to what the replaced behavior requires, and that update is not a weakened check.
- Preserve the full documentation-grounding and latest-API requirements. Identify the installed or explicitly approved version, ground 100% of usage in its documentation without assumptions, flag outdated APIs, and stop and ask if latest-API usage needs an unapproved upgrade or conflicts with compatibility. Do not silently relax either requirement.
- Preserve the prohibition on depending on undocumented or private third-party internals in every `### Dependencies, frameworks, and documentation grounding` copy (`01` through `06` and `08`). An unavoidable dependency requires a stop-and-ask unless the approved plan accepts it, plus a code comment on why, what pins it, and what an upgrade would break; review-only phases flag it and name the documented alternative. Reading library source to understand documented behavior does not authorize such a dependency.
- Preserve strict Linux and Windows support and the original statement that Mac is not a concern. If existing or approved platform requirements conflict, stop and ask; do not silently waive Linux/Windows support, drop required platform support, or expand scope.
- Preserve each explicit comment and documentation requirement, including string-transformation examples, explanatory comments for every non-obvious change, junior-reader context, no task meta commentary, stale-comment cleanup, docs-location discovery, append/create behavior, and no changelog. Complete applicable durable documentation during authorized implementation and fixes; review-only phases identify and route gaps without editing it, and cannot use their write restrictions as a `Not applicable` justification.
- `01` includes the downstream Engineering Contract for the generated planning prompt to embed in `EXECUTION_PROMPT.md`; keep that complete contract synchronized too.
- `09` uses a test-focused Engineering Contract; keep its shared scope, verification, artifact, and Git rules aligned while preserving its explicit authorization to write tests.
- `10` uses a read-only audit contract; preserve its prohibition on code, test, documentation, configuration, dependency, Git, and pull-request mutations.
- `11` uses a fully read-only complexity-audit contract with chat-only output. `12` uses an isolated exploration contract with only its named preview files and `UI_PROTOTYPE.md` writable; preserve the production, test, dependency, configuration, and Git boundaries. `13` uses a security-audit contract with `.security-audit/run-<N>/` as its only writable location and the rest of the target read-only; preserve its three preconditions, its execution-safety rules, including the ban on copying real secret values into any output, and its finding bar.

The `### Tests` subsection is deliberately phase-specific:

- phases `01`, `02`, `03`, `05`, and `08` state only the no-authoring boundary, without naming or describing the phase that writes tests; `01`'s downstream contract and `08` also state the exception for an existing test that an intended behavior change breaks,
- phases `04` and `06` carry concise review-only test criteria,
- phase `09` owns the complete test-authoring contract,
- phase `10` owns the independent test-value audit and finding-routing contract,
- do not copy phase `09`'s detailed test-framework or language-specific rules back into every Engineering Contract.

Phases `04` through `06` record test-only findings, including missing integration tests and final coverage proof, with status `Deferred to tests` and destination `Tests`; phases `09` and `10` read them from the review artifacts. Keep their identifiers, severity, evidence, and required scenarios in existing review artifacts. They do not block the earlier handoff once all approved `Review fix` findings, required current-phase checks, and documentation checkpoints pass. Keep the overall result for whether all valid blocking and non-blocking findings are resolved at `No` while any valid finding is deferred, declined, or unresolved, and report current-stage readiness separately. Production defects, failed acceptance behavior, and missing required runtime verification cannot use that deferral. An existing test that fails only because it asserts behavior that a cited locked requirement, review finding, or approved `FOLLOWUP.md` item explicitly replaces is fixed by the execution, review-fix, or follow-up pass that made the change: that pass updates the test in the same change set, changes only the assertions, inputs, expected errors, and test data that the replaced behavior requires, removes a test or case only when the behavior it checks no longer exists, and adds no new tests. Execution and review-fix passes record each update in the pull-request description so a fresh-session `04` or `05` can check it, and `08` records it in the item's evidence in `FOLLOWUP.md`, which `10` re-runs. A review-fix update counts as inside the finding's approved fix scope. `04` and `05` accept a limited update, report an update that drops or loosens anything else as a weakened check, and record an existing test that still fails only for that reason as a `Review fix` finding. Phase `09` writes new tests and may extend or consolidate existing ones; it does not take over tests that an earlier pass broke. Execution stops and asks when no locked requirement replaces the asserted behavior. A failure caused by unintended behavior is a regression to fix in the change. Phase `09` reports each disposition in chat without editing review artifacts; phase `10` independently verifies all deferred items and the final 85% coverage gate. Generated fix prompts must embed this routing rule directly, without a dangling reference to review-only sections.

### Documentation checkpoint

Documentation is a cross-phase completion gate. Keep a named documentation-checkpoint rule in every checked-in prompt and every generated downstream prompt. Planning, critique, review, verification, and the human walkthrough must identify the documentation impact and require an explicit update-or-not-applicable result; implementation, fix, and follow-up phases must complete and validate applicable durable documentation in the same change set. Phases `09` and `10` must verify that prior documentation checkpoints passed and stop/escalate if they did not, without editing documentation. Phase `09` reports, without stopping on, a gap that `REVIEW.md` records under a `Declined by human` or `Deferred to human` finding and no `FOLLOWUP.md` item addresses, or whose audit finding the human declined in the `## Declined Audit Findings` section of `FOLLOWUP.md`. A gap recorded under such a review finding does not count as an unresolved checkpoint in `05` or as a missed issue in `06`, and the review-fix pass leaves it unfixed; phase `10` records no new finding for it unless a `FOLLOWUP.md` item addresses it, but still withholds its pass statement.

### Review evidence and original intent

Planning must establish acceptance criteria and expected outcomes from product requirements, approved clarifications, and public contracts independently of implementation details and agent-written tests. Preserve their requirement sources in planning, generated execution/revision/fix prompts, review, verification, human follow-up, test writing, and test audit. Judge both code and tests against those criteria; do not change expectations merely to fit the implementation.

Phase `04` must independently derive scenarios from original requirements, approved scope changes, public contracts, and inspected code, and try to disprove the author's completion claims. For changed runtime behavior, require running-application and relevant real-API evidence from an authorized environment using existing tools; keep remote requests read-only unless their side effects are authorized. Agent-written tests alone do not prove runtime completion. Record expected and observed results, revision, environment, pending checks, and evidence-based `Not applicable` decisions for changes without runnable behavior. Required unavailable checks prevent a passing verdict.

Phase `04` reports only actionable, evidence-backed findings under the existing blocking and non-blocking headings, ordered by severity. Require a stable identifier, a status from exactly `Open`, `Partially Resolved`, `Resolved`, `Invalid Finding`, `Deferred to tests`, `Declined by human`, or `Deferred to human` (also used verbatim by `05` and `06`), destination (`Review fix` or `Tests`), exact inspected file/line evidence, the affected requirement or contract, concrete impact, minimal reproduction steps, and a correction or acceptance check. Static issues may use repeatable inspection or call-trace steps; mark unexecuted scenarios `Not run` without inventing observations. Keep pending checks and unanswered intent questions separate from confirmed defects. Preserve concrete, evidence-backed optional improvements in `Suggestions`, and use `None.` for empty issue or suggestion sections.

Phase `04` checks each defect against the base revision recorded in `Review Basis`. A `Pre-existing` defect goes under `Suggestions` with that label, as the one exception to the rule that every valid review issue sits under an issue heading, and takes no finding status, destination, verdict weight, or place in `REVIEW_FIX_PROMPT.md`; a defect the branch worsens, newly reaches, or depends on stays a finding. Do not add `Pre-existing` to the status or destination sets. A repository-owned review checklist is an optional input that repository instructions identify, not a workflow artifact: `04` and `05` read it at the base revision on `main`, apply only the items whose trigger matches the changes, record matched items in their existing sections, and never create or edit it.

The human decides once, before any fix, which findings get fixed, and otherwise sees the code only after the review loop finishes; the loop never asks the human to read intermediate code. On the first pass, phase `04` stops after writing `REVIEW.md` and `WALKTHROUGH.md` and before writing `REVIEW_FIX_PROMPT.md`. It lists each `Review fix` finding with a proposed scope: the files the correction should change, including required documentation, the kind of change, and whether it changes a public interface or adds a dependency. Blocking findings start included and non-blocking findings start left out, and `go` accepts that proposal. `04` records each approved scope in `REVIEW.md` and marks each left-out finding `Declined by human` with the human's reason. A later `04` pass reruns the gate only for `Review fix` findings that `REVIEW.md` holds as `Open` or `Partially Resolved` with no approved fix scope when the pass starts. To keep that selection exact, `04` writes every finding decision to `REVIEW.md` in the pass that makes or first reads it: an inherited scope, a wider scope or a decline that the pull-request description records, the answer to a blocking stop, the scope of a declined or deferred finding the human asks to fix, and direction at the three-attempt limit with the `Fix Attempts` count it answers. Each later pass also decides every `Review fix` finding that it leaves `Open` or `Partially Resolved` without a scope. No field records which pass added a finding. Later passes that follow `05` do not ask: a new issue that a fix introduced, including a new occurrence of a declined or deferred finding's defect, or an existing finding that a fix reopened or added an occurrence to, takes that fix's scope in addition to its own, and a change outside an approved scope, which `05` records as a new issue, is undone. A fix goes beyond its scope when it changes a file outside the scope, changes a public interface the scope does not name, adds a dependency, or makes a different kind of change. A non-blocking finding whose correction would go beyond its scope is left unfixed and becomes `Deferred to human` with a note on what the correction needs. Besides the three-attempt stop in `05`, a blocking one is the only finding decision that stops the loop; a wider scope the human approves, or the human's decline, goes into the pull-request description, and a recorded decline makes the finding `Declined by human` without asking again. The existing three-attempt stop in `05` is unchanged. Declined and deferred findings leave the fix loop, take no further `Fix Attempts`, and do not block current-stage readiness, but they keep the overall result at `No`. `06` carries them into `REVIEW.md`, keeps recorded decisions unchanged, and lists them in its handoff to `07`. `07` still discards `REVIEW.md` and never raises its findings, but the human may raise one, which `07` checks against the code and records in `FOLLOWUP.md` only after `AGREE`. `Declined by human` in `REVIEW.md` is separate from the same status in `TEST_AUDIT.md`, which phase `10` sets only from `FOLLOWUP.md`. Keep the gate, both statuses, and the scope rules aligned across `04`, `05`, `06`, `07`, `README.md`, and the generated review-fix prompt.

The fix loops have a three-attempt limit. `05` counts review-fix passes per finding in `Fix Attempts` and stops for a human decision at the limit. `10` counts phase-`09` correction attempts per finding and changes the destination to `07` at the limit. Keep both limits, their counters, and the `04`, `07`, and `README.md` text that consumes them aligned.

The initial phase `04` pass reviews the full branch. Later review and phase `05` verification passes inspect only changes since the recorded independent review or verification state for that branch and their affected paths. Record compared revisions, included uncommitted changes, and pending scope in existing artifacts; carry unresolved findings and pending checks forward. Reuse evidence only when the relevant behavior, contracts, dependencies, configuration, and environment are unchanged; test-only commits need not invalidate runtime proof. An unrecoverable prior baseline leaves unidentified scope pending rather than authorizing a full re-review. Group occurrences with the same failure mechanism and corrective rule under one finding, fix every confirmed in-scope occurrence assigned to `Review fix`, and verify that category is resolved. A new occurrence that an approved fix introduced of a defect whose finding is `Declined by human` or `Deferred to human` is the exception: `04` and `05` record it as a new finding that cites the declined or deferred one, and it takes the fix's scope, because that status covers only the occurrences already recorded. Never repost an existing finding: update its status and evidence in its owning artifact, reference its identifier in handoffs, and preserve its history in phase `06`. New issues that phase `05` records and severe missed issues that phase `06` records take identifiers that continue `REVIEW.md`'s sequence; phase `04` adopts them under those identifiers without reposting them, and phase `06` adopts `Deferred to tests` new issues from `05` the same way. These rules add no artifacts or broader implementation permissions.

Keep applicable requirements in planning, critique, verification, generated planning/revision/execution/fix prompts, human review, follow-up implementation, test writing, and test audit. Re-read original requirements after long sessions or context handoffs and before sign-off to detect implementation drift. Inspect incident diagnostics for changed failure paths: operation, request/job context, error cause/trace, and retry/recovery outcome where applicable, following existing conventions without secrets or noisy duplicate events. When a defect is found, search the codebase for the same failure pattern, inspect candidate matches, and report scope, confirmed occurrences, and limits in existing outputs. These checks do not authorize broader implementation, new artifacts, test writing outside `09`, instrumentation during review, or a new whole-repository audit. Phase `06` refreshes existing evidence and repeats only relevant checks made stale by later changes; preserve its severe-issue stop rule, which records the issue in `REVIEW.md` under `04`'s status and destination rules and stops and asks; a `Review fix` finding also returns the workflow to `04`.

Require focused integration proof for changed behavior that depends on material component or API interactions. Phase `09` owns test authoring: use existing isolated facilities and native APIs, exercise the actual public entry point and relevant components, and do not mock the boundary being claimed. Reuse sufficient existing coverage; preserve the minimum test set and 85% changed-line coverage gate. Automated tests must remain independent of live external services; real application/API checks remain separate evidence. Keep detailed authoring rules in `09` and concise review criteria in other phases. If tests pass but real API checks fail, investigate against the independent acceptance criteria and keep completion pending. Phase `10` treats unresolved acceptance failures or missing required integration proof as blocking, routing test-only corrections to `09` and production or environment corrections to phase `07`.

### Simplicity and reuse

Keep the general Simplicity and reuse procedure aligned across all phases and generated planning, revision, execution, and review-fix prompts. Apply it to backend and UI work within each phase's permissions. Require inspection of existing code, standard-library capabilities, native features, and installed dependencies; justification for new abstractions; caller tracing for bug fixes; and reference and contract checks before deletion. Before adding new behavior, require tracing how comparable behavior is already handled and building on the established components, shared services, and extension points instead of a parallel flow, duplicate infrastructure, or a bypassed layer; stop and ask when the approved scope appears to need one. Carry this rule into the generated execution prompt's execution rules, the generated review-fix prompt, and phase `08`'s execution rules.

Explicitly check duplication, excess abstractions, unused paths, and avoidable complexity across every file and change in scope, using the shared redundancy list: repeated work, checks already guaranteed elsewhere, unreachable branches, assertions that cannot fail, duplicate tests, duplicated or stale text, leftovers from removed code, and single-use indirection that adds no contract, ownership boundary, or test seam. Recheck dependents after each actual or proposed removal, and limit any claim that no instances remain to the files and checks named. Require caller and contract evidence before treating code as unnecessary; do not make a single caller or a lower line count an automatic finding. Treat each mechanism that a plan or change adds to choose between behaviors as a design decision to test. Check whether a path the design already requires handles every case, record a supported simpler design with the code it removes and its trade-off, and stop and ask in implementation phases before building a mechanism the approved scope does not need. Record nothing for a mechanism without a supported alternative, so the check does not become a per-branch inventory. Bug-fix guidance prefers a repair that removes or simplifies the faulty path when it preserves behavior and contracts. Phase `11`'s variant applies the mechanism check to audited code and has no bug-fix guidance. Phase `13`'s variant applies the procedure to the remediations the audit recommends and reports duplicated or bypassed security controls only when they support a finding. Repeated-defect searches in applicable phases identify other occurrences without expanding write permissions or approved scope.

In phase `04`, explicitly verify that new code fits and reuses the existing architecture: component responsibilities, dependency direction, shared services, and extension points. Require concrete evidence for unapproved parallel architecture or bypassed layers, record it in the existing quality/reuse review sections, and carry the established repair path into the generated review-fix prompt. This does not authorize a redesign; new architecture decisions still require explicit approval. Phase `04` also treats the declared design as one candidate, works out the simplest design that meets the same requirements for each material mechanism the change adds, and reads follow-ups, TODOs, and "until then" caveats as signs that the design may be provisional. Its anti-speculation constraint explicitly excludes evidence-backed simpler designs, which go under `Suggestions`; phase `02` records the planning equivalent under `Simplification Opportunities`. Keep this carve-out next to phase `04`'s anti-speculation constraint.

Give architecture and other high-impact changes deeper scrutiny based on affected consumers and failure consequences, even for small diffs. Phase `04` traces the relevant compatibility, migration, security, concurrency, and recovery risks and records the additional evidence gathered or still required in `Review Basis`. Carry those risks into the generated review-fix prompt and phase `05` verification. Phase `06` refreshes the assessment and final-revision evidence without restarting a full review. Preserve existing scope, write permissions, and test-authoring boundaries.

Preserve readability, compatibility, validation, security, and verification over line-count reductions. These are embedded rules derived from Ponytail, not authorization to activate its persistent mode, weaken test requirements, add production assertion demos, or create debt markers or ledgers. Keep provenance in `README.md`.

### Simplification limits and improvement claims

Keep these rules aligned across all phases and generated downstream prompts. Planning must record the rationale, known material limit, and evidence-based revisit trigger for a deliberate simplification. Authorized implementation carries applicable limits into existing durable documentation; review, verification, and audit phases check them through the documentation checkpoint without expanding write permissions. Require comparable before-and-after evidence for latency, memory, or cost improvement claims, identifying the baseline, changed version, workload, measurement method, and relevant environment. Label unsupported expectations `unmeasured`. Do not add comment markers, ledgers, benchmark infrastructure, or workflow artifacts to satisfy these rules.

### UI work only

Keep UI guidance in a separate `## UI work only` section in phases `01` through `11`, phase `13`, and every generated downstream prompt. Enable it only for tasks or reviewed changes involving UI behavior, layout, presentation, or interaction. Backend-only work must skip the section and its skill downloads, questions, checks, and reporting. UI consumers of a backend service do not by themselves activate it.

- Keep conditional skill links and required companions explicit and self-contained. Apply the same activation rules to UI links in generated-prompt templates; unconditional skill-loading rules must not force UI downloads for backend-only work.
- Preserve phase-specific UI responsibilities: planning acceptance criteria, scoped construction, evidence-based review and verification, independent human walkthrough, minimal test authoring in `09`, and read-only test audit in `10`.
- Preserve existing design decisions, tokens, platform support, dependency approval, and output formats. Apply web guidance only to web UI. Do not promote recipe values or aesthetic preferences to automatic blockers; verify version-sensitive APIs and performance claims.
- Override upstream prototype, development-toggle, fixture-retention, separate-report, and alternate-plan workflows. Phase `09` alone may author test-local fixtures; UI guidance must not expand another phase's write permissions or bypass `AGREE`, `RESOLVE`, or the final go-ahead. Each other phase's `### UI skill limits` copy states that it authors no test-local fixtures, without naming `09`.
- Verify that generated planning, revision, execution, and review-fix prompts carry complete conditional UI sections, including activation, links, companions, limits, and verification requirements. Record observed behavior separately from code-only conclusions and required browser or device checks still pending.
- Keep `modern-web-guidance` and its limits bullet wherever `emil-design-eng` is linked: the `UI work only` sections of phases `01` through `04` and `08`, the generated planning, revision, execution, and review-fix prompts, and phase `12`, which carries the limits in its Skill Handling Rule. The archived skill is a wrapper around an `npx` command, so every copy turns that command off and reads the applicable files in the archived `guides` directory instead; link that directory explicitly. Preserve the selected-guides reading rule, the precedence of supported browsers and existing components, tokens, and conventions, the phase-specific handling of an unestablished browser policy, and the bans on guide-authorized dependencies, `as any` casts, out-of-scope modernization, the `### Modern Web Guidance` response section, and the repository-instruction policy suggestion. Keep it out of `05` through `07`, `09` through `11`, and `13`.
- Keep the UI skill-disagreement bullet in every `### UI skill limits` copy. The UI skills disagree on hover and looping motion, scroll reveals, stagger, reduced-motion behavior, durations and easing, and library choice. Approved UI decisions and existing tokens and components decide; where they are silent, planning records a decision for the human, implementation stops and asks, and every other phase treats the disagreement as a suggestion at most. A skill's own gate, make-the-call rule, report table, severity words, or verdict does not replace the phase's behavior or output format.

Optional phase `12` is entirely UI prototyping and the only exception to the prototype prohibition. Its simplicity rule reuses existing components inside the isolated prototype directory and treats that directory as an approved preview, not a parallel production flow. List its skills directly under `## Skills`; do not add a conditional UI section or backend-only skip rule. Keep its explicit opt-in entry point, isolated directory, synthetic sample data, named `UI_PROTOTYPE.md` artifact, browser verification, selection gate, and planning handoff self-contained. Do not copy this write permission into `01` through `10`, `11`, or `13`. Prototype sample data is not authorization to author shared test fixtures. Override the upstream prototype skill's automatic promotion and cleanup steps: user selection records a design choice, and production integration remains subject to planning and execution gates. Phase `11` has no UI skill downloads and applies only its complexity evidence bar to in-scope UI code. Phase `13` has no UI skill downloads either; its `UI work only` section selects the `security-audit` client-side and webview companions only when reconnaissance finds their trust boundary, and judges no visual, accessibility, or interaction quality.

### Conditional frontend design

Keep [design-taste-frontend](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/Leonxlnx__taste-skill/snapshot/skills/taste-skill/SKILL.md) inside the existing `UI work only` sections of phases `01` through `06` and `08`, including the generated planning, revision, execution, and review-fix contracts. Preserve the other UI skills and their activation rules.

- Keep the same narrow gate everywhere: landing or marketing pages, portfolios, editorial or brand pages, and explicitly approved visual redesigns of those surfaces. Exclude backend-only work, dashboards, admin or dense product interfaces, data tables, multi-step forms, native mobile UI, and general refactors. Backend-only work skips all UI downloads and reporting; ineligible UI work records `Frontend design: Not applicable` in its existing artifact or chat.
- Preserve the user request, locked artifacts, existing brand/design system, repository conventions, accessibility, SEO, analytics, and dependency approval above skill defaults. Its dials, style bans, recipes, and preflight preferences cannot authorize dependencies, frameworks, assets, motion, themes, content/route/form/analytics changes, architecture changes, or broader scope.
- The archived skill is a kit-and-script build pipeline. Phases use its house rules, page plans, checklist, and never-list as design criteria only. Its `references/`, `assets/`, `scripts/`, and `library/` files, kit copy, dealers, checkers, finish gate, Stop hook and `GATE:` lines, random deals, generated files, invented facts, and stand-in photographs stay off. Kit use requires explicit task-specific authorization in the approved contract and explicit archive links to the companions it needs. Keep both gate paragraphs identical in every copy.
- Planning must lock `## Frontend Design Contract` inside `FEATURE_SPEC_AND_PLAN.md`, carrying the resolved brief, required design decisions, preservation rules, approved dependencies, and desktop/mobile acceptance checks. Generated execution prompts consume that contract; generated revision prompts repair and preserve it. Verify the actual generated prompts contain the complete explicit link, gate, contract requirements, and rendered-verification instructions.
- Review and fix phases must distinguish objective failures from aesthetic suggestions and record rendered evidence or pending checks in existing artifacts or execution responses. Direct-entry review uses repository and branch evidence when planning artifacts are absent. `FOLLOWUP.md` remains human-approved only; design guidance cannot add an item or bypass its approval.
- Keep direct skill use out of `07`, `09`, `10`, `11`, `12`, and `13`. Exclude `gpt-taste`; `image-to-code`, `brandkit`, and `redesign-existing-projects` require explicit task-specific authorization and their own archive links. Preserve immutable `sources/` and historical `archived/` material.

### Combined planning artifact policy

Current default:

- `FEATURE_SPEC_AND_PLAN.md`
- `EXECUTION_PROMPT.md`

This policy is reflected in `README.md`, `01`, `02`, `03`, and downstream prompts that reference the combined artifact.

Do not casually reintroduce separate `SPEC.md` plus `IMPLEMENTATION_PLAN.md` as the default.

### Review artifact chain

The review/fix/human-review portion relies on a stable artifact chain:

- `REVIEW.md`
- `WALKTHROUGH.md`
- `REVIEW_FIX_PROMPT.md`
- `REVIEW_FIX_VERIFICATION.md`
- `FOLLOWUP.md`
- `TEST_AUDIT.md`

If you rename or materially redefine one of these, update every downstream consumer prompt.

### Human approval gate

The explicit `AGREE` gate in `07_human_code_walkthrough.md` is intentional and high-value.

`FOLLOWUP.md` must remain human-approved only. Do not weaken this gate accidentally.

Phase `07` uses the explicitly linked `show-me` skill for focused source diffs and pseudocode in chat. Start with a brief prose overview and a proposed `Full` or `Summary` review depth for each file, which the human confirms. Propose `Full` for files that touch public interfaces, security boundaries, persistent data or migrations, money, concurrency or shared state, or error handling and recovery, and whenever that is unclear; `deeper` switches a `Summary` file to `Full`. A `Summary` file gets one response with its changed signatures, what changed and why, inputs and outputs, side effects, success and error paths, and supported concerns, and still runs the review checks, documentation checkpoint, `RESOLVE`, and Viewed-state verification. For `Full` files, explain relationships and all reachable success/error flows while reviewing small semantic blocks with pseudocode for material logic changes and the declarations and definitions needed to understand their references. Do not add tutoring, quizzes, skill levels, or assessments of the human to this phase. Pull the PR with `gh` at the start of each session and when the human says the PR changed, not on every turn. Keep the block response format: a concrete sample first, with the value of every argument, constant, and attribute the block reads but does not define; one numbered section per symbol or step with its code and bullets that start with a bold label; an overview, the before/after change, an example run that steps over each line with the sample's values, the paths the sample does not reach, and worked numbers; and a closing line that asks whether the block is clear and names the next block for `next`. The example run and the other paths together give the line-by-line coverage of a `Full` file. The example run comes from reading the code: it is not observed behavior, satisfies no required runtime check, uses no real secret or personal data, and creates no file. `next` only advances a block and is not `AGREE`, `RESOLVE`, or the final go-ahead. Keep the phase's `no-ai-slop` resolution with the format: the format's sections, bold bullet labels, numbered steps, and horizontal rules are required structure, and the skill's other rules, such as no bold for emphasis inside a sentence, still apply. Preserve `AGREE`, `RESOLVE`, and the documentation checkpoint. The final go-ahead is the human's explicit statement in chat that the walkthrough is complete; `AGREE`, `RESOLVE`, and silence are not a final go-ahead. Keep presentation diffs, pseudocode, and example runs in chat only; create no diagrams, mindmaps, HTML, or additional visual artifacts. No phase generates `WALKTHROUGH.html` or another HTML explanation. The `WALKTHROUGH.md` producers `04` and `06` retain equivalent relationship/flow coverage in prose, semantic grouping, source excerpts, and adjacent line-by-line explanations.

Phases `04`, `06`, and `07` must use ISO-style plain language and ASD-STE100-inspired technical writing without claiming formal compliance. Require complete sentences with explicit subjects, actions, and outcomes; first-use definitions for technical terms and abbreviations; and enough background to explain symbols and cause and effect without prior chat or repository knowledge. Preserve exact identifiers, excerpts, and line-by-line coverage, except for files the human reviews at `Summary` depth in `07`. `no-ai-slop` remains the final writing guide.

Phase `10` routes production, documentation, dependency, build, configuration, and environment findings to `07`, plus test-only findings that `09` reported as unsupported with evidence and the audit still holds. It also routes test-only findings that are still `Open` after three phase-`09` correction attempts. On that re-entry, `07` reads the `Open` `TEST_AUDIT.md` findings routed to it as discussion input, checks each against the code, and limits the checklist to the files they cite and the non-test files whose `viewerViewedState` is `DISMISSED` (changed since viewed) or `UNVIEWED` (added or not yet reviewed), after the human confirms the list. Test files changed only by `09` stay with `10` and the final human review unless a routed finding cites them. Only `AGREE`d corrections enter `FOLLOWUP.md` as implementation items, citing the finding identifier. A finding the human explicitly declines by identifier stays out of the implementation items; `07` records its identifier and the human's reason under `## Declined Audit Findings` in `FOLLOWUP.md`. Those entries are not implementation work: `08` leaves them unchanged, and `09` and `10` read them. The next `10` pass marks the finding `Declined by human` only from that recorded entry and still withholds the pass statement. If every routed finding is declined, the re-entry adds no new item, `08` and `09` are skipped, and the workflow goes to the next `10` pass. `REVIEW.md` remains discarded in `07`: the model never raises its findings, but the human may raise one, including from `06`'s unfixed-findings list, and it enters `FOLLOWUP.md` only after `AGREE`.

On `RESOLVE`, phase `07` refreshes the file's PR changes. Changes since review require further review and renewed `RESOLVE`. Otherwise, use `gh api graphql` with `markFileAsViewed` and verify the file's `viewerViewedState` is `VIEWED` before resolving the checklist item and advancing. Already-viewed status does not bypass review or approval. Update or verification failures keep completion pending; do not silently skip them. File completion must not resolve review conversations or submit PR approval. Preserve the final go-ahead gate before implementation.

### Skill inventory

If you change the canonical skill set:

- update every affected prompt file,
- update `README.md` only where it names the skill,
- do not update the preserved `sources/current_skill_set.txt` snapshot.

### Team and baseline guidelines

The agent team in `team/` runs its own operating model, not the phase sequence. Its rules live in `guidelines/`, which copy requirements out of the phase prompts. The phase prompts stay unchanged and self-contained, so each copied rule exists in two places.

| Guideline | Copies from |
|---|---|
| `guidelines/handoffs.md` | the artifact location and `Created by`, `Created at`, and `Updated at` metadata rules, the generated-prompt completeness rules in `01`, `02`, and `04`, and the handoff rules in every phase |
| `guidelines/skills-and-sources.md` | the shared `## Skill Handling Rule` text and the known conflicts for the skills the team links |
| `guidelines/writing.md` | the `no-ai-slop` rule in every prompt and the plain-language rule in `04`, `06`, and `07` |
| `guidelines/engineering.md` | the downstream Engineering Contract in `01` and the implementation skill conflicts in `08` |
| `guidelines/planning.md` | the exploration method, brief, planning pass, and plan contents in `01`, the critique and generated revision rules in `02`, and the revision verification in `03` |
| `guidelines/code-review.md` | the Prompt, review dimensions, independent verification, test review, finding rules, report sections, walkthrough rules, findings approval gate, and generated review-fix rules in `04`, the fix verification and attempt limit in `05`, and the refresh in `06` |
| `guidelines/testing.md` | the Engineering Contract and skill conflicts in `09` and the audit bar, finding classes, and verification in `10` |
| `guidelines/security.md` | the execution safety, finding bar, simplicity variant, and UI scope in `13`, and the `security-and-hardening` links |
| `guidelines/ui.md` | the `## UI work only` sections in `01` (execution template) and `04`, and the prototype rules in `12` |
| `guidelines/documentation.md` | the comment and documentation-checkpoint rules of the Engineering Contract, plus the archived `documentation-and-adrs` skill |
| `guidelines/platform-and-release.md` | the Git and verification and incident-diagnostics rules of the Engineering Contract, plus the archived `ci-cd-and-automation`, `shipping-and-launch`, `observability-and-instrumentation`, and `git-workflow-and-versioning` skills |

Expectation:

- When you change a prompt rule that a guideline copies, update the guideline in the same patch, and the reverse. Adapt only phase plumbing (artifact names, phase numbers, handoffs) to the team's terms; keep every requirement, condition, exception, and stop rule.
- The team's deliberate departures from the phase prompts are part of the design: the Director approves full-track plans before the build and every finished change before merge, but is out of the fix and verify loops between them, so `Declined by human` becomes a `Declined` decision by the findings approval gate's default, the Engineering Manager, or the Distinguished Engineer and `Deferred to human` becomes `Deferred to manager`, while the review-fix destination is named `Fix`; working documents live in `.tickets/<ticket-id>/` in the target repository root instead of the root, generated prompts become assignment documents, and the file-by-file human walkthrough of `07` has no team equivalent, because the Director approves from a decision summary; technical writers write durable documentation during the build on the ticket branch, so the change set is the ticket's single pull request; and findings raised after review loop back through review fixes, with the Chief of Staff re-running the stages they make stale; the Director and the Chief of Staff agree each ticket's `SCOPE.md` and track before work goes down the chain, and `SCOPE.md` bounds every later plan; a contained bug fix takes a fix track with a `FIX_PLAN.md`, a regression test written in parallel, and the Engineering Manager's approval in place of the Distinguished Engineer's sign-offs; every parked finding is settled in `FOLLOWUPS.md` as a proposed follow-up ticket or a recorded drop; the Distinguished Engineer sets technical direction with the Director in `.tickets/DIRECTION.md`, and signs off full-track plans and final branches before the Director approves them; the changelog follows the repository's convention, written by a technical writer; the Senior Product Designer owns design input, prototypes, and the design review in `DESIGN_REVIEW.md`; the engineer who owns the code fixes security findings and the Senior Application Security Engineer only verifies them; only the Director accepts the risk of shipping with a confirmed `critical` or `high` security finding unresolved; a ticket with an outcome check stays open after merge until its success measures are checked; the SDETs may change test tooling on a test-tooling ticket and run planned load tests; the Chief of Staff starts every other role as a separate agent, with at most one agent per role on a ticket, so that the Director works in one session, and falls back to sessions the Director opens when the environment cannot start agents; the Engineering Manager is the only manager and plans every ticket; the findings approval gate accepts a blocking finding inside the approved plan and leaves out a non-blocking one without asking, and starts the Engineering Manager only for the rest; each SDET audits the other's tests; the reviewer of a change checks its documentation too; the Director reviews changed documentation at the final approval; the reviewer who raised the findings verifies the fixes and refreshes the review, so the team's independence rule is that no agent checks work it wrote, not that every check starts a new session, and the role that gives technical approval rechecks the fix for every blocking finding; roles run only when the conditions in `team/README.md` call for them; and a read-only maintenance review on the Director's cadence proposes upkeep tickets. Do not copy these back into `prompts/`.
- Keep `team/` and `guidelines/` model-agnostic and tool-agnostic: no model, vendor, or agent-tool names, and no vendor-specific agent folders.
- Every role file has the same sections: title, `Reports to`, `Direct reports`, `Mission`, `Before you start`, `Responsibilities`, `Inputs`, `Outputs`, `Decision rights and limits`, `Escalation`, `Skills`, and optional `Optional tools`. Keep each role's `Reports to` matching its manager's `Direct reports`, and keep `team/README.md`'s org chart and role table in step with the files.
- Archive-only skill sourcing, the complete-read rule, and the `no-ai-slop` rule apply to the team as they do to the prompts. The team's independence rules are the ones in `team/README.md`.
- When a linked skill's archived snapshot changes, re-read it and update the guideline that links it, including its known-conflict entries in `guidelines/skills-and-sources.md`.
- `PROMPT_GUIDELINES` in `scripts/check_team.py` mirrors the table above; change both together. The check fails a change to a phase prompt that changes none of the guidelines copying from it, unless a commit message carries a `Guidelines-Unaffected: <reason>` line. Use that line only when the prompt change touches no copied rule.
- Templates in `team/templates/` give headings only. When a guideline changes a document's sections, update its template in the same patch.

## Directory-Specific Rules

### `prompts/`

This is the canonical product surface.

Rules:

- Keep phase prompt filenames zero-padded and phase-ordered.
- Keep the consolidated pack guide at the repository-root `README.md`.
- Keep prompts self-contained.
- Preserve explicit GitHub skill links and require every phase to fetch its skills and required companions from them without a local skill repository prerequisite.
- Preserve explicit artifact filenames.
- Keep every phase and generated prompt model-agnostic.
- Avoid style-only rewrites that create diff noise without workflow benefit.

### `team/` and `guidelines/`

- Keep role filenames lowercase and hyphenated, grouped by team folder.
- Keep role files short and specific to the role; put shared rules in a guideline and link it.
- Do not add a role, guideline, or team folder without updating `team/README.md`, `guidelines/README.md`, `README.md`, and the synchronization table above.

### `README.md`

This is a quick start for a new user: setup, how to start the agent team, how to run the phase prompts, and where to find the rest. Keep it short. Leave phase rules, policies, skill lists, and rationale in the prompts, `team/README.md`, `guidelines/`, and this file, and link to them. Update it when:

- prompt filenames or the phase count change,
- the order of the steps, or what the user runs or decides at a step, changes,
- the way a user starts the team or a role changes,
- setup requirements or the repository layout change.

### `sources/`

Treat every file here as immutable reference input.

Rules:

- Never modify, add, rename, move, normalize, regenerate, or delete anything in this directory.
- Never use this directory as a synchronization target.
- Do not assume the source files and prompt pack are one-to-one mirrors.
- Read them for provenance or rationale only when needed.

### `archived/`

Treat `archived/agentic_coding_prompt_pack_refactored.md` as historical/reference material.

Rules:

- Do not assume it is the primary source of truth.
- Do not refresh it unless the task explicitly asks for archive parity, audit refresh, or consolidation.
- If you do update it, verify it still matches the current prompt-pack philosophy and artifact naming.

## Style Guidance For Prompt Edits

- Keep wording direct and imperative. State the action; omit commentary describing the prompt's style or presentation.
- Prefer concrete file names over vague placeholders.
- Preserve strong constraints where they are clearly intentional.
- Preserve explicit stop-and-ask behavior on ambiguity/conflict.
- Preserve "do not write tests unless explicitly asked" semantics where present; prompt `09` is the explicit final authorization.
- Preserve backwards-compatibility emphasis where present.
- Preserve the separation between required actions and optional suggestions.
- Avoid adding tool/vendor assumptions not already part of the workflow.

## Encoding And Formatting Guidance

- Keep Markdown files UTF-8 friendly.
- If terminal output shows mojibake for existing title punctuation, verify with explicit UTF-8 reading before "fixing" text.
- Prefer simple Markdown that copies cleanly into model chats.
- Preserve fenced code blocks and exact artifact names inside them.
- Keep line endings text-friendly and compatible with `.gitattributes`.

## What Not To Do

- Do not replace shared safety-policy blocks with "see other file" references. Phase-owned detail, such as test authoring, may stay centralized in its owning phase with a concise boundary elsewhere.
- Do not invent a skill router.
- Do not silently change the default artifact flow.
- Do not collapse human approval gates.
- Do not weaken scope-control instructions accidentally.
- Do not generate runtime workflow artifacts in the repo unless the user explicitly asks for them.
- Do not add a generated prompt after phase `09`. Phase `10` uses its checked-in prompt and may create only `TEST_AUDIT.md`; only human review follows a passing audit.
- Do not treat `archived/` as the primary editable surface.
- Do not rename prompts just for aesthetics.

## Change Playbooks

### If you change a skill reference

Also check:

- the prompt file that uses it,
- other prompts that should stay aligned by phase,
- the archived skill and its required companions, read completely for directives that conflict with the phase contract or with another linked skill,
- the phase's known-conflict list and the matching list in any generated prompt that links the skill,
- `README.md`.

### If you change the Engineering Contract

Also check:

- every prompt that contains `## Engineering Contract`,
- prompts that describe generated prompts embedding that contract,
- whether the change alters downstream review expectations,
- whether the change alters artifact expectations.

### If you change generated artifact names

Also check:

- upstream producer prompts,
- downstream consumer prompts,
- `README.md`,
- any explicit required-output headings that mention the artifact.

### If you add a new workflow phase

Also check:

- numbering and filename ordering,
- `README.md`,
- any text that enumerates the workflow end-to-end,
- whether the new phase should contain `## Skill Handling Rule`,
- whether it should contain `## Engineering Contract`.

### If you revise the human walkthrough/follow-up flow

Also check:

- `07_human_code_walkthrough.md`,
- `08_implement_human_followup_any_model.md`,
- `09_write_focused_tests_any_model.md`,
- `10_test_audit_any_model.md`,
- references to `FOLLOWUP.md`,
- explicit approval wording around `AGREE`.

## Verification Checklist For Prompt-Pack Changes

Before finishing a change, verify:

- the repo has the expected `01` through `10` prompt set,
- independent prompts `11`, `12`, and `13` are present, explicitly optional, and do not extend the terminal phase-10 workflow,
- filenames referenced in docs actually exist,
- artifact names are spelled consistently across producer and consumer prompts,
- skill references are consistent where intended,
- every directive of a linked skill that conflicts with a phase or with another linked skill has a stated resolution in each phase and generated prompt that links the skill,
- repeated policy blocks are updated everywhere they should be,
- `README.md` matches the actual prompt set and workflow,
- no file under `sources/` was modified, added, renamed, moved, or deleted,
- any new wording did not accidentally add scope or remove guardrails,
- every phase has an explicit documentation checkpoint appropriate to its write permissions,
- no phase or generated prompt names another phase outside its next-step handoff or routing, and none describes another phase's behavior or ownership; each relies only on the artifacts it reads,
- Markdown remains readable and copy-paste ready,
- a change to a prompt rule that `guidelines/` copies is mirrored in the guideline, and the reverse,
- every role in `team/` reports to the manager that lists it, and every relative link between `team/`, `guidelines/`, and `prompts/` resolves; `python3 scripts/check_team.py` passes,
- `team/` and `guidelines/` name no model, vendor, or agent tool.

## Suggested Search Targets When Maintaining This Repo

When making non-trivial changes, search for these strings before finalizing:

- `## Skill Handling Rule`
- `## Engineering Contract`
- `FEATURE_SPEC_AND_PLAN.md`
- `EXECUTION_PROMPT.md`
- `REVIEW.md`
- `WALKTHROUGH.md`
- `FOLLOWUP.md`
- `TEST_AUDIT.md`
- `PLAN_REVISION_SUMMARY.md`
- `UI_PROTOTYPE.md`
- `DO NOT MAKE ASSUMPTIONS`
- `Do not write tests`
- `85% coverage`
- `Use only the explicitly linked skills`
- `No linked skill outranks another`
- `Resolve these known conflicts`
- `The UI skills disagree`
- `Fetch and read`
- `no-ai-slop`
- `test-audit`
- `security-audit`
- `Documentation checkpoint`
- `Do not weaken a check`
- `Pre-existing`
- `Fix Attempts`
- `Declined by human`
- `Deferred to human`
- `Deferred to tests`
- `approved fix scope`
- `Summary` depth
- `correction attempts`
- references to another phase by number, such as `` phase `09` ``, outside handoff and routing lines
- `guidelines/` and `team/`, for any rule you changed in a prompt

## Default Agent Posture In This Repo

Be conservative.

Prefer exactness over creativity.

Preserve intentional duplication when it supports self-contained prompt usage.

Make the smallest change that keeps the workflow internally consistent.
