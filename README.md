# AI Coding Workflow

Markdown instructions that take a coding task from idea to reviewed, tested code. They work with any AI agent that can read and edit a repository. There is nothing to install.

There are two ways to use this repository:

| | Use it when | You start with |
|---|---|---|
| [Agent team](#run-the-agent-team) | You want to agree the scope and leave the engineering decisions to the agents | [team/chief-of-staff.md](team/chief-of-staff.md) |
| [Phase prompts](#run-the-phase-prompts) | You want to approve the plan, choose the review fixes, and walk through the code yourself | [prompts/01](prompts/01_initial_exploration_any_model.md) |

## Setup

1. Clone this repository next to your project:

   ```bash
   git clone https://github.com/viseshrp/ai-coding-workflow.git
   ```

2. Install the [GitHub CLI](https://cli.github.com/) and sign in. The agents use it for issues and pull requests.
3. Open your agent in **your project**, not in this repository. The agent needs to read the files in this clone and fetch pages from GitHub.

In the examples below, replace `<pack>` with the path to your clone.

## Run the agent team

You are the Director: you file tickets, approve scope and plans, make product decisions, and approve each finished change. The agents fill the other [14 roles](team/README.md#org-chart). You talk to one of them, the Chief of Staff, in one session, and it starts the others for you.

1. **Scope the ticket.** Start a session with:

   ```text
   Read <pack>/team/chief-of-staff.md and take that role.
   Ticket: <describe the work, or paste a GitHub issue link>
   ```

   The Chief of Staff asks you questions and drafts `SCOPE.md`. Edit it or approve it. A feature takes the full track, and a small contained bug fix takes the shorter fix track.

2. **Let it run.** Once you approve the scope, the Chief of Staff starts each role the ticket needs, at most one agent per role, and comes back when it needs a decision from you.

If you close the session, start a new one and it picks up where it stopped:

```text
Read <pack>/team/chief-of-staff.md and take that role.
Continue the ticket in .tickets/<ticket-id>/.
```

This works best with an agent tool that can start other agents. In one that cannot, the Chief of Staff gives you the text to paste into a new session for each role.

You approve a feature twice after scoping. You see the Distinguished Engineer's summary of the plan's main decisions before any code is written, then its summary of the finished, tested change before it merges. You review any changed documentation at that same final stop. A small bug fix needs only the final approval. The build, review, fix, and test loops run without you.

To set technical direction across all your tickets, start a session with the Distinguished Engineer at any time:

```text
Read <pack>/team/distinguished-engineer.md and take that role.
Help me set the technical direction for this project.
```

[team/README.md](team/README.md) has the full process.

## Run the phase prompts

Start a session with:

```text
Read <pack>/prompts/01_initial_exploration_any_model.md completely and follow it.
Task: <describe the work>
```

Each phase writes its results to files in your project root and ends by naming the next step. Start a new session for each step and point the agent at the next file the same way.

| Step | Run | What you do |
|---|---|---|
| Explore | [01](prompts/01_initial_exploration_any_model.md) | Answer its questions |
| Plan | `INITIAL_PLANNING_PROMPT.md`, written by 01 | Read the plan in `FEATURE_SPEC_AND_PLAN.md` |
| Check the plan | [02](prompts/02_plan_critique_any_model.md) | If it says the plan is not ready, run `PLAN_REVISION_REQUEST.md`, then [03](prompts/03_plan_revision_verification_any_model.md) |
| Build | `EXECUTION_PROMPT.md`, written by the planning step | Nothing; it opens a pull request |
| Review | [04](prompts/04_review_branch_any_model.md) | Choose which findings to fix, or reply `go` to accept its defaults |
| Fix | `REVIEW_FIX_PROMPT.md`, written by 04, then [05](prompts/05_verify_review_fixes_any_model.md) | Repeat from 04 if 05 says so. It asks you about a finding that is still open after three attempts |
| Refresh the review | [06](prompts/06_refresh_review_and_walkthrough_any_model.md) | Note any findings it lists as unfixed |
| Walk through the code | [07](prompts/07_human_code_walkthrough.md) | Ask questions. Reply `AGREE` to request a change, `RESOLVE` to finish a file, and say when the walkthrough is complete |
| Make your changes | [08](prompts/08_implement_human_followup_any_model.md) | Skip this step if you agreed no changes |
| Write tests | [09](prompts/09_write_focused_tests_any_model.md) | Nothing |
| Audit tests | [10](prompts/10_test_audit_any_model.md) | Give it the closing message from 09. If it reports problems, run the step it names. When it passes, review the test changes |

You can start partway through:

- You have a branch that needs review: start at 04.
- You only want to walk through a finished pull request: start at 07.
- You only need tests: start at 09.

### Optional prompts

Run these on their own at any time. They are not part of the sequence above.

| Prompt | What you get |
|---|---|
| [11 Complexity audit](prompts/11_optional_complexity_audit_any_model.md) | A list in chat of code that could be simpler; changes nothing |
| [12 UI prototyping](prompts/12_optional_ui_prototyping_any_model.md) | Several UI versions to choose from before you plan |
| [13 Security audit](prompts/13_optional_security_audit_any_model.md) | Verified vulnerabilities in `.security-audit/`. Needs Node.js and an agent that can start other agents |

## Good to know

- When you run the phase prompts, start a new session for each step. The agent that wrote the code must not review it.
- The working files, such as `REVIEW.md` and `.tickets/`, stay in your project but out of your commits.
- When an agent is missing a decision, it stops and asks instead of guessing. On the team, the Chief of Staff brings you the questions only you can answer.
- Agents fetch the skills they need from [ai-skills-archive](https://github.com/viseshrp/ai-skills-archive).

## What is in this repository

| Path | Contents |
|---|---|
| [`team/`](team/README.md) | Agent roles, ticket process, and document templates |
| [`prompts/`](prompts/) | The 13 phase prompts |
| [`guidelines/`](guidelines/README.md) | The rules the team roles read |
| [`AGENTS.md`](AGENTS.md) | How to maintain this repository; read it before you change anything |
| `scripts/` | `check_team.py`, the consistency check to run before you commit |
| `sources/`, `archived/` | Original material and history; do not edit |

The simplicity rules in the prompts draw on [Ponytail](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/DietrichGebert__ponytail/snapshot/skills/ponytail/SKILL.md), [ponytail-review](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/DietrichGebert__ponytail/snapshot/skills/ponytail-review/SKILL.md), and [ponytail-gain](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/DietrichGebert__ponytail/snapshot/skills/ponytail-gain/SKILL.md).
