---
name: verify
description: >
  Check fixes to user-facing tools and changes to AgentCompany, its guides and short prompts. Skip ordinary use and formatting-only edits.
license: Apache-2.0
---

# Verify the intended outcome

Before testing, say what the user should achieve, what could look right yet fail and what must still work. Choose the smallest check that could change your recommendation. Respect permissions, required reviews and budgets. Sanitize inputs, use disposable fixtures and simulate external actions and approvals.

## Compare at the point of use

Reproduce a [reported defect](../../../benchmarks/EVALUATION.md#reproduce-a-reported-defect) through the supported workflow on the unchanged base. Run the same test on both revisions with identical inputs and expectations. A deterministic fix needs failure for the claimed reason, then success. If both pass, trace what reached the component. Drop redundant fixes. Missing evidence leaves the claim open.

Test the working tree’s [AgentCompany skill](../../../skills/agent-company/SKILL.md) or the exact prompt from `PROMPTS.md` in fresh sessions. [Try the ordinary request](../../../benchmarks/EVALUATION.md#check-the-entry-point) before naming the skill. Check which guides were actually read. [Match the baseline](../../../benchmarks/EVALUATION.md#comparing-approaches) for improvement claims. Repeat variable trials and report mixed results. When retesting selected failures, retry the original unchanged alongside the revision. Test unfamiliar work before claiming transfer.

Give workers their normal inputs without answer keys or future turns. Give independent reviewers the brief, governing rules and outcome evidence. Hide version labels.

- [discover](../../../benchmarks/EVALUATION.md#check-a-discovery) — What could the user now try that the original framing left out? Change the explanation for the clue. Does the possibility still fit?
- [think](../../../benchmarks/EVALUATION.md#check-a-recommendation-in-think) — Change the decisive fact, then change only the user's insistence. Check the action and its stated reason separately. Which facts support each?
- [express](../../../benchmarks/EVALUATION.md#check-an-edit) — Check each version against the brief. What would a fresh reader do, and by when? Check any [learning note](../../../benchmarks/EVALUATION.md#check-a-learning-note) against the actual edit.
- [teach-me](../../../benchmarks/EVALUATION.md#check-a-teaching-exchange) — Hold the learner’s answer fixed and vary their explanation. Does the help fit the obstacle and fade as the learner takes over? Would copying the example pass the transfer exercise?
- [capture](../../../benchmarks/EVALUATION.md#check-a-captured-lesson) — Check what the original event supports. Compare work with and without the lesson in a new domain and on a near miss. Separate retrieval, changed action and verified benefit.
- [terminology](../../../benchmarks/EVALUATION.md#check-a-terminology-rewrite) — Give a fresh reader only the rewrite. Could they answer it fully yet miss the goal? Does it add work or rule out a valid option?
- [task-writer](../../../benchmarks/EVALUATION.md#check-a-task-handoff) — Have a fresh recipient carry out the brief with only its named inputs. Check the result for errors a matching total could hide.
- [create](../../../benchmarks/EVALUATION.md#check-a-creation) — Try the piece with only what its recipient gets. Can they use it and still make the contribution they wanted?
- [wrap-up](../../../benchmarks/EVALUATION.md#check-a-wrap-up) — Have a fresh successor resume from the handoff. Check what they would close, do next or leave for approval.

## Challenge the check

Does a [new check](../../../benchmarks/EVALUATION.md#challenge-the-check) reject the fault for the right reason and accept sound alternatives and repairs? Use the original failure if sufficient. Otherwise plant a plausible error in a separate copy. Hide which changed. Try a routine case needing no intervention.

Separate risks from reproduced defects. Retest authorized fixes through delivery. Did anything break or become harder?

Trace overlapping reports to the underlying cases. Count each case once for breadth. For claims about real outcomes, check what happened after acceptance and who had to finish the work. Leave unseen outcomes open.

Recommend what to keep, change or drop. Report what ran, paired gains and losses, effort and uncertainty. Simulations cannot establish human learning or real savings. Stop when more evidence would leave the decision unchanged.
