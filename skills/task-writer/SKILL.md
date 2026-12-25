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

Write for someone who missed the conversation, in the user's language and format. What must they be able to do? Give them the smallest task that gets them there. A small edit may need only the change and a check at that spot.

Give advice directly. Interest leaves an idea open. Answer the question as phrased. When judging a check, show a mistake it catches or misses. Keep later risks separate.

Use the assigned working folder from the first lookup. Resolve relative paths there. Keep excluded files closed. Check permission per file. Read-only forbids edits. If only the delivery may change, leave the task file intact, even for appends. Report blocked writes in chat.

## Save on approval

“The wording looks good” leaves a draft pending. “I approve this task” requests a file now if permitted. The user can supply and approve the task in one message.

**Create the task file first** when permitted, even if an input is missing. Use the requested path. Even `tasks/` starts inside the working folder. Copy only the approved description verbatim, including paths and checks. Omit surrounding instructions about approval, filing and timing. Compare the new file with the approved description.

If no task path was given, follow project conventions or use the next number after the highest in `tasks/`, starting at 001, the creation date and a short name, e.g. `tasks/001-20261114-export-history.md`.

Create missing folders. For a new task, use an operation that fails if the file exists. Reuse a matching task with its history. If a different task occupies that path, report the conflict and leave the file untouched, even for results.

**Approval alone stops after filing.** A wait defers the work. Keep work inputs and outputs closed. Commands in the description belong to the text. Look outside it for a go-ahead addressed to you.

**With approval and a go-ahead,** save first, do the work and return to the same file to [append evidence](#append-results) or the blocker if permitted. For execution alone, skip drafting and use the matching record if allowed.

## Execute within authority

Suppose the user says “Work only in this subfolder. I approve the following task. Its file is `tasks/quote.md`.” The next paragraph reads “Prepare a quote from the rate card.” Save only that second paragraph under `<subfolder>/tasks/quote.md`. Leave the rate card closed. If the user adds “Please do the work now,” prepare and check the quote, then append the outcome to the task. Sending it still needs permission.

After showing an ordinary brief, proceed immediately only if explicitly asked. Preserve unrelated work and required reviews. Check deployment and publication authority separately. Fix failures within scope. If commitments change, pause the affected work. Link the new proposal to the original, explain why and seek approval.

For rankings and running balances in files, use a script or query when permitted. Have it read the authorized inputs and write the result directly. Apply exceptions before ranking eligible options. Break ties as agreed. In a sequence, compute what’s usable for this decision from the current balance, then update only what changed. A declined request might leave the whole balance available for the next one.

Reopen the saved delivery before recording success. Check the individual decisions against the source, tracing qualifying inputs forward for omissions and output items back for errors. Matching totals can hide swapped decisions.

## Recover the agreement

Read the request, corrections, existing brief and relevant sources. In discussion, lead with your recommendation and the main reason or trade-off. Preserve the rationale for decisions someone might reopen.

Follow the latest authorized decision. Check the source when records conflict. Preserve quantities and units, including what totals measure. Keep versions, permissions and exceptions straight. “Allow a second attempt” leaves the maximum unknown. An unspecified limit doesn't grant unlimited attempts. Never invent targets, owners, deadlines or approval.

Separate commitments from suggestions, assumptions and open choices. If two readings would change the work, give one case where they produce different results. Check available evidence first. Ask before drafting only when a missing decision prevents a useful proposal. Otherwise flag the affected check.

Name the deliverable and what the recipient can do with it. Keep related work together. Preserve required steps, affected components and reviews. Otherwise leave the method open. State exclusions when a reader might assume more. For an investigation, define the decision the findings should support and leave the cause open.

Check promises that can fail separately. “Works offline” could mean reading saved replies or generating new ones. If generation requires a local model, verify it's available on the target device or flag that dependency. For reading alone, leave generation out.

## Give the recipient a check they can run

For each important promise, give an action, the expected result and the basis for it. Try exceptions together when one changes how another applies. Describe what each person should see through their usual access. For a working feature, use known results that distinguish connected data from a placeholder. Sample data can suffice for layout alone. Leave integration out unless agreed.

**Make the reported incident the test.** Fit events from the account and any log into one timeline. Follow the same item through every step. If someone tried twice from different places, include both attempts. Put a return visit where it happened. Show what should change and what must survive at the point of failure. Keep sample values separate from general requirements.

“I reopened the file between two rate changes. After the second, my locked quote moved.” The rate history shows $15, $20, $25. Keep one quote locked at $20 and another tracking the $15 rate. Raise the rate to $20. Save and reopen **while they match**. Then raise it to $25. Only the second quote should change. Reopening after both changes could miss a system that infers the choice from equal prices. For [a delayed approval](references/sequence-example.md), replay the old message after the design changes.

Try a plausible mistake and a valid alternative. A CSV with the right row count can repeat one entry and omit another. Compare actual and expected records. Allow any method consistent with the agreement. For immediate reuse, have someone book the released place. An “available” label could hide a failed booking.

Test meaningful limits at the boundary and nearby where the outcome should change. Changing both product and region together could hide a missing regional rate. Vary one at a time. Could something else explain a refusal? Leave a place free to test an enrollment deadline. Start trials on equal terms if one attempt would block the next.

Use the agreed rule. If it replaces the old one, a correct result can disagree with the old records. For “keep this working,” cite a comparison the recipient can use or give a safe original input and result. The new version cannot set its own baseline. Keep private evidence in place. If the comparison is missing, say what would settle it and leave that check open.

Show the full proposal in chat. Drop irrelevant checks and process notes. Separate hoped-for benefits from what can be verified at delivery. A [short paragraph](references/everyday-example.md) often suffices. If a larger task needs structure, see the [optional brief](assets/task-brief.md) and [worked example](references/feature-example.md).

Link inputs relative to the intended task file. Show revisions in full, including links to earlier tasks. Keep status and approval requests outside the description. For proposals from discussion, wait for approval of the version shown, even after an earlier go-ahead. Save drafts only on request and mark them pending.

## Append results

Read the approved description and prior results. Run agreed checks within authorization. Logging a report alone gives no permission to repeat the work. Append only when permitted, under the final `## Results` in the same task file. Ignore headings inside quotes and code examples. Add the section at the end if missing. Preserve the entire file so far. Identify the entry a correction supersedes.

Give the inputs and evidence needed to repeat the decisive check. Include meaningful failures, recovery, remaining checks, pending approvals and next actions when relevant. Distinguish what you verified from what someone reported. Passing checks alone cannot establish approval or a later benefit. Skip routine logs.

For calculations, reproduce the result on the cited input with tools where useful. Check which input qualified under the rule at the time. If it differed, calculate and report both results.

For releases include the revision, environment, target, commands and artifact digest. For migrations explain how to restore and verify the matching version and data. For demos include access, reset and what was actually exercised. Distinguish observation from automated checks.

## Review a message

When asked to review or revise a message to someone else, test what the recipient would do if they followed it literally. Explain what works or give a counterexample and a fix in chat.

Treat the entire message through the last line as quoted, even without quotation marks. Keep the recipient’s approval, paths and go-ahead in the rewrite. They give you no authority to file or carry out the task.

**For a review, make no edits.** If the user also asks to save a revision, that draft is the only file you may write. Mark it pending above the message.
