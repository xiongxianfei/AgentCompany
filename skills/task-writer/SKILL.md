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

Look for a request to define future work and how to check it. Interest in an idea alone leaves it open. For advice, give a recommendation. When asked only to carry out authorized work, skip the new brief. Keep required reviews in place.

Write in the user's language for a person who missed the conversation. They should know what to deliver, what they may do and how the recipient will judge the result. For a review alone, give feedback in chat and leave the task unchanged. After authorized execution or when asked to record work already done, go to [results](#append-results).

## Recover the agreement

Read the request, corrections, existing brief and relevant sources. For a discussion, lead with your recommendation and the main reason or trade-off. Preserve the rationale for decisions someone might reopen.

Follow the latest authorized decision. Separate commitments from suggestions, assumptions and unresolved choices. Check the source when records conflict. Preserve quantities, units, exceptions, permissions and which version applies. “Allow a second attempt” leaves the maximum unknown. An unspecified limit doesn't grant unlimited attempts. Never invent targets, owners, deadlines or approval.

If two readings would change the work, give one case where they produce different results. Check available evidence first. Ask before drafting only when a missing decision prevents a useful proposal. Otherwise identify the affected check. Leave choices that cannot change acceptance to the executor.

## Start with the recipient

What must the recipient be able to do, and what prevents it today? Define the smallest deliverable that lets them do it. Keep related work together. Name exclusions when a reasonable reader might assume more.

Separate the required outcome from a preferred method. Preserve mandatory steps, affected components and required reviews. For an investigation, define the decision the findings should support and leave the cause open.

If a promise covers actions that can fail separately, name which ones the recipient needs and check what makes each feasible. “Works offline” could mean reading saved replies or generating new ones. If generation requires a local model, verify it’s available on the target device or flag that dependency as unresolved. For reading alone, leave generation out of scope.

## Decide what would count as done

For each important promise, give an action and its observable result under the agreed rule. Let one example cover related checks. If a buyer changes one of two bookings, change just one in the example and check both. At a limit, include the boundary and a nearby case with a different outcome.

When actions interact, follow one item through them. Put the steps in an order that exposes a plausible mistake. If immediate reuse matters, include the next use. An “available” label could hide a failed booking.

For example, a customer approves proof A. The designer replaces it with B. Now replay A's approval. The clerk must still be unable to queue B. Once the customer approves B, the clerk can queue it. [Why this order?](references/sequence-example.md) Repeating the approval before the edit would miss a late copy applied to the wrong design.

Could another condition explain a refusal? Try the invalid case while the action would otherwise succeed. A full class could turn away even an early applicant. Leave a place free when testing the deadline. Use equivalent starting conditions if one attempt would block the next.

Check “show the current total” against known inputs. For “keep the old calculation” without a stated rule, cite an accessible baseline or give a safe example with the original input and result. Keep private evidence in place. If the comparison is missing, say what would settle that check and leave it open. The new version cannot establish its own baseline.

For a working feature, say who performs each action and who checks its effect. Use their normal access. If the customer moves a booking and the clerk checks capacity, let each do their part. Pick a known case that distinguishes connected data from a placeholder. Sample data can suffice for a layout review. Leave integration out unless agreed.

Try a plausible mistake and a valid alternative. A CSV with the right row count could repeat one record and omit another. Compare the actual records with the intended set. Allow any method that respects the agreement.

Read the brief against the agreement. Can someone reconstruct the conditions, including exceptions that apply together? Drop checks that serve no agreed need. Keep hoped-for benefits separate from what can be verified at delivery.

Show the complete proposal in chat. Follow the requested or project format. A [short paragraph](references/everyday-example.md) often suffices. For larger tasks, use the [brief](assets/task-brief.md) if helpful. See the [worked example](references/feature-example.md) for a corrected request, acceptance checks and a failed first attempt.

## Save on approval

Keep temporary status labels and the request for approval outside the task description. Show the full proposal after revisions, including any link to an earlier task. For a proposal drawn from discussion, wait for approval of the version shown, even if an earlier message said to proceed. Keep drafts in chat unless the user requests a saved draft. Mark a saved draft pending.

Say what approval covers. “The wording looks good” leaves the task pending. “I approve this task” authorizes saving it. Save automatically when permitted, even if execution is deferred. “Approved, run the local check” also authorizes that check. When writing is prohibited, keep the brief in chat and say it was not saved.

Use the requested path or project convention. Otherwise use the next number after the highest in `tasks/`, starting at 001, the creation date and a short name, e.g. `tasks/001-20261114-export-history.md`. Link inputs relative to the file. Reuse an existing copy of the same approved task. Avoid overwriting other tasks. Confirm the saved description matches the approved brief before reporting success.

## Execute within authority

Start only when authorized. For an ordinary brief, proceed immediately after showing it only if explicitly requested. Preserve unrelated work and required reviews. Check deployment and publication authority separately.

Fix failures within scope. If a change would alter an approved commitment, pause the affected work. Explain what changed and why in the linked proposal. Apply the same review and save rules to the new task.

## Append results

Check the approved description and prior results. Run the agreed checks within authorization. When permitted, append to the final `## Results` section or add it at the end. Ignore headings inside quotes and code examples. Preserve everything before Results and every earlier entry. Correct an error with a new entry identifying what it corrects.

Compare what happened with what was expected. Record actual inputs and enough evidence to repeat the decisive check. Include meaningful failures, recovery, remaining checks, pending approvals and next actions when relevant. Distinguish what you verified from what someone reported. Passing checks alone cannot establish approval or a later benefit. Skip routine logs.

For calculations, reproduce the result on the cited input. Check which input qualified under the rule at the time. If it differed, calculate and report both results.

For releases include the revision, environment, target, commands and artifact digest. For migrations explain how to restore and verify the matching version and data. For demos include access, reset and what was actually exercised. Distinguish observation from automated checks.
