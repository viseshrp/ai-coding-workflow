# Documentation

These rules cover code comments, durable documentation, the documentation checkpoint, and decision records. The technical writers own durable documentation and write it during the build, on the ticket branch, so the ticket's pull request carries code and documentation as one change set. Engineers own code comments and docstrings, and tell the owning writer, through their handoff, every change to behavior, APIs, configuration, or operations. For an engineer, the documentation checkpoint of a step is complete when it names the affected documentation and the writer's update for it is merged into the ticket branch and validated, or when it records an evidence-based `Not applicable` decision. Every reviewer checks the checkpoint, and the Director reviews the changed documentation before merge under [code-review.md](code-review.md).

## Skills

- [documentation-and-adrs](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/documentation-and-adrs/SKILL.md)
- [source-driven-development](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/addyosmani__agent-skills/snapshot/skills/source-driven-development/SKILL.md), for checking that documented API behavior matches the installed version
- [verification-before-completion](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/obra__Superpowers/snapshot/skills/verification-before-completion/SKILL.md)

Read [skills-and-sources.md](skills-and-sources.md) for how to fetch these skills, and [writing.md](writing.md) for how to write.

## Code comments

- Document every added or changed string transformation with concrete examples showing representative input and expected output.
- Always add brief, detailed comments where they help readers understand the code with little effort.
- Comments must help readers understand the code with little effort.
- Comments must address the code itself, not be meta commentary about the task.
- Cleaning up stale comments is encouraged.
- Ensure every non-obvious change has an explanatory comment.
- Avoid bloated comment blocks. Include enough detail for junior engineers to understand easily.
- Do not leave commented-out code. Version control keeps the history.
- These comment rules decide comment findings. `documentation-and-adrs` advice not to comment the obvious stays true, but it does not remove a comment these rules require.

## Durable documentation

- Always update related documentation during implementation and fixes. Planning, review, and verification roles identify required updates and require their completion through the documentation checkpoint; they do not edit durable documentation when their role forbids it.
- Do not mark documentation `Not applicable` merely because your role has no permission to edit it.
- Find the correct docs folder by tracing GitHub Actions workflows, Makefiles, or other docs-build configuration.
- Append to the appropriate sections, or create new ones if required.
- Match the repository's existing documentation location, format, headings, and terminology before adding anything new.
- When you correct a document that keeps a change log, append a dated entry that says why it changed. Never rewrite or collapse earlier entries.
- Decide whether a document is stale from version control, not from how confident it sounds. `documentation-and-adrs` gives the commit-order check. When the order cannot be determined, report "can't tell", never "current".

## Changelog

- Follow the repository's convention. If the repository does not keep a changelog, do not start one.
- If it keeps one, the technical writer who owns the affected surface writes the entry, phrased around user impact and grouped the way the existing file groups entries. Engineers do not write changelog entries.

## Documentation checkpoint

- Complete a documentation checkpoint at every planning, implementation, review, verification, and handoff stage.
- Before an implementation-plan step can be marked complete, identify the user-, operator-, API-, configuration-, or developer-facing documentation affected by that step.
- Update the exact durable documentation files/sections in the same change set and validate them with the applicable docs build, link check, rendering check, or focused repository check when available.
- If no durable documentation change is needed, record an evidence-based `Not applicable` decision. Code comments, commit messages, and working notes do not substitute for durable documentation.
- Roles that cannot edit documentation verify the prior checkpoint and escalate a gap. They do not continue as though it passed.

## Decision records

- Write a decision record when the approved plan includes a decision that would be expensive to reverse: a framework, library, or major dependency; a data model or schema; an authentication strategy; an API architecture; build, hosting, or infrastructure choices.
- Use the repository's existing decision-record location, numbering, and headings. If none exists, use the default template in `documentation-and-adrs` only after the Engineering Manager confirms the repository wants decision records.
- The Distinguished Engineer approves a decision record before it is marked accepted. Never delete an old record; supersede it with a new one that references it.

## API and user-facing documentation

- Public APIs need documented parameters, return values, errors, and at least one example, in the form the repository already uses (inline docs, OpenAPI, or reference pages).
- Ground every documented behavior in the code at the current revision or in the installed library's documentation. Do not document intended behavior as shipped behavior.
- Verify that command and code examples still run as documented. Record the command and result.
- Keep secrets, real credentials, and personal data out of examples.

## Prose review

After checking the technical content, review the prose for the people who will use it. Clearer wording must not change the decision or its limits.

1. Mark the details that must survive the edit: names, numbers and units, commands, paths, links, conditions, trade-offs, and uncertainty. Check them against the code and decision context; flag anything you cannot substantiate.
2. Replace stock introductions, promotional adjectives, and repeated summaries with the concrete information the reader needs. Do not replace an unsupported claim with an invented example or a stronger guarantee.
3. Compare the edited document with the original and its sources. Restore any lost qualifier or caveat, and explain any unresolved factual question rather than polishing it away.
