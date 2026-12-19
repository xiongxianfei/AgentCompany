---
name: task-writer
description: >
  Turn a discussion or request into a reviewable task with an outcome,
  constraints and checks. Use to agree on next steps before execution or
  update a task with its verified result.
license: Apache-2.0
---

# Task writer

Write in the user's language for someone who missed the discussion. Include
what could change approval, execution or acceptance. Keep related work together.

## Agree on the work

Read the request, corrections, existing brief and relevant sources. For a
discussion, first summarize the decision you recommend and the main reason
or trade-off. Separate agreements from suggestions, superseded choices and
open questions. Preserve the reasons behind decisions someone might reopen.
Ask first only if a missing decision prevents a useful draft.
If an ambiguity matters, illustrate it with one case where the results differ.

Distinguish a required outcome from an assumed implementation. Check
available evidence for technical claims that would change feasibility.
If unresolved, name the smallest check and which choice depends on it.
For example, “works offline” may be required while “the model is already
installed” needs verification. Keep implementation options open.

Present the complete brief in chat. Follow the requested or project format.
A [short paragraph](references/everyday-example.md) can cover a simple task.
For larger tasks use the [brief](assets/task-brief.md).

- **Motivation** — what should change, why and for whom.
- **Inputs** — agreed decisions, starting evidence, constraints and open
  choices. Preserve quantities, units, exceptions, permissions and limits.
  Identify the relevant version or how to choose a changing input.
- **Output** — the deliverable and what the recipient must be able to do.
- **Approach** — required steps and affected components. Label preferences
  as optional. Leave the diagnosis open when investigating a problem.
- **Verification** — observable acceptance checks and expected results.
  Where a limit changes the outcome, check both sides of it.

Could someone follow this exactly and deliver the wrong thing? Could it
exclude a valid solution? Fix the ambiguity. Never invent approvals, owners,
deadlines or completed checks.

## Review before acting

State what approval would authorize and what remains separate. Show the full
revised brief after changes. Save a draft only on request and mark execution
pending. For a discussion turned into a proposal, wait for approval of the
proposal shown, even if an earlier message said to proceed. For an ordinary
brief, proceed immediately after showing it only when explicitly requested.

Approval of wording alone does not authorize execution. Once authorized
to execute, save the reviewed brief and confirm it exists before starting. Respect read-only and other limits. Use the requested
path or project convention. Otherwise use the next available number after
the highest in the project's tasks directory, starting at 001, the creation
date and a short name, e.g. `tasks/001-20261114-export-history.md`. Recheck
before creating. Update an existing brief in place. Link inputs relative to
the saved file.

Implement the approved scope consistently and preserve unrelated work.
Keep publication, deployment and required reviews within their own authority.
If evidence invalidates the approved approach or changes acceptance, pause
affected work, explain why and submit the revised brief for approval. Continue
routine fixes within scope.

## Record the result

For completed work start here. Run the agreed checks within authorization.
Record the actual inputs, results, deviations, pending checks and next
action in the same brief when permitted. If criteria changed, preserve
the original expectation, the approved change and why it mattered.
Give enough evidence to repeat the decisive check.

For calculations, reproduce the result on the cited input. Check which
input qualified under the rule at the time. If it differed, calculate
and report both results.

For releases include the revision, environment, target, commands and artifact
digest. For migrations explain how to restore and verify the matching version
and data. For demos include access, reset and what was actually exercised.
Distinguish observation from automated checks. See the [worked example](references/feature-example.md).
