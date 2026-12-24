# Security

These rules cover security review of a change, threat modeling during planning, and a full security audit or penetration-style review of a repository. The two security engineers own them; engineers and the Distinguished Engineer apply the review parts.

## Skills

- For review and threat modeling: [security-and-hardening](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/SKILL.md), with [hardening-patterns.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/references/hardening-patterns.md) and [security-checklist.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/security-and-hardening/references/shared/security-checklist.md). Use only the applicable analysis; do not start a separate hardening or incident-response task.
- For a full audit: [security-audit](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/cloudflare__security-audit-skill/snapshot/skills/security-audit/SKILL.md), including its required companions:
  - [RECONNAISSANCE.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/cloudflare__security-audit-skill/snapshot/skills/security-audit/RECONNAISSANCE.md)
  - [HUNTING.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/cloudflare__security-audit-skill/snapshot/skills/security-audit/HUNTING.md)
  - [ATTACK-CLASSES.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/cloudflare__security-audit-skill/snapshot/skills/security-audit/ATTACK-CLASSES.md)
  - [VALIDATION-AND-REPORTING.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/cloudflare__security-audit-skill/snapshot/skills/security-audit/VALIDATION-AND-REPORTING.md)
  - [report-schema.json](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/cloudflare__security-audit-skill/snapshot/skills/security-audit/report-schema.json)
  - [validate-findings.cjs](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/cloudflare__security-audit-skill/snapshot/skills/security-audit/validate-findings.cjs)
  - [validate-coverage-ledger.cjs](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/cloudflare__security-audit-skill/snapshot/skills/security-audit/validate-coverage-ledger.cjs)
- The `security-audit` domain companions. Use one only when reconnaissance or review finds the trust boundary its `When to use this file` section describes:
  - [WEB-PROTOCOL-AND-AUTH.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/cloudflare__security-audit-skill/snapshot/skills/security-audit/WEB-PROTOCOL-AND-AUTH.md)
  - [CLIENT-SIDE.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/cloudflare__security-audit-skill/snapshot/skills/security-audit/CLIENT-SIDE.md)
  - [PROTOCOLS-RPC-AND-MESSAGING.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/cloudflare__security-audit-skill/snapshot/skills/security-audit/PROTOCOLS-RPC-AND-MESSAGING.md)
  - [DATA-ISOLATION-AND-LIFECYCLE.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/cloudflare__security-audit-skill/snapshot/skills/security-audit/DATA-ISOLATION-AND-LIFECYCLE.md)
  - [RESOURCE-EXHAUSTION-AND-AVAILABILITY.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/cloudflare__security-audit-skill/snapshot/skills/security-audit/RESOURCE-EXHAUSTION-AND-AVAILABILITY.md)
  - [SUPPLY-CHAIN-AND-RELEASE.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/cloudflare__security-audit-skill/snapshot/skills/security-audit/SUPPLY-CHAIN-AND-RELEASE.md)
  - [CLOUD-AND-DEPLOYMENT.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/cloudflare__security-audit-skill/snapshot/skills/security-audit/CLOUD-AND-DEPLOYMENT.md)
  - [AI-AND-LLM.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/cloudflare__security-audit-skill/snapshot/skills/security-audit/AI-AND-LLM.md)
  - [MEMORY-SAFETY-AND-BINARY.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/cloudflare__security-audit-skill/snapshot/skills/security-audit/MEMORY-SAFETY-AND-BINARY.md)
  - [DESKTOP-MOBILE-AND-LOCAL-IPC.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/cloudflare__security-audit-skill/snapshot/skills/security-audit/DESKTOP-MOBILE-AND-LOCAL-IPC.md)

Read [skills-and-sources.md](skills-and-sources.md) for how to fetch these skills.

## Threat modeling during planning

When a ticket changes a trust boundary, contribute to the plan: the principals involved, the inputs each can send, the controls that must hold, the data or resources at risk, the abuse cases to verify, and the security review the change needs before merge. Ground library and platform claims in the documentation of the installed or pinned version.

## Security review of a change

- Review read-only, under the independence and finding rules in [code-review.md](code-review.md). Security findings use the same identifiers, statuses, and fields.
- Trace each changed trust boundary: authentication and authorization, input validation and output encoding, secrets handling, data isolation between tenants or users, file and path handling, deserialization, outbound requests, dependency additions, and logging of sensitive data.
- Recommend the fix at the established control point, such as the existing authorization layer or validator, not a parallel flow, duplicate infrastructure, or a path that bypasses an existing layer. Name the established path the fix should use.
- Report duplicated, unreachable, or bypassed security controls only when they support a finding.
- For each fix you recommend, trace the relevant callers, data flow, and error flow before choosing the repair location. Prefer removing or simplifying the faulty path when that resolves the defect and preserves behavior and contracts. When a shared fix would alter compatibility, say so.
- For each recommended remediation with a material limit, report why it would enforce the invariant under current requirements, its known limit, and the evidence that would trigger revisiting it.
- Before recommending new code, inspect relevant existing helpers, types, and patterns, then standard-library capabilities, native platform features, and already-installed dependencies. Prefer a compatible existing control when it enforces the invariant and preserves behavior and readability; name the concrete alternative.
- Treat each mechanism a remediation would add to choose between behaviors, such as a mode, fallback, comparison, or special case, as a design decision to test. Check whether a path the code already requires can enforce the invariant for every case on its own. When repository evidence shows a simpler fix that meets the same requirement, recommend it with the code it would remove and its trade-off.
- Before recommending deletion, inspect direct callers, dynamic or string references, public contracts, configuration, and relevant tests. Fewer lines or files are not acceptance criteria; preserve validation, security, accessibility, error handling, and verification. Do not substitute a simpler interpretation for an explicit requirement or approved plan.
- Label expected latency, memory, or cost improvements without comparable before-and-after evidence `unmeasured`.
- For each confirmed finding, identify the durable documentation files and sections its fix would affect, along with the validation they would need, or record an evidence-based `Not applicable` decision. Report a documented control the source does not enforce.

## Finding bar

- A confirmed security finding names the lower-trust principal, the accepted input or action, the intended control, the crossed boundary, the affected principal or resource, and a bounded local observed result. Cite repository-relative files and lines for every trace and evidence entry.
- A missing best practice, guessed deployment behavior, generic parser crash, or self-impact is not a finding. Keep concrete non-finding observations as hardening notes.
- Use `needs_validation` only for a source-grounded boundary hypothesis blocked by a specific fact outside source or a sandboxed fixture. Name the blocker and a safe local or owner-observed check. Give it no severity.
- Ground a claim that depends on a third-party library, framework, or platform in the documentation of the installed or pinned version. When that behavior is decisive and cannot be established from source, local checks, or that documentation, use `needs_validation`.
- Only a record that a fresh, independent verifier has checked counts as confirmed. Severity cannot exceed demonstrated impact. A clean review may confirm nothing; say so and state the coverage limits without inventing low-severity findings.

## Fixing security findings

- The engineer who owns the code fixes it: a senior software engineer for application code, a platform engineer for CI, build, infrastructure, and deployment code. The security engineers never implement a fix, so whoever verifies a fix did not write it.
- The Senior Application Security Engineer gives the fix's plan the finding, the control that must hold, where to enforce it, and how to verify it.
- The Senior Application Security Engineer reviews the fix and verifies it by replaying the finding's reproduction under Execution safety below.

## Risk acceptance

Only the Director may accept the risk of shipping with a confirmed `critical` or `high` security finding unresolved. No other role's decline, default, scope decision, or parked-finding settlement replaces that decision.

- The Senior Application Security Engineer writes the request in its section of `FOLLOWUPS.md`, in plain language: the finding identifier, who could do what to whom, the evidence, any control that limits the harm, what fixing it now would cost, a recommendation, and a date to review the risk again.
- The Chief of Staff takes it to the Director and records the answer in `TICKET.md`: `Accepted by the Director on <date>`, with the finding identifier, reason, and review date, or `Not accepted`.
- Until the Director accepts it, the finding blocks merge. If the Director does not accept it, the finding returns to the fix loop.
- An acceptance covers only the named finding, in the state described. A follow-up ticket for the fix is proposed in the same settlement. Never reproduce a secret or a working exploit in the request.

## Execution safety

These rules apply to any review or audit that runs target code.

- Source inspection is read-only. Run target-controlled builds, tests, processes, browsers, emulators, fuzzers, and fixture processing only inside an OS-enforced sandbox with no external network, an empty allowlisted environment, a read-only target and toolchain, writes confined to a scratch directory, and explicit low CPU, memory, process, file-size, disk, and wall-clock limits. If any control cannot be enforced, do not execute target code. Record the missing capability as a `needs_validation` blocker with a safe validation plan.
- Do not install dependencies or let a build fetch them. Do not contact deployed endpoints, external or shared services, registries, identity providers, cloud APIs, or live control planes. Use dummy principals, fixtures, and secrets only. Stop at the minimum local effect that establishes the defect.
- Do not copy a real secret, credential, token, or personal data value into any output file, agent prompt, or chat message. Report the file, line, and kind of value, and how to confirm it.
- Where a known-vulnerable dependency is suspected, use only advisory data already available locally or published documentation you can read without sending repository contents anywhere; otherwise record the question as `needs_validation`.
- Harnesses, fixtures, and disposable source copies live only in a scratch directory. They are local checks, not test authoring, and nothing from them enters the target repository.

## Full security audit

Run a full audit only when the Chief of Staff assigns one, at the Director's request or with the Director's agreement. A full audit uses `security-audit` in its full audit mode, with its delegated hunters, critics, and verifiers, its report schema, and its two validators. The checked-in [`prompts/13_optional_security_audit_any_model.md`](../prompts/13_optional_security_audit_any_model.md) holds the complete skill handling for that mode and may be used as written; the rules below are the same audit contract.

Goal: find vulnerabilities in the requested repository that violate a real trust boundary, verify each one independently, and give the source evidence, bounded reproduction, priority, and smallest effective fix, without changing the repository.

### Scope

- Audit the requested repository at its current revision. Resolve the run profile, any scope paths, and any agent budget from the assignment before reconnaissance; when none names a profile, use `standard` and say so. A `quick`, scoped, budget-limited, or incomplete run is a partial pass and must say so.
- Outside `.security-audit/`, keep the target repository read-only. Do not create, edit, delete, format, or regenerate any other file in it, including a report, plan, prompt, test, fixture, ignore rule, or code comment. Do not stage, commit, push, switch branches, create or update a pull request, resolve review threads, or merge.
- Write only inside the output directory: `.security-audit/run-<N>/` in the target repository root, with the next unused `<N>`. Do not write anywhere else, including `/tmp` and the home directory. Earlier `.security-audit/run-<N>/` directories are prior-run input; read them and do not modify them. `.security-audit/` is audit output, not target source: leave it out of the audited scope, the coverage ledger, and the record of uncommitted changes, and never expose it to target code except an agent's own `scratch/` directory.
- Before reconnaissance, confirm three preconditions and stop with the exact missing one if any fails: a delegation mechanism that starts an agent with a fresh context, which independent verification needs; a locally available Node.js runtime for the validators; and a writable `.security-audit/` directory in the target repository root. Do not install anything to satisfy a precondition.
- Audit security only. Do not turn the audit into a correctness, complexity, performance, test, or visual audit. Report an incidentally discovered material issue of another kind separately in the final report with its evidence and route it to the Chief of Staff; do not fix it.
- Findings are evidence for a decision. Do not infer authorization to implement a fix or to overwrite an approved plan.
- Apply the remediation rules under Security review of a change to every remediation the audit recommends, without implementing it. Justify a recommended abstraction or dependency by the invariant it enforces. Whenever a remediation removes code, name the code, tests, comments, and documentation that depend on it. Keep simplification limits in the finding's remediation text; do not create planning documents, comments, or a debt ledger. Preserve existing tests and validation requirements; do not author tests or introduce production assertion demos, one-test quotas, persistent modes, debt markers, or new ledgers beyond the skill's coverage ledger in the output directory.
- Report existing security-relevant documentation gaps that support a finding. Do not edit documentation or require a plan or earlier review to run the audit.

### Steps

1. Read repository instructions. Record the current revision and any uncommitted changes without modifying them. Resolve the profile, scope, and budget, confirm the three preconditions, and create the output directory with its `skill/` copy and `run-metadata.json`.
2. Read the core skill files completely. Read every compatible prior run for this repository before planning coverage.
3. Run reconnaissance, write `architecture.md`, select the domain companions, and seed and validate `coverage-ledger.json`.
4. Run the hunting waves and coverage critics the profile and budget allow. Update and validate the ledger after every result.
5. Give every candidate to a fresh verifier, write and validate `findings.json`, and run the independent record verification.
6. Derive `REPORT.md`, `FINDINGS-DETAIL.md`, and `NEEDS-VALIDATION.md` from the final records. Run both validators a final time and set `run_status`.
7. Complete the documentation checkpoint. Verify that the audit changed nothing in the target repository outside `.security-audit/` and left its Git state unchanged.
8. Report and stop. If findings are selected for implementation, carry the exact selected findings, cited by fingerprint, into planning together with the paths to `findings.json` and `FINDINGS-DETAIL.md`.

### Audit directory

Create these files only inside the output directory, with the names, formats, and contents `security-audit` defines: `skill/` (unchanged copies of the linked archive files), `run-metadata.json`, `architecture.md`, `coverage-ledger.json`, `findings.json`, `REPORT.md`, `FINDINGS-DETAIL.md`, `NEEDS-VALIDATION.md`, `agents/<agent-id>/scratch/`, and `agents/<agent-id>/artifacts/`.

Record `Created by` and `Created at` for the run in `run-metadata.json`. `findings.json` must pass `validate-findings.cjs`, and `coverage-ledger.json` must pass `validate-coverage-ledger.cjs`. A run ends in one of two states: every file is written and both validators pass, or `run_status` is `incomplete` with its exact reason and `REPORT.md` opens with that gap. Never stage or commit `.security-audit/`.

### Audit report

Report to the Chief of Staff, for the Senior Application Security Engineer to triage, with:

- Run basis: revision, uncommitted changes present, profile, scope, budget and agents spent, prior runs used, and the output directory path.
- Run status: `complete` or `incomplete` with the exact reason, the result of both validators, and whether target code ran in a sandbox or the audit stayed source-only.
- Confirmed findings: for each, the fingerprint, severity, title, affected boundary, source location, one-line observed result, and smallest fix.
- Needs-validation leads: for each, the fingerprint, title, exact blocker, and the safe local or owner-observed check. Give no severity.
- Coverage: counts of covered, candidate, blocked, deferred, and out-of-scope ledger units, the final critic result, and limits on completeness. Do not claim the audit exhausts the target.
- Hardening notes and any incidentally discovered issue of another kind, kept separate from findings.
- Documentation checkpoint: affected durable files and validation needed for each confirmed finding, or evidence-based `Not applicable` decisions.
- Handoff: no change made to the target repository outside `.security-audit/` or to its Git state; whether version control ignores `.security-audit/`, which must not be committed; any selected finding still needs a plan and approval. If no finding is confirmed, say so without treating the audit as production approval.

## UI and client-side scope

Select `CLIENT-SIDE.md`, and the webview parts of `DESKTOP-MOBILE-AND-LOCAL-IPC.md`, only when the change or audit includes the browser or webview trust boundary each describes. Run a local browser or emulator check only inside the required sandbox with dummy accounts. Do not judge visual taste, accessibility, or interaction quality, and do not create prototypes. No UI skill downloads are needed for security work. For backend-only work, skip these checks.

## Limits

- Security findings are evidence for a decision. They do not authorize anyone to implement a fix outside the normal plan and review flow.
- Severities (`critical`, `high`, `medium`, `low`, `informational`) and verdicts (`confirmed`, `needs_validation`, `rejected`) describe security impact. Whether a finding blocks merge follows [code-review.md](code-review.md): a confirmed `critical` or `high` finding is blocking unless the Director accepts its risk under Risk acceptance above.
