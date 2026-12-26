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

## Take over a pull request

Give the assistant the PR number, the result you want and any limits. For example, “Take over the review of #65. What needs my decision? Read only.” To continue an implementation, specify what the assistant may change. Check the original request and outstanding reviews. A handover grants no authority to post, approve or merge.

With public network reads allowed, the assistant can run the [scope check](tools/pr_scope.py) from a trusted AgentCompany checkout with Python 3.11+. No installation, GitHub login or local branch switch is needed.

```sh
python3 -IB tools/pr_scope.py 65
```

It reads the public GitHub API for one AgentCompany PR targeting main. It compares the whole proposal, the last commit against its first parent and shared paths changed on main. Add `--since a73c7dd` to use an earlier commit in the PR instead of the last commit's parent. Use a checkpoint only when you know what was reviewed. Updates can include changes brought in from main.

For [#65](https://github.com/xiongxianfei/AgentCompany/pull/65), [the last update](https://github.com/xiongxianfei/AgentCompany/compare/a73c7dd2e2ca8d5ce7686f6b5fec5f3768c23b54...59d90a00067266d4db7f501dfbac35bab84b7d27) touched references and the evaluation guide. [The whole proposal](https://github.com/xiongxianfei/AgentCompany/compare/3d353d5b37119f34de40f7d6f9bd861587421d2a...59d90a00067266d4db7f501dfbac35bab84b7d27) also changed the `teach-me` skill and standalone prompt. A first review needs both. Main at `81cd822` had also changed `PROMPTS.md`. Comparing the blocks people copy showed that main changed four other prompts.

**Before asking someone to rerun a check**, look for the latest result. When main has moved beyond the fork, the command also searches public AgentCompany PR descriptions for both seven-character revisions. Inspect the linked reports. Match the head, main, other changes included and the actual test. A combined run may leave an individual change untested. A mention proves nothing on its own. Search can miss results recorded elsewhere or with different abbreviations.

If access or the comparison is incomplete, use the available diff and identify the gap. When the assignment includes opening a PR, check the submitted revision and CI. Repair and retest within scope. Give the owner the result, decisive evidence and any remaining choice. Include the reviewed revision so another session can resume there.

To check the command offline, run `python3 -B -m unittest discover -s tests -p test_pr_scope.py`.

## Markdown source

Keep each prose paragraph on one source line and let the editor wrap it. Apply this to list items, block quotes, copyable prompts, examples, template fields and folded skill descriptions. Keep blank lines between paragraphs. Preserve meaningful breaks such as separate fields, aligned notes, tables, executable code and YAML structure.

## Experimental Lab

Use the [Lab](README.md#experimental-lab) for a promising idea whose benefit is uncertain. Each `lab/<name>/` contains a README with a short prompt and a self-contained `SKILL.md`. Link both from the README and catalog. Include a copyable example, the expected result, a case where the change should have no effect, evidence for and against, costs, limitations and the next test. Check installation separately from the recommended set.

In the trial PR, name the benefit, the simpler alternative, who will review it and when. At review, keep, simplify or retire the experiment. Distinguish a lack of opportunity from repeated failure.

Recommend an idea when repeated experience or independent tests show a useful outcome worth the cost. Evaluate the method separately from the convenience of installing it. Identify the forms and versions actually tested. Preserve negative findings and label revised wording separately.
