---
name: verify
description: >
  Test what a fresh recipient does after a behavior change or suspected
  regression in AgentCompany's terminology, task-writer or wrap-up skill
  or short prompt. Skip formatting-only edits and ordinary use of the skills.
license: Apache-2.0
---

# Verify a handoff

1. **Run the change.** Pick a real failure or a case below. State the intended action and a plausible mistake before seeing results. Give a fresh session the sanitized request and normal inputs. Point it to the working tree's `skills/<name>/SKILL.md` or paste the changed prompt from `PROMPTS.md`. Confirm which version ran. Keep the answer key private.
2. **Try to break it.** Have another fresh session simulate the next step using only the deliverable and the recipient's inputs. Compare the action with the original goal. When testing a new check, plant one plausible fault in a separate copy. Run the same check blind on both. It must accept the sound result and catch the fault for the right reason.
3. **Verify the correction.** Restore the copy. Fix real defects within scope and repeat the affected handoff. Report what ran, the observed difference and any limits. Separate planted errors from actual failures. If blocked, report the stopping point.

Choose the relevant [evaluation case](../../../benchmarks/EVALUATION.md). Change one decisive fact to catch a check that always favors the same answer.

- [Terminology](../../../benchmarks/EVALUATION.md#check-a-terminology-rewrite) — Give only the rewrite. Ask for a reply. Check the learning note separately.
- [Task-writer](../../../benchmarks/EVALUATION.md#check-a-task-handoff) — Carry out the brief. Compare the records even when totals match.
- [Wrap-up](../../../benchmarks/EVALUATION.md#check-a-wrap-up) — Resume from the handoff. What can proceed, needs approval or is already done?

Simulate external actions, approvals and record changes. Stay within the authorized budget. A single replay cannot establish [general improvement](../../../benchmarks/EVALUATION.md#comparing-approaches).
