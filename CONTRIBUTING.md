# Contributing to AgentCompany

Start with a correction, a useful expert practice, a research finding or a result worth repeating. A short issue with a fictional example is enough to start. Keep personal records and private conversations out of issues and pull requests. Use [private reporting](SECURITY.md) for sensitive concerns.

## What would improve for the user?

Use the [product principles](docs/PRODUCT.md) to weigh the result, the chance to learn and the user's time. Use the [design principles](docs/DESIGN.md) to decide which judgment to preserve and where the change belongs. Check [security boundaries](SECURITY.md#what-we-protect) for changes to data access or actions.

Show the current problem and the result you expect. Credit any practice or study you drew from and explain why it fits. Distinguish what you observed from what you predict.

Suppose an editor changes “review” to “approve” in a message to a colleague who can only advise. A useful fix preserves the reader’s role. Check that a genuine request for approval still asks for it, and that “just the revised text” gets no lesson.

Write repository content and internal records in English. Follow the requested language for user-facing work.

## Handbook

Start with a real choice. [Getting started](handbook/getting-started.md) shows how to ask for help. For [Best practices](handbook/best-practices.md), preserve the original intent in one or two sentences and name the judgment in plain language. Link a technical term only when it helps readers apply the idea elsewhere. Keep the [paper guide](handbook/daily-work.md) usable without AI.

Reconstruct examples without private details. Distinguish what happened from practice scenarios and give readers a way to check their own judgment. Link to the existing prompt or skill instead of copying its instructions.

## Skills and prompts

Improve an existing example, [prompt](PROMPTS.md) or [skill](README.md#recommended-skills) when it covers the need. Give each catalog entry a recognizable situation, a standalone prompt in a `text` code block, an example and an observable check. Keep examples and installation instructions outside the block so the copied text works on its own. Mark prompt-only entries explicitly. Link an optional skill when it adds useful guidance beyond the prompt. Keep both forms consistent about user control, permissions and required reviews.

For a pull request, describe what changed, what you compared and what remains uncertain. For fixes, show [the same regression check on both revisions](benchmarks/EVALUATION.md#reproduce-a-reported-defect) through the affected workflow. Follow the [evaluation guide](benchmarks/EVALUATION.md) for claims about outcomes. With Python 3.11 or later, run `python -B -m unittest discover -s tests -p test_catalog.py` from the repository root. These offline checks cover structure, local links, basic metadata and temporary cue previews and append-only feedback on disposable notes. Match the case of each directory and filename, including on Windows. They do not run a model or measure learning.

When changing [verify](.agents/skills/verify/SKILL.md), [compare the decisions it produces](benchmarks/EVALUATION.md#challenge-the-check). Include work it should leave alone.

When changing [skill metadata](https://agentskills.io/specification), check the skill in a fresh project too. Verify its name, description and location in Codex. A description can start in any language. An empty or repeated field can prevent loading. The catalog tests check common forms. Use the actual loader to check compatibility.

## Markdown source

Keep each prose paragraph on one source line and let the editor wrap it. Apply this to list items, block quotes, copyable prompts, examples, template fields and folded skill descriptions. Keep blank lines between paragraphs. Preserve meaningful breaks such as separate fields, aligned notes, tables, executable code and YAML structure.

## Experimental Lab

Use the [Lab](README.md#experimental-lab) for a promising idea whose value is uncertain. Try a prompt or example first. Each `lab/<name>/` needs a README with a short prompt, a copyable example, an observable check and a case to leave alone. Keep `SKILL.md` self-contained. Link both forms from the root README and catalog. Check installation separately.

In the Lab page or pull request, name the reviewer, the result worth testing and the next check. Set a decision date within 14 days of first merge. Decide sooner if the evidence is clear. A revision keeps the same deadline.

Compare ordinary help, the prompt and the skill on the same work. Can someone use the result when a decisive fact changes? Separate the method’s value from ease of installation. Report tested versions, gains, failures, effort and limits. Label later revisions separately. Distinguish no opportunity, an unseen offer, a declined offer and a trial with an unknown outcome. A safe rehearsal of a rare failure can test protection while demand stays unknown.

- **Promote** only when the extra form repeatedly improves outcomes or saves meaningful effort on different problems compared with simpler options. Weigh the gain against the cost, preserve safeguards and meet the [evaluation requirements](benchmarks/EVALUATION.md#comparing-approaches) before changing a default.
- **Simplify** if a prompt, example or existing skill delivers the value.
- **Close** if costs outweigh benefits or evidence is insufficient. Stop immediately for a permission breach.

Allow one extension of up to 14 days only for a specific missing observation with a credible opportunity and final date. A missed deadline closes the trial.

Record the decision in the same place. Keep useful guidance and contrary results. Remove the invitation to experiment and update files, links and checks in the same review. Reopen only for new evidence or a materially different test. The Lab may be empty.
