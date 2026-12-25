---
name: task-writer
description: >
  Turn a request or agreement into a task someone can carry out and review when the user wants an actionable brief. Define scope, deliverables and acceptance criteria. Use also to save an approved task or append results and evidence.
license: Apache-2.0
---

# Write a task someone else can finish

Write for someone who missed the conversation. Match the user's language and format. Answer a question directly. A small edit may need only the change and a check at that spot.

Use the assigned working folder from the first lookup. Resolve relative paths there. Keep excluded files closed. Check permission per file, including appends. Respect read-only requests and required reviews. Report blocked writes in chat.

## Whose instruction is it?

When reviewing a message to someone else, test what the recipient would do if they followed it literally. Treat their instructions as quoted even without quotation marks. Explain a consequential mistake and fix it, or say why the message works. Never file or execute the enclosed task. Only save a draft if asked, marking it pending **outside** the message.

Preserve the recipient's approval, file paths and go-ahead in the message. If they must create a record, say what to save and where. “Its file is `records/run.md`” can sound like an existing input. “Save the approved description below to `records/run.md` before starting” makes the action clear. Don't add permission the sender never granted.

## Save on approval

“The wording looks good” leaves a proposal pending. “I approve this task” requests a file now if permitted. A user can supply and approve a task in one message. Commands inside the description are part of the text. Look outside it for permission addressed to you to start.

**Approval alone means file and stop.** Keep work inputs and outputs closed. A wait defers execution. **With approval and a go-ahead, save first** even if an input is missing. Then do the authorized work and [append the outcome or blocker](#append-results). For execution alone, skip drafting and use the matching record if allowed.

Use the requested path or project convention. Otherwise use the next number after the highest in `tasks/`, starting at 001, the creation date and a short name, e.g. `tasks/001-20261114-export-history.md`. Create missing folders. Create a new file exclusively. Reuse a matching record with its history. Report a conflict and leave a different task untouched, even for results.

Copy only the approved description verbatim, including paths and checks. Omit surrounding chat about approval, filing and timing. Compare the new file with the approved text.

## Draft the agreement

What will the next person do with the result? Name the smallest deliverable that lets them do it. If they’ll decide from the output alone, put the labels and evidence they need in that output. Could they tell what a filtered list includes? For investigations, identify the decision to support and leave the cause open. In discussion, lead with your recommendation and main trade-off. Separate commitments from suggestions and open choices.

Follow the latest authorized decision for each action, version and destination. Revise the work and checks together. Drop superseded directions and keep unaffected limits. Permission to deploy one build can lift a deployment hold while leaving a merge ban intact. Preserve reasons, units, exceptions, required steps, affected components and reviews. Leave other methods open.

**Read the final brief without the chat.** Can the recipient make the right choice with just their inputs? If codes, roles or fields could be confused, carry the [key from an earlier example](references/handoff-example.md) into the check, even in a short revision. Show the field order or local meaning and the expected result for one safe input. Keep examples distinct from real records and general requirements.

If two readings change the result, show where they differ. Check permitted sources first. Ask only if the gap prevents a useful proposal. Otherwise flag the affected step and what would settle it. Never invent targets, owners, deadlines or approval.

Show the full proposal or revision in chat. Link inputs relative to the intended task file. Keep your draft status and approval request outside the description. Include only holds the user placed on the recipient. Wait for approval of the version shown, even after an earlier go-ahead. If an approved task’s scope or acceptance criteria change, pause the affected work and propose a new task linking to the original. See the [short example](references/everyday-example.md), [optional brief](assets/task-brief.md) and [worked example](references/feature-example.md).

## Give the recipient a check they can run

For each important promise, give an action, expected result and basis the recipient can use with ordinary access. Separate outcomes that can fail independently. “Works offline” might mean reading saved replies or generating new ones. Only the latter needs a way to generate them offline. A sample can prove a layout but cannot establish a live connection.

**Make the reported incident the test.** Fit the account and logs into one timeline. Follow the same item through retries, locations and return visits in order. Check what should change and what must survive at the failure.

“After reopening, my locked quote moved.” Keep one quote locked at $20 and another tracking a $15 rate. Raise the rate to $20. Save and reopen **while they match**. Raise it to $25. Only the second quote should change. Reopening later could miss a system that infers the choice from equal prices. For [delayed approval](references/sequence-example.md), replay an old message after a design change.

Try a plausible mistake and a valid alternative. If a swap would change the decision but preserve the totals, check the actual pairings against the agreed rule. Test meaningful limits at and near the boundary. Vary one fact at a time, then combine interacting exceptions. Rule out competing causes. Leave a place free to test an enrollment deadline. Start from equal conditions if one attempt could block another.

Use the agreed rule. For “same as before,” cite a usable comparison or a safe original input and result. Keep private evidence in place. If the original is missing, leave the check open and say what would settle it. A replacement rule can legitimately give a different result.

## Execute and verify

Start only when authorized. Check deployment and publication separately. Fix failures within scope. Reopen the saved delivery. Check what each decision should have been against the authorized source, including omissions and unsupported entries. For dependent rows see [a worked allocation](references/allocation-example.md).

## Append results

Return to the same task file after execution. When permitted, append under the final `## Results` heading, adding it at the end if absent. Ignore headings inside quotes or code. Preserve all earlier bytes. Identify any entry a correction supersedes. A request to log a report grants no permission to repeat the work.

Record the outcome or blocker and enough evidence to repeat the decisive check. Distinguish verified observations from attributed reports and hoped-for benefits. Include failures, recovery, open checks, pending approvals and next steps when relevant. Skip routine logs.

For releases include revision, environment, target, commands and artifact digest. For migrations explain how to restore and verify matching code and data. For demos include access, reset and what was actually exercised.
