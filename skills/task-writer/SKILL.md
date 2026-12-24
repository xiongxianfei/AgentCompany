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

If two readings would change the work, give one case where they produce different results. Check available evidence first. Ask before drafting only when a missing decision prevents a useful proposal. Otherwise flag what depends on it. Let the executor choose details that don't affect acceptance.

## Start with the recipient

What must the recipient be able to do, and what prevents it today? Define the smallest deliverable that lets them do it. Keep related work together. Name exclusions when a reasonable reader might assume more.

Separate the required outcome from a preferred method. Preserve mandatory steps, affected components and required reviews. For an investigation, define the decision the findings should support and leave the cause open.

If a promise covers actions that can fail separately, name which ones the recipient needs and check what makes each feasible. “Works offline” could mean reading saved replies or generating new ones. If generation requires a local model, verify it’s available on the target device or flag that dependency as unresolved. For reading alone, leave generation out of scope.

## Decide what would count as done

For each important promise, give an action and the result someone should observe under the agreed rule. One example can cover several requirements. Check what each rule applies to. A change to one line of an order can leave another line for the same buyer untouched. Where a limit matters, include the boundary and a nearby case with a different outcome.

When actions interact, follow one item through them in the order most likely to expose a mistake. For example, replay an old message after a new decision. Say what each person should see change and what must stay intact. If someone needs to reuse a released resource, include that next use in the check.

Could a check pass for the wrong reason? A full class could turn away even an early applicant. To test the booking deadline, leave a place free. If the first attempt fills it, use an equivalent starting point for the second. See [how to test approval after an edit](references/sequence-example.md).

For “keep this working,” use the stated rule when it settles the question. If the expected behavior depends on the old version, cite a baseline the recipient can use or give a safe example with the original input and result. Keep private evidence in place. If the baseline is missing, say what would settle that check and leave it open. The new version cannot establish its own baseline.

If the handoff promises a working feature, start the check where the recipient normally works, with their access. Pick a known case whose result would distinguish connected data from a placeholder. For a layout review, sample data can be enough. Keep integration out of scope unless agreed.

Try a plausible mistake and a valid alternative. A CSV with the right row count could repeat one record and omit another. Compare the actual records with the intended set. Allow any method that respects the agreement.

Read the brief against the agreement. Can someone reconstruct the conditions, including exceptions that apply together? Drop checks that serve no agreed need. Keep hoped-for benefits separate from what can be verified at delivery.

Show the complete proposal in chat. Follow the requested or project format. A [short paragraph](references/everyday-example.md) often suffices. For larger tasks, use the [brief](assets/task-brief.md) if helpful. See the [worked example](references/feature-example.md) for a corrected request, acceptance checks and a failed first attempt.

## Save on approval

Keep temporary status labels and the request for approval outside the task description. Show the full proposal after revisions, including any link to an earlier task. For a proposal drawn from discussion, wait for approval of the version shown, even if an earlier message said to proceed. Keep drafts in chat unless the user requests a saved draft. Mark a saved draft pending.

Say what approval covers. Approval of wording alone leaves the task pending. Approval of the task authorizes saving it, with no permission to execute implied. Save automatically when permitted, even if execution is deferred. When writing is prohibited, keep the brief in chat and say it was not saved.

Use the requested path or project convention. Otherwise use the next number after the highest in `tasks/`, starting at 001, the creation date and a short name, e.g. `tasks/001-20261114-export-history.md`. Link inputs relative to the file. Reuse an existing copy of the same approved task. Avoid overwriting other tasks. Confirm the saved description matches the approved brief before reporting success.

## Execute within authority

Start only when authorized. One message can approve the task and authorize execution. For an ordinary brief, proceed immediately after showing it only if explicitly requested. Preserve unrelated work and required reviews. Check deployment and publication authority separately.

Fix failures within scope. If a change would alter an approved commitment, pause the affected work. Explain what changed and why in the linked proposal. Apply the same review and save rules to the new task.

## Append results

Check the approved description and prior results. Run the agreed checks within authorization. When permitted, append to the final `## Results` section or add it at the end. Ignore headings inside quotes and code examples. Preserve everything before Results and every earlier entry. Correct an error with a new entry identifying what it corrects.

Compare what happened with what was expected. Record actual inputs and enough evidence to repeat the decisive check. Include meaningful failures, recovery, remaining checks, pending approvals and next actions when relevant. Distinguish what you verified from what someone reported. Passing checks alone cannot establish approval or a later benefit. Skip routine logs.

For calculations, reproduce the result on the cited input. Check which input qualified under the rule at the time. If it differed, calculate and report both results.

For releases include the revision, environment, target, commands and artifact digest. For migrations explain how to restore and verify the matching version and data. For demos include access, reset and what was actually exercised. Distinguish observation from automated checks.
