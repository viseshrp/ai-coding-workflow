# Ticket Documents and Handoffs

These rules cover how roles pass work to each other. Every role reads this guideline. Agents share no chat history, so the documents in a ticket's folder are the only channel between roles. Any role, in any tool, must be able to pick up a ticket as a new agent from those documents alone.

## The ticket folder

- Ticket folders live in one shared checkout of the target repository: the clone the Chief of Staff names as the shared checkout, recorded with its absolute path in every `TICKET.md`. Each ticket has one folder in its root: `.tickets/<ticket-id>/`. Use the GitHub issue number as the ticket ID, such as `.tickets/142/`. For a pasted ticket, the Chief of Staff assigns an ID such as `T-2026-12-20-1` and records it in `TICKET.md`.
- Create and update ticket documents only in that folder, under the exact names below. Never create them in another subdirectory, under another name, or in another location. Treat a document found anywhere else, or under another name, as a failure and call it out.
- The ticket folder is working material, not target source. Never stage or commit anything under `.tickets/` unless the Director explicitly asks for that. Report in `TICKET.md` whether version control ignores `.tickets/`; do not edit ignore rules unless the ticket asks for it.
- So that no one commits a ticket folder by mistake, the Chief of Staff may add `.tickets/` to the shared checkout's local `.git/info/exclude`, which changes no tracked file and no shared ignore rule. Record in `TICKET.md` whether Git ignores the folder.
- Untracked files stay in place when the shared checkout changes branch, so the folder is visible to every ticket. A role working in another worktree reads and writes its ticket documents through the absolute path in `TICKET.md`, never through a copy in its own worktree. A role that cannot reach that path stops and reports it; it does not create a second ticket folder.
- `UI_PROTOTYPE.md`, `.ui-prototypes/<slug>/`, and `.security-audit/run-<N>/` stay at the paths [ui.md](ui.md) and [security.md](security.md) give them. Ticket documents refer to them by path.
- `.tickets/DIRECTION.md` is the one team document outside a ticket's folder. It holds the technical direction under [planning.md](planning.md). Only the Distinguished Engineer edits it, with the Director's approval.
- Read every document in the folder that your assignment names before you act. Do not edit another role's document except where this guideline or your role file says so. Earlier versions of a document are history: update a document in place, and do not delete entries from it.

## Branches and working copies

- Each ticket has one branch and one pull request. At triage the Chief of Staff creates the ticket branch from the head of `main`, named `ticket/<ticket-id>-<short-slug>` unless the repository's branching model names branches another way, and a worktree for it. Unless the repository or the Director names another place, put every worktree for the ticket under `<parent of the shared checkout>/<repository name>-worktrees/`, named after its branch with each `/` replaced by `-`. `TICKET.md` records the branch name and the worktree's absolute path.
- A role that works alone at its stage works in the ticket worktree on the ticket branch. When two roles work at the same time, such as both senior software engineers, or an engineer and an SDET on a fix, each works on its own sub-branch, `<ticket-branch>--<role-slug>`, cut from the ticket branch in its own worktree. The assignment names the branch and the worktree path.
- Push a sub-branch, but do not open a pull request for it. The ticket branch holds the ticket's only pull request; the first role to push to the ticket branch opens it, and every later role adds to it. This overrides the rule to open a pull request when a branch has none, for sub-branches only.
- When a role hands off work done on a sub-branch, the Chief of Staff merges the sub-branch into the ticket branch, resolves conflicts only where the resolution is mechanical, and otherwise returns the conflict to the authors. The Chief of Staff then removes the sub-branch's worktree and records the merge commit in `TICKET.md`. Before removing a worktree, confirm that its branch is merged and that `git status` in it shows no uncommitted change to a tracked or source file. Generated files, such as caches and build output, may be removed with the worktree; never force-remove a worktree that holds uncommitted work. Reviews, tests, audits, and the final review always run against the ticket branch.
- After the merge to `main`, the Chief of Staff removes the ticket worktree under the same rule, deletes the merged ticket branch and sub-branches where the repository's convention allows, and keeps the ticket folder as the ticket's record.
- Shared contracts, such as API shapes or schemas, land on the ticket branch before work that depends on them starts, or both sides build against an interface the approved plan fixes.

## Document metadata

Every ticket document starts with these lines under its title:

```markdown
Created by: <role title>
Created at: <ISO 8601 date and time with offset>
Updated at: <ISO 8601 date and time with offset>
```

Keep `Created by` and `Created at` unchanged after the first write. Refresh `Updated at` on every edit, and add the role title of the editor when it differs from the creator, such as `Updated at: 2026-12-20T14:05:00-05:00 (Senior SDET, Backend)`.

## Documents

| Document | Written by | Read by | Contents |
|---|---|---|---|
| `TICKET.md` | Chief of Staff only | every role | The ticket text or issue link, the approved track, the shared checkout path, the ticket branch and worktree path, triage (type, priority, teams, dependencies, timing), the stages skipped or re-run and why, merge commits of sub-branches, the assignment log, decisions with who made them and why, escalations, Director risk acceptances, outcome-check results, status, and the `Next step` line |
| `SCOPE.md` | Chief of Staff, approved by the Director | every role | The scope in [planning.md](planning.md): problem, outcome, goals and non-goals, high-level approach, scope boundary, constraints, priority, success measures and outcome check, launch expectations, track, and the Director's approval. Changed only with the Director's recorded approval |
| `BRIEF.md` | Engineering Manager | Distinguished Engineer | The brief in [planning.md](planning.md) |
| `PLAN.md` | plan author | every role on the ticket | The plan in [planning.md](planning.md); after the Director approves it, the approved plan, never edited during execution |
| `FIX_PLAN.md` | the role assigned the fix | Engineering Manager, SDET, reviewer, writer | The fix plan in [planning.md](planning.md), with the Engineering Manager's approval. Fix track only |
| `PLAN_INPUT_<team>.md` | the specialist the Chief of Staff asks: `design`, `security`, `platform`, `quality`, `documentation`, or `engineering` | Engineering Manager | That specialist's part of the plan, as [planning.md](planning.md) lists it |
| `PLAN_CRITIQUE.md` | Distinguished Engineer | plan author, Chief of Staff | The critique and verdict in [planning.md](planning.md), with stable `PC-n` identifiers, updated in place on later passes, the Director's summary, and the Director's plan approval, which the Chief of Staff records |
| `PLAN_REVISION_SUMMARY.md` | plan author | Distinguished Engineer | The revision summary in [planning.md](planning.md), including previous and revised wording of every changed or removed execution instruction |
| `PLAN_REVISION_VERIFICATION.md` | Distinguished Engineer | plan author, Chief of Staff | The concern-by-concern verification in [planning.md](planning.md) |
| `ASSIGNMENT_<NN>_<role-slug>.md` | Chief of Staff | the assignee | One assignment, under the rules below. `<NN>` counts assignments on the ticket from `01`; `<role-slug>` is the assignee's role file name, such as `ASSIGNMENT_03_senior-software-engineer-backend.md` |
| `REVIEW.md` | peer reviewer | Engineering Manager, author, verifier, Distinguished Engineer | The review report in [code-review.md](code-review.md), including the findings approval decisions and approved fix scopes |
| `WALKTHROUGH.md` | peer reviewer | Engineering Manager, Distinguished Engineer, Director | The change walkthrough in [code-review.md](code-review.md) |
| `SECURITY_REVIEW.md` | Senior Application Security Engineer | author, Engineering Manager, Chief of Staff, Distinguished Engineer | The security review in [security.md](security.md), in the finding format of [code-review.md](code-review.md) |
| `DESIGN_REVIEW.md` | Senior Product Designer | Engineering Manager, author, Chief of Staff, Distinguished Engineer | The design review and design sign-off in [ui.md](ui.md), in the finding format of [code-review.md](code-review.md) |
| `REVIEW_FIX_VERIFICATION.md` | fix verifier; the Senior Application Security Engineer verifies security findings, and the Senior Product Designer design findings, each in its own section | reviewer, Engineering Manager | The fix verification in [code-review.md](code-review.md), with fix attempts per finding |
| `TEST_REPORT.md` | SDET | the auditing SDET | The handoff to the audit in [testing.md](testing.md) |
| `TEST_AUDIT.md` | the SDET who did not write the tests | the test author, Engineering Manager, Distinguished Engineer | The audit report in [testing.md](testing.md), with stable finding identifiers kept across passes |
| `DOCS_REPORT.md` | technical writer | reviewer, Distinguished Engineer, Director | The durable documentation changed, its validation, or an evidence-based `Not applicable` decision for each plan step, under [documentation.md](documentation.md) |
| `RELEASE_READINESS.md` | Senior Platform Engineer, or the Senior Site Reliability Engineer when it wrote the platform steps, when [platform-and-release.md](platform-and-release.md) calls for it | Chief of Staff, the role that gives technical approval | The release-readiness result in [platform-and-release.md](platform-and-release.md) |
| `FOLLOWUPS.md` | Engineering Manager; the Senior Application Security Engineer, in its own section, for a risk acceptance request. Only when a finding is parked or a follow-up is proposed | Chief of Staff, Distinguished Engineer | The settlement of every parked finding, under [code-review.md](code-review.md): a proposed follow-up ticket or the reason it is dropped |
| `HANDOFF_<NN>_<role-slug>.md` | any role whose work has no other document in this table | the next role, Chief of Staff | One handoff, under the rules below. `<NN>` counts handoffs on the ticket from `01` |
| `FINAL_REVIEW.md` | Distinguished Engineer on the full track; Engineering Manager on the fix track | Chief of Staff, Director | The final review of the finished branch, its `Approved` or `Changes required` verdict, the Director's summary, and the Director's final approval of the change and its documentation, which the Chief of Staff records |

A security audit's own files stay in `.security-audit/run-<N>/`; the Senior Offensive Security Engineer reports the run path and the report's summary in a handoff document, and the Chief of Staff records them in `TICKET.md`. When a role's work produces no other document in this table, it writes a `HANDOFF_<NN>_<role-slug>.md`, taking the next unused number. Only the Chief of Staff writes `TICKET.md`; every other role reports to it through its own documents, and no two roles ever edit the same document at the same time. A document shared by several writers, such as `FOLLOWUPS.md` or `REVIEW_FIX_VERIFICATION.md`, gives each writer its own section, and each writer edits only its section.

## Templates

Start each document from its template in [`team/templates/`](../team/templates/README.md). A template gives the metadata block and the headings. The guideline named in the table above decides each section's content; where a template and a guideline differ, the guideline wins, and the template is corrected.

## Assignments

An assignment is the only input for the work it assigns. The assignee works from its role file and the assignment, whether it is a new agent or one continuing on the ticket, and needs nothing else from the Chief of Staff, who writes it.

- Write each assignment as a complete, direct-use instruction to the assignee. Do not write a helper note, a summary of what to do, a skeleton that expects another document to fill in the real requirements, or text that refers to an earlier conversation ("as discussed", "see above").
- Use these sections:
  - `## Role`: the role file to load.
  - `## Goal`: the outcome, in one or two sentences.
  - `## Context to read`: the exact ticket documents and repository paths to read, and which approved plan steps or accepted findings the work covers.
  - `## Success criteria`: what done means, with the acceptance criteria and their requirement sources.
  - `## Scope and constraints`: what the assignee may and may not change, the fix scope for each finding, and anything the role file or a guideline leaves to the assignment.
  - `## Stop rules`: when to stop and ask, and whom.
  - `## Required outputs`: the exact documents, commits, or pull-request changes to produce, by name.
  - `## Final report`: the sections the assignee ends with, under the guideline that governs the work.
  - `## Next step`: the role that receives the work afterward.
- Carry every requirement at its full level of detail. Do not replace explicit checklists, field lists, examples, conditions, exceptions, priorities, approval gates, or stop rules with compressed prose. Linking a guideline the assignee's role file already loads is enough for the guideline's standing rules; ticket-specific requirements belong in the assignment or the approved plan, and the assignment names the exact plan sections that apply.
- A fix assignment lists only the findings approved for that pass, each with its identifier, severity, approved fix scope, and attempt number, and states that every other finding stays unfixed. It carries the fix rules of [code-review.md](code-review.md) by link and the finding details in full.
- An assignment for plan input names the plan sections the specialist covers and the questions to answer. The specialist replies only in its `PLAN_INPUT_<team>.md`; the Engineering Manager merges the reply into `PLAN.md` and cites it. Contributors never edit `PLAN.md`.
- A test assignment lists the approved behavior to cover, the deferred test findings by identifier, and the audit findings routed back for correction, with their correction attempt counts.
- Before you hand an assignment over, re-read it against the approved plan, the accepted findings, and the guidelines it relies on, and repair any omission. Your own sense that it is complete is not the check.
- An assignment is never edited after the assignee starts. A change in scope, findings, or decisions goes in a new assignment with the next number, which states which earlier assignment it replaces.

## Handoffs

- End every ticket document and every assignment with `## Next step`, naming the next role and the step it takes. The Chief of Staff copies the next step into `TICKET.md`.
- A handoff names the next step; it does not describe how the next role does its work. A role that receives the work back, such as a reviewer after a fix verification, learns what happened from the documents it reads, not from a description written by the role that sent it back.
- Every handoff states: the ticket, what was done, the evidence (exact commands and results, file and line references), what is pending or blocked, and the next role and step. A handoff that claims a check passed includes the command and its result. Paste exact errors and logs; never paraphrase them.
- Refer to plan items, review findings, and audit findings only by their stable identifiers. Never repost an item under a new identifier in another document.
- When a required input document is missing, do not recreate it and do not guess its contents. Report what is missing to the Chief of Staff and stop, except where a guideline says the work proceeds without it, as a review does without a plan.
- Apply [writing.md](writing.md) to every ticket document.
