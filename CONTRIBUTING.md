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

Use the [Lab](README.md#experimental-lab) for a promising idea whose benefit is uncertain. Each `lab/<name>/` contains a README with a short prompt and a self-contained `SKILL.md`. Link both from the README and catalog. Include a copyable example, the expected result, a case where the change should have no effect, evidence for and against, costs, limitations and the next test. Check installation separately from the recommended set.

In the trial PR, name the benefit, the simpler alternative, who will review it and when. At review, keep, simplify or retire the experiment. Distinguish a lack of opportunity from repeated failure.

Recommend an idea when repeated experience or independent tests show a useful outcome worth the cost. Evaluate the method separately from the convenience of installing it. Identify the forms and versions actually tested. Preserve negative findings and label revised wording separately.

## Review parallel work

Ask the assistant “Which open PRs need my decision? Check them together and recommend what to do.” For example, if one PR adds a link and another removes its target, fix the link in your own authorized change before asking the maintainer to review it.

To see the underlying checks, run this from a trusted checkout with Python 3.11+, Git 2.38+ on Linux and an authenticated GitHub CLI.

```sh
python3 -IB tools/review_queue.py
```

The [tool](tools/review_queue.py) reads open PRs from xiongxianfei/AgentCompany. It fetches current main and PR heads into a temporary repository. It leaves the checkout and GitHub unchanged. Run it only where you trust current upstream main to run its catalog tests. It skips drafts and other target branches. A changed queue during verification invalidates the report. Rerun for a new snapshot.

- **Coordinate** first. Check whether a pair conflicts, breaks a check or delivers the same changes. Compare the intended outcomes before dropping duplicate work. **Overlap** means the paths intersect. Both edits might be useful.
- **Fix** covers conflicts, requested changes and interrupted or failed checks. **Check** flags gaps such as changed code requiring separate testing. **Wait** leaves unresolved checks visible.
- **Review** means read the actual change and its evidence. Check the brief, discussion, holds and required reviews before acting. A green check may predate a change on main. The local catalog result applies to the displayed revisions. It cannot establish the effect of a prompt on a user.

The tool checks the net change on main. It runs the catalog for regular Markdown-only changes and for pairs that passed individually. Other pairs get Git comparisons only. It tries the lower PR number first. It skips pair checks above 15 combinations and stops above 100 open PRs. It cannot predict three-way interactions between PRs or interpret review conversations. A successful exit means the report ran, even when it lists problems.

For an offline check of the queue itself, run `python3 -B -m unittest discover -s tests -p test_review_queue.py`. The fixtures use temporary Git histories and simulated GitHub status.
