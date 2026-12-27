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

## Browser development

The catalog and offline queue tests need no browser. For the practice page and its entry from the maps, use Linux or WSL with Python 3.12, Git 2.38+ and either uv or Python venv with pip. From the repository root:

```sh
bash tools/setup.sh
~/.venvs/agentcompany/bin/python -B tests/test_practice.py
```

On fresh Ubuntu or in the cloud install step, run `bash tools/setup.sh --with-deps` from this checkout. This needs administrator privileges for Chromium libraries. No service needs starting. [Setup](tools/setup.sh) installs [pinned tools](requirements-dev.txt) into a dedicated environment, checks dependency compatibility and runs [acceptance](tools/check_environment.py). Use the printed interpreter in subsequent shells. Setup leaves the default Python alone.

The same environment supports browser work, numerical analysis and plotting. Set `AGENTCOMPANY_VENV` to choose another directory. Direct versions are pinned, transitive dependencies can change. Use a fresh directory to verify a clean install. Setup does not remove unrelated packages from an existing environment.

After publishing, run this in a fresh cloud task on main. For a multi-repository environment, append each additional checkout directory after `--cloud`.

```sh
~/.venvs/agentcompany/bin/python -B tools/check_environment.py --cloud
```

The ordinary check imports pinned packages, checks Git merge-tree and SQLite FTS5 and opens the real practice page offline. The cloud check also requires live origin/main and GitHub read access for each checkout, gh, rg, curl, jq, pdftotext, Node 24 and Chinese fonts. It reports missing host capabilities without installing tools or changing checkouts. Omit `--cloud` on PR branches or offline.

[Browser CI](.github/workflows/practice.yml) runs on HTML, browser test and setup changes. Keep the always-on catalog workflow for ordinary edits. Direct browser tests fail if the package or browser is missing, while general unittest discovery can skip them. See [practice checks](benchmarks/PRACTICE.md) for what to try beyond automation.

## Take over a pull request

For a first review, inspect the whole PR with `gh pr diff NUMBER`. The last commit can omit changes to the skill or its standalone prompt. When a reviewer names a checkpoint, confirm it is an ancestor of the current head and compare those two revisions. For example, with both commits available locally:

```sh
git merge-base --is-ancestor a73c7dd 59d90a0 && git diff --name-only a73c7dd 59d90a0
```

In [#65](https://github.com/xiongxianfei/AgentCompany/pull/65), that narrowed six files to three. If history changed or the checkpoint is uncertain, review the full change. When main also touched a shared file, compare the affected sections.

Before requesting another run, check CI and related reports. For example, `gh search prs 59d90a0 81cd822 --repo xiongxianfei/AgentCompany --match body` finds reports mentioning both revisions. Inspect the actual checks and combination. The old catalog passed, but [#79](https://github.com/xiongxianfei/AgentCompany/pull/79) later changed the evaluation guide and introduced a conflict with that same PR head. Recheck affected work on the current base. Search can miss other abbreviations and comments.

## Markdown source

Keep each prose paragraph on one source line and let the editor wrap it. Apply this to list items, block quotes, copyable prompts, examples, template fields and folded skill descriptions. Keep blank lines between paragraphs. Preserve meaningful breaks such as separate fields, aligned notes, tables, executable code and YAML structure.

## Experimental Lab

Use the [Lab](README.md#experimental-lab) for a promising idea whose benefit is uncertain. Each `lab/<name>/` contains a README with a short prompt and a self-contained `SKILL.md`. Link both from the README and catalog. Include a copyable example, the expected result, a case where the change should have no effect, evidence for and against, costs, limitations and the next test. Check installation separately from the recommended set.

In the trial PR, name the benefit, the simpler alternative, who will review it and when. At review, keep, simplify or retire the experiment. Distinguish a lack of opportunity from repeated failure.

Recommend an idea when repeated experience or independent tests show a useful outcome worth the cost. Evaluate the method separately from the convenience of installing it. Identify the forms and versions actually tested. Preserve negative findings and label revised wording separately.

## Review parallel work

When several open PRs may interact, ask “Which changes conflict, duplicate work or need my decision?” With permission for network reads and temporary writes, run [the queue check](tools/review_queue.py) from a trusted checkout on Linux with Python 3.11+, Git 2.38+ and an authenticated GitHub CLI.

```sh
python3 -IB tools/review_queue.py
```

The command fetches AgentCompany main and open non-draft PRs targeting it into a temporary repository. It executes the trusted upstream catalog only on regular Markdown-only changes. A new combined tree gets a catalog run only if both individual checks passed. Git comparisons alone cannot prove that links or features work together. Check overlapping intent before dropping duplicate work.

Required reviews remain visible while checks run. Confirm who needs to act and respect holds. Missing checks need investigation. A successful exit means the report ran. If the queue changed, rerun it.

Pairs use the lower PR number first. Above 15 pairs, only individual checks run. More than 100 open PRs stops the report. Test larger combinations separately.
