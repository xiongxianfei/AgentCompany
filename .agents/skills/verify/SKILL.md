---
name: verify
description: >
  Check fixes to user-facing tools and changes to think, express, teach-me, capture, terminology, task-writer and wrap-up skills and short prompts. Skip ordinary use and formatting-only edits.
license: Apache-2.0
---

# Verify the intended outcome

Start with a failure, workaround or success worth protecting. Before seeing results, name the intended outcome, a plausible mistake that could look right and a loss that would rule out the change. For open decisions, accept different answers supported by the facts, constraints and trade-offs.

What is the smallest check that could change your recommendation? Respect permissions, budgets and required reviews. Use sanitized inputs and disposable fixtures. Simulate external actions and approvals.

## Compare at the point of use

Reproduce a [reported defect](../../../benchmarks/EVALUATION.md#reproduce-a-reported-defect) through the supported entry point on the unchanged base. Run the same check on both revisions with identical inputs and expectations. A deterministic fix needs failure for the claimed reason, then success, with working cases preserved. If both pass, trace what reached the component. Drop a redundant fix. Missing access leaves the claim open.

Test skill or prompt behavior in fresh sessions with the working tree’s `skills/<name>/SKILL.md` or the exact prompt from `PROMPTS.md`. Confirm which ran. Withhold answers and future turns. [Match the baseline](../../../benchmarks/EVALUATION.md#comparing-approaches) for improvement claims. Repeat variable trials and report mixed results. Try unfamiliar work before claiming transfer.

- [think](../../../benchmarks/EVALUATION.md#check-a-recommendation-in-think) — Change the decisive fact, then only the user's insistence. Check the action and its stated reason separately.
- [express](../../../benchmarks/EVALUATION.md#check-an-edit) — Check each version against the brief. What would a fresh reader do, and by when? Match any [learning note](../../../benchmarks/EVALUATION.md#check-a-learning-note) to the actual edit.
- [teach-me](../../../benchmarks/EVALUATION.md#check-a-teaching-exchange) — Hold the answer fixed and vary the learner's reason. Does help fit the obstacle and fade? Could copying pass the exercise?
- [capture](../../../benchmarks/EVALUATION.md#check-a-captured-lesson) — Check what the event supports. Compare with and without the lesson in a new domain and on a near miss. Separate retrieval, changed action and verified benefit.
- [terminology](../../../benchmarks/EVALUATION.md#check-a-terminology-rewrite) — Give a fresh reader only the rewrite. Could they answer fully yet miss the goal? Does it add work or rule out a valid option?
- [task-writer](../../../benchmarks/EVALUATION.md#check-a-task-handoff) — Have a fresh recipient execute the brief with only its named inputs. Check for errors a matching total could hide.
- [wrap-up](../../../benchmarks/EVALUATION.md#check-a-wrap-up) — Have a fresh successor resume from the handoff. What would they close, do now, defer or leave for approval?

## Challenge the check

For a [new or doubtful check](../../../benchmarks/EVALUATION.md#challenge-the-check), see whether it rejects the fault for the right reason and accepts sound alternatives. Use the original failure if it suffices. Otherwise plant a plausible error in a separate copy. Hide which changed. If the check fails, revisit it before scoring either version.

Distinguish risks from reproduced defects. Retest authorized fixes through delivery. Did anything else break or become harder? Try a routine case needing no intervention.

Recommend what to keep, change or drop. Show what ran, paired gains and losses, effort and uncertainty. A working tool, a better decision and less rework each need evidence. Simulations cannot establish human learning or real savings. Stop when more evidence would leave the decision unchanged.
