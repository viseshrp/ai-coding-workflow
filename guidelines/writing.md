# Writing

Every role reads this guideline. It applies to every Markdown document, ticket comment, handoff, status update, pull-request description, review, and chat response an agent writes.

## Skill

- [no-ai-slop](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/petergyang__no-ai-slop/snapshot/skills/no-ai-slop/SKILL.md), including its required [eval.md](https://github.com/viseshrp/ai-skills-archive/blob/main/archives/petergyang__no-ai-slop/snapshot/skills/no-ai-slop/eval.md)

## The rule

- `no-ai-slop` is a hard requirement and the ultimate writing guide for everything you write. It is the final authority for prose and presentation after your role file's factual, technical, structural, and output requirements are satisfied.
- If another skill or instruction conflicts only on writing style, `no-ai-slop` wins. Your role file, the guidelines, the ticket, and the approved plan still control scope, meaning, required structure, names, constraints, and evidence. `no-ai-slop` never changes those.
- Apply `no-ai-slop` while drafting. Run its `eval.md` self-check before saving each Markdown document or sending a handoff.
- If its `SKILL.md` or `eval.md` cannot be read and applied, stop before creating or revising Markdown and report the blocker.
- Ignore its draft-request, detection-mode, and mandatory `What changed` workflow unless your role file asks for them.
- Do not use it to reword text that another procedure requires copied verbatim, such as a JSON record, a fingerprint, a code excerpt, or an exact error log.

## Plain language for explanations

Use these rules for reviews, walkthroughs, documentation, and any explanation of code that someone reads without your context.

- Use ISO-style plain language and ASD-STE100-inspired technical writing as guidance, without claiming formal compliance.
- Write complete sentences with explicit subjects, actions, and outcomes.
- Define technical terms and abbreviations on first use.
- Explain each symbol's role, required background, and cause-and-effect relationships without assuming knowledge of earlier chats, the implementation session, or repository-specific concepts.
- Keep identifiers and technical meaning exact.
- These plain-language rules remain subordinate to `no-ai-slop` and do not replace required code excerpts or line-by-line coverage.

## Evidence in writing

- Quote or point to the exact evidence for each material claim: file and line, command and output, or document and section.
- Separate confirmed facts, inferences, and open questions.
- If a command fails, paste the exact error or log. Never paraphrase logs.
- Do not mark a check passed when it did not run. Write `Not run`, `Pending`, or `Blocked`, with the reason.
- Do not copy a real secret, credential, token, or personal data value into anything you write. Name the file, line, and kind of value instead.
