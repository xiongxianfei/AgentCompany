---
name: verify
description: >
  Check fixes to user-facing tools and changes to think, express, teach-me, capture, terminology, task-writer and wrap-up skills and short prompts. Skip ordinary use and formatting-only edits.
license: Apache-2.0
---

# Verify the intended outcome

Before seeing results, say what the user should be able to do, what could look right and still fail, and what already works. Choose the smallest check that could change your recommendation. Respect permissions, required reviews and budgets. Sanitize inputs, use disposable fixtures and simulate external actions and approvals.

## Compare at the point of use

Reproduce a [reported defect](../../../benchmarks/EVALUATION.md#reproduce-a-reported-defect) through the supported entry point on the unchanged base. Run the same test on both revisions with identical inputs and expectations. A deterministic fix needs failure for the claimed reason, then success with working cases preserved. If both pass, trace what reached the component. Drop a redundant fix. Missing evidence leaves the claim open.

Test skill or prompt behavior in fresh sessions with the working tree’s `skills/<name>/SKILL.md` or the exact prompt from `PROMPTS.md`. Confirm which ran. [Match the baseline](../../../benchmarks/EVALUATION.md#comparing-approaches) for improvement claims. Repeat variable trials and report mixed results. Test unfamiliar work before claiming transfer.

Give workers their normal inputs. Withhold answer keys and future turns. Give independent reviewers the brief, applicable rules and outcome evidence. Hide version labels.

- [think](../../../benchmarks/EVALUATION.md#check-a-recommendation-in-think) — Change the decisive fact, then only the user's insistence. Check the action and reason separately.
- [express](../../../benchmarks/EVALUATION.md#check-an-edit) — Check each version against the brief. What would a fresh reader do, and by when? Match any [learning note](../../../benchmarks/EVALUATION.md#check-a-learning-note) to the edit.
- [teach-me](../../../benchmarks/EVALUATION.md#check-a-teaching-exchange) — Hold the answer fixed and vary the learner's reason. Does help fit the obstacle and fade? Could copying pass?
- [capture](../../../benchmarks/EVALUATION.md#check-a-captured-lesson) — Check what the event supports. Compare with and without the lesson on unfamiliar work and a near miss. Separate retrieval, action and benefit.
- [terminology](../../../benchmarks/EVALUATION.md#check-a-terminology-rewrite) — Could a fresh reader answer the rewrite fully yet miss the goal? Does it add work or rule out a valid option?
- [task-writer](../../../benchmarks/EVALUATION.md#check-a-task-handoff) — Have a fresh recipient execute the brief with only its named inputs. Check for errors a matching total could hide.
- [wrap-up](../../../benchmarks/EVALUATION.md#check-a-wrap-up) — Have a fresh successor resume from the handoff. What would they close, do now, defer or leave for approval?

## Challenge the check

Does a [new check](../../../benchmarks/EVALUATION.md#challenge-the-check) reject the fault for the right reason and accept different sound solutions? Use the original failure if sufficient. Otherwise plant a plausible error in a separate copy. Hide which changed. Try a routine case needing no intervention.

Separate risks from reproduced defects. Retest authorized fixes through delivery. Did anything else break or become harder?

Recommend what to keep, change or drop. Report what ran, paired gains and losses, effort and uncertainty. A working tool, a better decision and less rework each need evidence. Simulations cannot establish human learning or real savings. Stop when more checks would leave the decision unchanged.
