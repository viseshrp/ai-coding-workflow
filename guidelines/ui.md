# UI Work

These rules apply only when a ticket includes UI behavior, layout, presentation, or interaction. A backend service having UI consumers does not by itself make it UI work. For backend-only work, skip this whole guideline and its skill downloads, questions, checks, and reporting.

The Senior Product Designer; the Senior Software Engineer, Frontend; the frontend SDET; and the frontend technical writer read this guideline. The Senior Product Designer owns the design decisions a plan needs, builds prototypes, and reviews the built result. Planners and reviewers read it whenever a ticket includes UI work.

## Activation and reading

- Fetch and completely read only the applicable skills and companions linked below, and only when UI work is active. If an applicable required file cannot be read completely, stop and report the blocker.
- Apply web-specific guidance only to web UI. Do not impose CSS, React, browser, or mobile-web conventions on another UI stack.

## Conditional UI skills

- Only for eligible visual web surfaces under the frontend design gate: [design-taste-frontend](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/Leonxlnx__taste-skill/snapshot/skills/taste-skill/SKILL.md).
- For web UI design decisions: [emil-design-eng](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/emil-design-eng/SKILL.md).
- For web UI built with HTML, CSS, or client-side JavaScript: [modern-web-guidance](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/googlechrome__modern-web-guidance/snapshot/skills/modern-web-guidance/SKILL.md) and the applicable guides in its archived [guides](https://github.com/viseshrp/ai-skills-archive/tree/main/archives/googlechrome__modern-web-guidance/snapshot/skills/modern-web-guidance/guides) directory. Use the guides as reference only, subject to the limits below.
- For applicable UI data and state cases: [break-ui](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/break-ui/SKILL.md) and its required [CATALOG.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/break-ui/CATALOG.md). Use the analysis and catalog only.
- When implementing web motion: [animate](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/animate/SKILL.md) and its required [RECIPES.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/animate/RECIPES.md).
- Only when motion work requires choosing a web UI primitive: [pick-ui-library](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/pick-ui-library/SKILL.md), the procedure referenced by `animate`. Use it to evaluate existing options; new dependencies still require explicit approval.
- When reviewing changed web motion: [review-animations](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/review-animations/SKILL.md) and its required [STANDARDS.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/review-animations/STANDARDS.md).
- Only when a requested motion effect needs clarification: [animation-vocabulary](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/animation-vocabulary/SKILL.md).
- When mobile-web behavior is in scope: [mobile-native](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/mobile-native/SKILL.md).
- For isolated prototypes only: [prototype](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/prototype/SKILL.md), including its required [PICKER.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/emilkowalski__skills/snapshot/skills/prototype/PICKER.md).

Read [skills-and-sources.md](skills-and-sources.md) for how to fetch these skills.

## Frontend design gate

Apply `design-taste-frontend` only to landing or marketing pages, portfolios, editorial or brand pages, and explicitly approved visual redesigns of those surfaces. Exclude backend-only work, dashboards, admin or dense product interfaces, data tables, multi-step forms, native mobile UI, and general refactors. For mixed work, apply it only to the eligible surface; other UI skills keep their own activation rules.

The ticket, the approved plan, existing brand and design system, repository conventions, accessibility, SEO, analytics, and approved dependencies override every skill default. The skill cannot authorize new dependencies, framework or design-system changes, generated assets, added motion or color modes, route or slug changes, primary-navigation or form-field changes, analytics-event changes, content or information-architecture rewrites, or architecture or scope expansion.

Use the skill as design criteria only. Treat its house rules, page plans, checklist, and never-list, including any dials, font and palette bans, layout recipes, fixed section heights, required hover motion and dealt moments, photograph and word counts, and content or motion preferences, as suggestions unless the approved plan requires them. Use only relevant objective preflight or checklist items, checked with existing repository tooling. A preference alone is not a blocking or non-blocking defect that requires a fix.

Do not run the skill's build pipeline or fetch its `references/`, `assets/`, `scripts/`, or `library/` files. Do not copy its kit into the repository, run its dealers, checkers, finish gate, or photo and icon search, obey its Stop hook or `GATE:` lines, let a random deal choose a palette, typeface, hero, or layout, or create its `.taste-skill/`, `shots/`, `names.json`, or `share.jpg` files. Do not invent a brand name, hours, prices, or other facts, and do not add stand-in photographs. Kit use requires explicit task-specific authorization in the approved plan and explicit archive links to the companions it needs.

Do not activate `gpt-taste`. Specialized sibling skills such as `image-to-code`, `brandkit`, or `redesign-existing-projects` require explicit task-specific authorization and their own archive links; do not load them through this skill.

For ineligible UI work, skip this skill and record `Frontend design: Not applicable` in the plan, review, or handoff.

## UI skill limits

- Preserve the approved scope, existing design system, component conventions, platform support, and dependency-approval rules. These skills do not authorize new UI features, animations, dependencies, framework changes, or redesigns.
- Ignore skill greeting and pause routines. Do not invoke unlisted skills or create prototype pages, development toggles, separate plans or reports, or retained fixtures through `break-ui`. Only SDETs author test-local fixtures.
- Treat recipe values and aesthetic preferences as defaults, not automatic defects. Existing tokens and approved behavior take precedence. Verify version-sensitive APIs and performance claims against the target stack's documentation and evidence. Resolve material conflicts before changing behavior; do not enforce blanket duration, easing, pure-fade, or keyboard-animation bans from a skill.
- The UI skills disagree with each other on points such as hover and looping motion, scroll reveals, stagger, reduced-motion behavior, durations and easing, and library choice. Approved UI decisions and existing tokens and components decide. Where they are silent, do not add or remove motion or add a dependency because one skill says so: when planning, record the choice as a decision for the plan's approver; when implementing, stop and ask; when reviewing or testing, treat a disagreement between skills as a suggestion at most. A skill's own gate or make-the-call rule does not cancel approved behavior or replace stop-and-ask, and a skill's report table, severity words, or `Block` or `Approve` verdict does not replace the review format in [code-review.md](code-review.md).
- Do not run `modern-web-guidance`'s `npx` or `pnpx` commands (`search`, `retrieve`, `list`, `legacy-scan`), install its package, or request permissions for it. Instead, list the linked archived `guides` directory, select the guides whose file names match a web platform capability or UI pattern in scope, and read each selected guide completely, together with its directory's general guide when one exists, such as `css/css.md` or `forms/forms.md`. The complete-read rule covers the selected guides, not the whole directory. When no guide matches, continue without one. A guide is skill material, not documentation of the target stack: the repository's supported browsers, existing components, tokens, and conventions decide whether a guide's pattern applies. Where the supported browsers are not established and a pattern depends on them, record the question as a decision when planning, stop and ask when implementing, and treat the pattern as a suggestion at most when reviewing. A guide cannot authorize a polyfill or other dependency, an `as any` cast, or the modernization of code outside the approved scope; the skill's codebase-modernization flow stays off. Omit the skill's `### Modern Web Guidance` response section and its suggestion to record a browser-support policy in repository instruction files.
- UI skills add no output documents and never override `no-ai-slop` and its evaluator. Every other write stays within the role's permissions and outputs. When the task does not implement, use `design-taste-frontend` only to plan or review.
- Distinguish observed UI behavior, conclusions inferred from code, and checks awaiting a browser or real device. Use available running UI and existing tooling; do not claim visual or device verification from static inspection. Record an unavailable required check as pending or blocked, not as passed.

## When planning

- Separate locked requirements from optional aesthetic suggestions. Resolve required design decisions before implementation, and record unavailable rendered checks as pending, not passed. When revising a plan, keep the established applicability decision and repair the existing contract within approved scope.
- Put UI decisions, verification steps, and documentation impact in the plan. Keep unresolved design decisions explicit. Do not build prototypes, change UI code, or author tests while planning.
- For an eligible surface, lock a `## Frontend Design Contract` in the plan: page kind, audience, visual direction and references, existing brand and assets, preserve-versus-overhaul mode, required design decisions, asset policy, protected behavior, approved dependencies, and desktop and mobile validation viewports.
- For each affected UI surface, specify applicable loading, error, empty, partial-data, and permission states; realistic or schema-backed long or missing values, Unicode, and zero, one, or many items; container widths, zoom, and supported locales. Resolve choices such as wrapping versus truncation before locking implementation. Do not require every catalog case for every component.
- Specify keyboard, focus, and touch behavior, existing components and tokens to reuse, and applicable mobile viewport, safe-area, scrolling, and input behavior. For motion, record its purpose, frequency, interruption and exit behavior, reduced-motion alternative, and acceptance checks. Preserve feedback and access without requiring animation.

## When implementing

- For an eligible surface, implement only the locked `Frontend Design Contract`. If it is absent or leaves a required design choice unresolved, stop and return the ticket to planning; do not infer a new direction from skill defaults.
- Inspect the existing rendered surface before editing when available, then validate the final result at the contract's desktop and mobile viewports with existing repository tooling. Record the contract, viewports, tooling, rendered results, responsive and accessibility checks, protected behavior, and pending checks in the handoff. Do not claim rendered verification from code inspection.
- When fixing a review finding, the exact finding, existing brand and design system, and any locked `Frontend Design Contract` bound the fix. Apply these rules only to valid accepted findings. Do not implement optional aesthetic suggestions without approval or redesign adjacent sections.
- Implement only the approved UI behavior using existing components and tokens. Complete applicable loading, error, and empty states, keyboard, focus, and touch behavior, and realistic data handling from the plan or accepted finding.
- For approved motion, implement its purpose and frequency decision, interruption and exit behavior, reduced-motion alternative, and hover capability gating where relevant. Use the simplest compatible existing tool; no library is required merely for a fade.
- Report observed results and any required device checks still pending in the handoff, alongside the documentation checkpoint.
- Verify the changed UI with applicable realistic data, container widths, zoom, supported locale and direction, keyboard and touch interaction, and rapid interruption. Verify mobile viewport, safe-area, scrolling, and input behavior when in scope. Use existing preview and data facilities; do not create a dev toggle.

## When reviewing

- Inspect the changed UI and relevant existing behavior against approved requirements or, when no plan exists, repository contracts and the branch diff.
- Do not create fixtures, toggles, prototypes, or a separate UI report, and do not change production code or tests. Record UI evidence, pending browser or device checks, and documentation results inside the review. The Senior Product Designer's `DESIGN_REVIEW.md`, described below, is the only separate UI document.
- Treat unsupported aesthetic preferences as optional suggestions, never as blocking or non-blocking findings that require fixes.
- For an eligible surface, establish the baseline from the locked `Frontend Design Contract`. If none exists, use the ticket, repository contracts, existing brand and design system, and branch evidence; do not invent a contract or block review merely because it is absent.
- Inspect the rendered UI at representative desktop and mobile viewports with existing tooling when available. Record the baseline, viewports, tooling, responsive and accessibility evidence, protected SEO, routes, forms, and analytics behavior, objective failures, and pending checks. Require measured evidence for performance regressions; keep uncontracted aesthetic alternatives as suggestions.
- Check applicable data and state cases, container widths, zoom, keyboard and focus, touch access, reduced motion, and mobile-web behavior.
- Review changed motion for purpose, frequency, interruption, exit, token reuse, and supported accessibility behavior. Reproduce material issues with existing tooling; cite the location, triggering case, expected behavior, and evidence. Treat unsupported aesthetic preferences as suggestions, not defects.

## Design review

The Senior Product Designer reviews the built UI in the review stage, in a fresh session, read-only. The rules under When reviewing apply, and [code-review.md](code-review.md) governs findings, statuses, and fix scopes.

- Compare the rendered UI with the approved plan's design decisions, any `Frontend Design Contract`, and the selected prototype. Walk each changed flow as a user would, including its loading, error, empty, and permission states.
- On the fix track, compare the result with the expected behavior in `FIX_PLAN.md` and the surrounding UI.
- Report a finding only for a difference from an approved decision, an accessibility failure, or a break in existing product behavior, with the viewport, steps, and evidence. When the approved design itself proves wrong in use, report it as a plan conflict to the Chief of Staff, not as a build defect.
- Do not review code quality; the peer reviewer does.
- When the UI cannot be rendered, record the checks as pending and withhold design sign-off. Do not sign off from code or static images alone.

Write `DESIGN_REVIEW.md` in the ticket folder with these sections: `Revision and Environment`, `Design Baseline`, `Flows and States Checked`, `Findings`, `Suggestions`, `Pending Checks`, `Design Sign-off` (`Approved`, `Changes required`, or `Pending`), and `Next step`. Update it in place after fixes.

## When testing

- The frontend SDET covers changed UI behavior through the repository's existing UI or end-to-end tooling under [testing.md](testing.md). Test observable behavior: what the user sees and can do, not component internals.
- Test-local fixtures for UI data and state cases are allowed in test files only.

## Prototypes

The Senior Product Designer builds a prototype only when the Chief of Staff assigns one before planning, to explore distinct UI directions in an isolated preview so a choice can be made before the plan locks.

### Scope and isolation

- Work on one UI surface per prototype. If the request spans unrelated surfaces, resolve which one to explore before writing files. Inspect repository instructions, existing components, tokens, supported platforms, and the current Git status.
- Create or revise only the files this prototype owns, under `.ui-prototypes/<slug>/` in the target repository root, plus its prototype record. Choose an unused slug for new work. Do not overwrite existing prototypes or an unrelated record; resolve ownership or resume scope first.
- Do not modify production code, application routes, shared assets, tests, durable documentation, dependency manifests, lockfiles, build configuration, or deployment configuration. Do not install dependencies, add production feature flags, call mutating service endpoints, or write real user data. Use prototype-local synthetic sample data and isolated state. Prototype sample data does not authorize shared test fixtures.
- Use a self-contained HTML preview or existing tooling that can serve the isolated directory without changing application files or configuration. Verify that the preview is outside production imports, routes, builds, and deployment inputs. If safe isolation cannot be established, stop and report the blocker instead of placing the prototype in the application.
- Do not stage, commit, push, create or update a pull request, or deploy. A prototype is exploration, not execution. Keep prototype files and the record out of later commits unless explicitly requested. Do not author tests.
- For a native UI request, resolve a compatible prototype approach before building; do not silently substitute a web implementation.

### Skill limits

- The prototype skill applies through variant construction, verification, and selection. Ignore its greeting and pause routines and its automatic production-promotion step. The isolated output boundary overrides any skill instruction to modify application routes, integrate a winner, delete pre-existing files, or create additional reports.
- The permission for isolated prototype files and a picker covers prototypes only, and ends when the prototype is done.
- Reuse the project's visual language and component conventions where the isolation boundary permits. Existing tokens, approved behavior, accessibility, and supported platforms take precedence over generic aesthetic preferences or recipe values. Do not add motion solely to distinguish variants or introduce a dependency to satisfy a skill recipe.
- Follow `PICKER.md` for picker structure, appearance, and keyboard behavior. Preserve its accessible controls, instant variant switching, conditional replay, and input-focus exclusions. Check reload selection and invalid selection parameters; correct functional or accessibility defects within the isolated preview rather than copying a broken edge case verbatim.
- Apply the `modern-web-guidance` limits above. Where the supported browsers are not established and a variant depends on them, record the dependency and the guide's fallback in the prototype record as a decision for planning.
- Distinguish observed behavior, code-only conclusions, and browser or device checks still pending. Do not claim visual verification from static inspection. Record unavailable required checks as pending or blocked in the record.
- Preserve explicit selection. Neither a default picker state nor a recommendation counts as the choice. A request to keep a variant records the chosen direction; production integration requires a separate approved plan and implementation.

### Simplicity inside the prototype

- Apply the Simplicity and reuse procedure in [engineering.md](engineering.md) within the prototype's scope and output boundary.
- Before building a variant, trace how the repository already handles comparable UI behavior: components, design tokens, shared services, and extension points. Reuse them inside the isolated files where practical. The prototype directory is an approved isolated preview, not a parallel production flow; do not wire it into production code. Record in the prototype record the established path that production integration should build on.
- Record each deliberate prototype simplification with a material limit: why it is sufficient for the design decision, its known limit, and the evidence that would trigger revisiting it during planning. Do not invent thresholds or weaken explicit requirements. Durable documentation changes wait for approved implementation. Do not add comment markers, a debt ledger, or another artifact.

### Building and verifying

1. Confirm the requested surface, required interactions, existing design constraints, and permitted preview approach from the ticket and repository. Resolve material gaps before construction.
2. Read the applicable linked skills and companions, inspect the target code, and establish the isolated output path.
3. Build three distinct variants by default, fewer if only fewer meaningful alternatives exist, and at most five when requested. Name each variant and its design difference before construction. Do not pad the set with color or copy changes alone.
4. Render one full-size variant at a time in realistic surrounding context. Use representative long and missing values and applicable loading, error, and empty states. Demonstrate each requested interaction with local state; identify simulated service behavior explicitly.
5. Verify every variant and picker control with available browser tooling. Check applicable keyboard and focus behavior, supported sizes, reduced motion, repeat interactions, reload selection, and console errors. Use existing tools only and keep any screenshots within this prototype's directory. Record exact evidence and remaining uncertainty; do not mark the prototype verified while required checks are pending.
6. Present the variants with their tradeoffs and a working preview URL or file path, and wait for the choice or a revision request. Keep the prototype available while selection is pending; do not promote or delete it automatically. If another round is requested, revise only the owned preview files and update the comparison and verification evidence.
7. After selection, record the exact choice and any constraints, and hand the record and the selected prototype path to the plan author. Do not write the plan, change an approved plan, or implement the selected design in production. Plan production integration and later cleanup explicitly; remove only this prototype's files when cleanup is authorized.

The Director chooses. The Chief of Staff takes the variants to the Director, with the designer's recommendation, and records the choice in `SCOPE.md`.

### The prototype record

Write the record as `UI_PROTOTYPE.md` in the target repository root, under [writing.md](writing.md), with these sections: `Scope and Constraints`, `Preview Files and Run Instructions`, `Variant Comparison`, `Verification Evidence and Pending Checks`, `Selection`, `Documentation Checkpoint`, and `Planning Handoff and Cleanup`.

- Record exact owned file paths, preview instructions, named variants and their tradeoffs, simulated behavior, verification commands or interactions and outcomes, and any required checks still pending.
- Set `Selection` to `Pending` until the decision owner explicitly chooses.
- Include the rationale, known limits, and revisit triggers for material simplifications. Label expected improvements without comparable evidence `unmeasured`.
- Under `Documentation Checkpoint`, record the durable documentation files and sections a selected design would affect and the planned validation, or an evidence-based `Not applicable` decision. Do not edit those files. Record prototype limitations, simulated behavior, and material simplification limits; the prototype is evidence for planning, not proof of production readiness.
- The handoff states that production integration has not occurred and keeps the planning, review, and approval gates.

When you present the prototype, include: the preview URL or file path and how to switch variants; a compact comparison of each variant's design difference, benefit, and cost; verification results and required checks still pending; the selection status and the record's path; and the next step: wait for the choice, revise the requested variants, or hand the selected direction to planning. Selection is not approval to implement.
