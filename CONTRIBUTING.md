# Contributing to AgentCompany

Start with a correction, a useful expert practice, a research finding or a result worth repeating. A short issue with a fictional example is enough to start. Keep personal records and private conversations out of issues and pull requests. Use [private reporting](SECURITY.md) for sensitive concerns.

## What would improve for the user?

- **Better results.** What did the user need to accomplish? Show where the current approach falls short and how someone could check a better result.
- **Personal growth.** If a judgment is worth learning, identify what an expert noticed. Change one fact to show when a different choice makes sense.
- **Better life.** What effort would the change save or add? Respect requests for just the result. Include a routine case that should stay quick.

Focus on the benefit you expect and the trade-offs that matter. A shorter correction can be valuable on its own. Credit the practice or study you drew from and explain why it might apply here. Separate what you observed from what you expect.

Suppose an editor changes “review” to “approve” in a message to a colleague who can only advise. A useful fix preserves the reader’s role. Check that a genuine request for approval still asks for it, and that “just the revised text” gets no lesson.

Write repository content and internal records in English. Follow the requested language for user-facing work.

## Handbook

Start with a real choice. [Getting started](handbook/getting-started.md) shows how to ask for help. For [Best practices](handbook/best-practices.md), preserve the original intent in one or two sentences and name the judgment in plain language. Link a technical term only when it helps readers apply the idea elsewhere. Keep the [paper guide](handbook/daily-work.md) usable without AI.

Reconstruct examples without private details. Distinguish what happened from practice scenarios and give readers a way to check their own judgment. Link to the existing prompt or skill instead of copying its instructions.

## Skills and prompts

Improve an existing example, [prompt](PROMPTS.md) or [skill](README.md#recommended-skills) when it covers the need. Give each catalog entry a recognizable situation, a standalone prompt in a `text` code block, an example and an observable check. Keep examples and installation instructions outside the block so the copied text works on its own. Mark prompt-only entries explicitly. Link an optional skill when it adds useful guidance beyond the prompt. Keep both forms consistent about user control, permissions and required reviews.

Before a rewrite, pick an actual result users rely on and identify the judgment that made it work. Check which version they used. Try the same work with the candidate and verify that the judgment survives, even if the steps change. If the old behavior caused the problem, keep that example as a failure to correct.

For a pull request, describe what changed, what you compared and what remains uncertain. Follow the [evaluation guide](benchmarks/EVALUATION.md) for claims about outcomes. With Python 3.11 or later, run `python -B -m unittest discover -s tests -p test_catalog.py` from the repository root. These offline checks cover structure, local links, basic metadata and temporary cue previews and append-only feedback on disposable notes. Match the case of each directory and filename, including on Windows. They do not run a model or measure learning.

When changing [skill metadata](https://agentskills.io/specification), check the skill in a fresh project too. Verify its name, description and location in Codex. A description can start in any language. An empty or repeated field can prevent loading. The catalog tests check common forms. Use the actual loader to check compatibility.

## Experimental Lab

Use the [Lab](README.md#experimental-lab) for a promising idea whose benefit is uncertain. Each `lab/<name>/` contains a README with a short prompt and a self-contained `SKILL.md`. Link both from the README and catalog. Include a copyable example, the expected result, a case where the change should have no effect, evidence for and against, costs, limitations and the next test. Check installation separately from the recommended set.

Recommend an idea when repeated experience or independent tests show a useful outcome worth the cost. Evaluate the method separately from the convenience of installing it. Identify the forms and versions actually tested. Preserve negative findings and label revised wording separately.
