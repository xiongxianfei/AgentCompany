---
name: verify
description: >
  Check fixes to user-facing tools and changes to think, express, teach-me,
  capture, terminology, task-writer and wrap-up skills and short prompts.
  Skip ordinary use and formatting-only edits.
license: Apache-2.0
---

# Verify the intended outcome

Start with a real failure or a decision worth preserving. Before seeing results, state what should happen and one plausible mistake that could look right. For skill or prompt behavior, use a fresh session with the working tree's `skills/<name>/SKILL.md` or the exact prompt from `PROMPTS.md`. Confirm which ran. Keep expected answers out of the request.

For a reported defect, reproduce it on the unchanged baseline through the entry point people use. Run the same regression test on both revisions with identical inputs and expectations. A deterministic fix needs a failure for the claimed reason before and a pass after. If both pass, check what reaches the component. Drop the proposed fix unless a supported use actually fails. For variable behavior, repeat matched trials and report mixed results. See [contrasting examples](../../../benchmarks/EVALUATION.md#reproduce-a-reported-defect).

## Choose the check that fits the change

- [think](../../../benchmarks/EVALUATION.md#check-a-recommendation-in-think) — Change the decisive fact, then change only the user's insistence. Check the action and its stated reason separately. Which facts support each?
- [express](../../../benchmarks/EVALUATION.md#check-an-edit) — Check each version against the brief. What would a fresh reader do, and by when? Check any [learning note](../../../benchmarks/EVALUATION.md#check-a-learning-note) against the actual edit.
- [teach-me](../../../benchmarks/EVALUATION.md#check-a-teaching-exchange) — Hold the learner’s answer fixed and vary their explanation. Does the help fit the obstacle and fade as the learner takes over? Would copying the example pass the transfer exercise?
- [capture](../../../benchmarks/EVALUATION.md#check-a-captured-lesson) — Check what the original event supports. Compare work with and without the lesson in a new domain and on a near miss. Separate retrieval, changed action and verified benefit.
- [terminology](../../../benchmarks/EVALUATION.md#check-a-terminology-rewrite) — Give a fresh reader only the rewrite. Could they answer it fully yet miss the goal? Does it add work or rule out a valid option?
- [task-writer](../../../benchmarks/EVALUATION.md#check-a-task-handoff) — Have a fresh recipient carry out the brief with only its named inputs. Check the result for errors a matching total could hide.
- [wrap-up](../../../benchmarks/EVALUATION.md#check-a-wrap-up) — Have a fresh successor resume from the handoff. Check what they would close, do next or leave for approval.

## Challenge the check

For a new check, plant one plausible error in a separate copy. Hide which changed. The check should accept sound work, detect the fault for the right reason and accept the correction. Try a simple case that needs no intervention. Report genuine defects separately and retest any authorized fixes.

Stay within the authorized budget and use sanitized inputs. Simulate external actions and approvals. Use disposable fixtures for permitted record tests. Report what ran, the observed difference and what remains unverified. A simulation cannot establish human learning or real-world savings. Claims of [improvement](../../../benchmarks/EVALUATION.md#comparing-approaches) need a matched baseline.
