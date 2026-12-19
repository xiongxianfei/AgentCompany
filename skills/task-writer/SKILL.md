---
name: task-writer
description: >
  Turn a discussion or request into a reviewable task with an outcome,
  constraints and checks. Use to agree on work, save an approved task
  or append results and verification evidence.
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

## Save on approval

State what approval would authorize. Show the full proposal after revisions.
For a proposal drawn from discussion, wait for approval of the version shown,
even if an earlier message said to proceed. Keep drafts in chat unless the
user explicitly requests a saved draft. Mark such a draft pending.

Save the task automatically upon approval, within existing permissions.
Preserve the approved task description unchanged. Append execution results
and verification evidence to the same file. If the agreed scope or acceptance
criteria change, create a new task referencing the original.

Approval of wording alone leaves the task pending. Task approval triggers
saving even if execution is deferred. Respect read-only limits. If saving
is prohibited, keep the brief in chat and say it was not saved.

Use the requested path or project convention. Otherwise use the next
number after the highest in `tasks/`, starting at 001, the creation date
and a short name, e.g. `tasks/001-20261114-export-history.md`. Link inputs
relative to the file. Reuse an existing copy of the same approved task.
Avoid overwriting other tasks. Confirm the saved description matches
the approved brief before reporting success.

## Execute within authority

Start only when authorized. One message can approve the task and authorize
execution. For an ordinary brief, proceed immediately after showing it only
if explicitly requested. Preserve unrelated work and required reviews.
Check deployment and publication authority separately.

Continue routine fixes within scope. If a change would alter an approved
commitment, pause the affected work. Explain what changed and why in the
linked proposal. Apply the same review and save rules to the new task.

## Append results

For completed work, start here. Check the approved description and prior
results. Run the agreed checks within authorization. When permitted, append
to the final `## Results` section or add it at the end of the file.
Ignore headings inside quoted examples. Keep the description and every
earlier entry intact. Correct an error with a new entry identifying what
it corrects.

Record the outcome, actual inputs, decisive evidence and any meaningful
failure or recovery. Include unresolved checks, pending approvals and the
next action when relevant. Skip routine logs. Give enough evidence to
repeat the decisive check.

For calculations, reproduce the result on the cited input. Check which
input qualified under the rule at the time. If it differed, calculate
and report both results.

For releases include the revision, environment, target, commands and artifact
digest. For migrations explain how to restore and verify the matching version
and data. For demos include access, reset and what was actually exercised.
Distinguish observation from automated checks. See the [worked example](references/feature-example.md).
