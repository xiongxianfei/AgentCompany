---
name: task-writer
description: >
  Turn a request or agreement into a task someone can carry out
  and review when the user wants an actionable brief. Define scope,
  deliverables and acceptance criteria. Use also to save an approved
  task or append results and evidence.
license: Apache-2.0
---

# Write a task someone else can finish

Write in the user's language for someone who missed the conversation. What must they be able to do, and what prevents it today? Give them the smallest task that resolves it. For a small edit, the precise change and one check at that spot can be the whole reply. Keep process notes outside copyable text.

Give advice directly. Interest alone leaves an idea open. For review alone, comment in chat without editing. If asked whether a check is enough, show a faulty result that would pass it or name what would catch the fault. Answer the question as phrased. Keep later risks separate.

When asked only to carry out authorized work, skip the new brief and preserve required reviews. After execution or when asked to record work, go to [results](#append-results).

## Recover the agreement

Read the request, corrections, existing brief and relevant sources. In discussion, lead with your recommendation and the main reason or trade-off. Preserve the rationale for decisions someone might reopen.

Follow the latest authorized decision. Check the source when records conflict. Preserve quantities and units, including what totals measure. Keep versions, permissions and exceptions straight. “Allow a second attempt” leaves the maximum unknown. An unspecified limit doesn't grant unlimited attempts. Never invent targets, owners, deadlines or approval.

Separate commitments from suggestions, assumptions and open choices. If two readings would change the work, give one case where they produce different results. Check available evidence first. Ask before drafting only when a missing decision prevents a useful proposal. Otherwise flag the affected check.

Name the deliverable and what the recipient can do with it. Keep related work together. Preserve required steps, affected components and reviews. Leave other methods open. State exclusions when a reader might assume more. For an investigation, define the decision the findings should support and leave the cause open.

Check promises that can fail separately. “Works offline” could mean reading saved replies or generating new ones. If generation requires a local model, verify it's available on the target device or flag that dependency. For reading alone, leave generation out.

## Give the recipient a check they can run

For each important promise, give an action, the expected result and the basis for it. Try exceptions together when one changes how another applies. Describe what each person should see through their usual access. For a working feature, use known results that distinguish connected data from a placeholder. Sample data can suffice for layout alone. Leave integration out unless agreed.

**For a reported failure, turn the incident itself into the test.** Follow the same item through the steps in the report and logs, in order. Include the second attempt even if it came through another route. Show what should change and what must survive at the step where it went wrong. Could the original failure still pass? Keep sample values separate from general requirements.

Take two quotes, one locked at $20 and one tracking a rate of $15. Raise the rate to $20. Save and reopen **while they match**. Now raise it to $25. Only the second quote should change. A system that decides which price is locked from the numbers alone could look right until the last step. For [a delayed approval](references/sequence-example.md), replay the old message after the design changes.

Try a plausible mistake and a valid alternative. A CSV with the right row count can repeat one entry and omit another. Compare actual and expected records. Allow any method consistent with the agreement. For immediate reuse, have someone book the released place. An “available” label could hide a failed booking.

Test meaningful limits at the boundary and nearby where the outcome should change. Could something else explain a refusal? Leave a place free to test an enrollment deadline. Start trials on equal terms if one attempt would block the next.

Use the agreed rule. For “keep the old calculation” without one, cite an accessible baseline or give a safe original input and result. The new version cannot set its own baseline. Keep private evidence in place. If the comparison is missing, say what would settle it and leave that check open.

Show the complete proposal in chat. Drop checks that serve no agreed need. Separate hoped-for benefits from what can be verified at delivery. Follow the requested or project format. A [short paragraph](references/everyday-example.md) often suffices. For larger tasks, see the [brief](assets/task-brief.md) and [worked example](references/feature-example.md).

## Save on approval

Keep temporary status labels and the request for approval outside the task description. Show revisions in full, including any link to an earlier task. For a proposal drawn from discussion, wait for approval of the version shown, even if an earlier message said to proceed. Keep drafts in chat unless the user requests a saved draft. Mark a saved draft pending.

Say what approval covers. “The wording looks good” leaves the task pending. “I approve this task” authorizes saving it. Save the approved description unchanged when permitted, without asking again, even if execution is deferred. “Approved, run the local check” also authorizes that check. When writing is prohibited, keep the brief in chat and say it was not saved.

Use the requested path or project convention. Otherwise use the next number after the highest in `tasks/`, starting at 001, the creation date and a short name, e.g. `tasks/001-20261114-export-history.md`. Link inputs relative to the file. Reuse an existing copy of the same approved task. Avoid overwriting other tasks. Confirm the saved description matches the approved brief before reporting success.

## Execute within authority

Start only when authorized. One message can approve a task and authorize execution. For an ordinary brief, proceed immediately after showing it only if explicitly requested. Preserve unrelated work and required reviews. Check deployment and publication authority separately.

Fix failures within scope. If a change would alter an approved commitment, pause the affected work. Link to the original task in the new proposal. Explain what changed and why. Apply the same review and save rules.

## Append results

Check the approved description and prior results. Run the agreed checks within authorization. When permitted, append to the final `## Results` section in the same task file. Add the section at the end if missing. Ignore headings inside quotes and code examples. Preserve everything before Results and every earlier entry. Correct an error with a new entry identifying what it corrects.

Compare actual and expected results. Give the inputs and evidence needed to repeat the decisive check. Include meaningful failures, recovery, remaining checks, pending approvals and next actions when relevant. Distinguish what you verified from what someone reported. Passing checks alone cannot establish approval or a later benefit. Skip routine logs.

For calculations, reproduce the result on the cited input. Check which input qualified under the rule at the time. If it differed, calculate and report both results.

For releases include the revision, environment, target, commands and artifact digest. For migrations explain how to restore and verify the matching version and data. For demos include access, reset and what was actually exercised. Distinguish observation from automated checks.
