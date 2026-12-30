# Capture

Use this to learn from a correction or success, apply a past lesson to a new decision or check whether it helped. A link, an example or two attempts are enough. For a status report, see [the handover guide](../wrap-up/guide.md).

## Try it

Copy the complete `skills/agent-company/` directory to your skills folder after checking for duplicates. Include this guide for storage and review procedures and both Python helpers in `references/capture/scripts/`. The short prompt works in chat without installation. Without the guide, leave any proposed record in chat. Start a fresh session and try this fictional example. By default the answer stays in chat. Installation alone grants no private access.

```text
$agent-company Our first report showed a 12% drop in orders. A reviewer noticed that the last day was incomplete. Comparing the same hours in both weeks showed a 2% drop. What should we carry forward?
```

**Example response to this fictional case**

### Check the reporting window before explaining a trend

When the latest day is still open, compare both weeks through the same local cutoff. In the two reports the estimated decline changed from 12% to 2%. The correction changed the comparison. It gives no evidence that orders recovered. If both periods are complete, keep the full comparison. Holidays could still affect demand.

## Optional proactive capture

With the skill installed and the optional instruction in your active `AGENTS.md`, say “Enable proactive capture for this conversation.” For repeated use, add “Proactive capture is enabled for this project” to the project's instructions. Remove that line or say “Stop proactive capture” to turn it off. With the short prompt alone, give it once and specify the scope for this chat. Activation depends on the model and can miss opportunities.

Finish the work first. For example, after fixing a ZIP that failed outside the source directory, the assistant might add “Test the extracted package on its own. The source tree hid a missing reference.” If that test already exists, check whether it ran on the delivered version. Skip the note if it adds nothing. Ask for just the result to skip commentary.

**Fictional example.** A team standardizes internal invoices. The assistant also removes an accessible customer copy. The user restores it. Before the next cleanup, compare what recipients receive before and after. If a customer requests a different format for one order, honor that request without changing the default. If the user later has to point out the lesson, count it as prompted even if saved.

## Reuse a lesson

You can authorize lookup independently of saving. For example, add “For this project, consult `~/.agent-company/captures/` when an earlier lesson could change a decision.” Remove this permission to stop proactive lookup. Keep the folder private. No index or extra log is required.

**Fictional transfer.** A school reports fewer absences this term. Search for “partial period” or “same cutoff” even if the original lesson involved orders. If the term is still open, compare equivalent school days and check whether the trend survives. If both terms are complete, keep the full periods. For a spelling edit, skip the search.

## Preview a cue index

If you know what to look for, search directly. Otherwise, with lookup permission, check the approved folder and any required mount. From the installed `agent-company/` folder, run the [optional helper](scripts/index.py) with Python 3.11+ and the actual absolute folder. For example, on Unix:

```sh
python3 -IB references/capture/scripts/index.py "$HOME/.agent-company/captures"
```

Each page shows up to 12 local previews in filename order. Nothing is saved. Add a phrase in quotes to search the filename stem and the full Recognition and Summary cues, ignoring case. For older notes the first line serves as the cue. Each excerpt shows up to 160 characters, moving to a match if needed. The helper skips notes it cannot decode as UTF-8 and warns once on standard error.

Several phrases match **any** of them. To narrow a broad search, replace it with a more specific phrase. If the same clue fits many notes, repeat the search with `--page 2` when prompted. Put options before `--` and phrases after it, especially if they start with a dash. Results can move if the folder changes. An empty preview leaves other wording, the body and any corrections unchecked. Stop when you can decide.

```sh
python3 -IB references/capture/scripts/index.py "$HOME/.agent-company/captures" --page 2 -- "same cutoff"
```

The assistant supplies translations and alternative explanations. For example, a question about empty buses with sold-out tickets might suggest “unused reservations” or “no-shows” in an English collection. Check whether passengers can still board before releasing seats. Ignore a superficially similar example when its condition fails. Treat previews as private data and check the full judgment and corrections.

## Saved note

For an authorized save, use the [chosen private location](#keep-it-or-contribute-it). Verify the folder and any required mount first. Skip missing or redirected storage. Create a new file exclusively. Use a lowercase English filename stem with hyphens as the stable YAML `id`. Include `title`, `created` (YYYY-MM-DD) and a non-sensitive `source`. Add `domain` and `concept` only when accurate. Keep the headings below. Include the event date in Evidence when known and different from creation. Credit any reminder. Label uncertain explanations. Leave Reuse Evidence empty for later authorized appends. Read back the note and verify its ID and correction links.

Only saved lessons use this structure. Here is the fictional report above as `compare-reporting-windows.md`. The source identifies the example safely. Omit uncertain labels and skip Transfer when it adds nothing.

```markdown
---
id: compare-reporting-windows
title: Compare equivalent reporting windows before explaining a decline
created: 2026-01-15
source: Fictional weekly sales review
domain: Statistics
concept: Comparability
---

## Summary
If a period is still open, compare equivalent elapsed intervals.

## Recognition
Orders look unusually low and the latest day is still in progress.

## Evidence
A reviewer spotted the partial day. Matching the hours changed the reported decline from 12% to 2%. This does not show that orders recovered.

## Reasoning
The shorter period gave customers less time to order. Comparing raw totals could trigger an unnecessary response to a sales drop. The correction changes the estimate and leaves the cause of the remaining gap open.

## Application
Check the local cutoffs. If they differ, recompute through the same elapsed hours before deciding whether the decline warrants action.

## Boundaries
Keep complete periods intact. Matching hours alone cannot correct for holidays or missing transactions.

## Transfer
Hypothetical: compare elapsed school days when a term is still open.

## Reuse Evidence
```

**A correction.** Suppose a later audit shows the current feed is two hours behind. Matching wall clocks still counts unequal intervals. Write a new note about checking the last complete data interval, with this extra field in its opening YAML block.

```yaml
revises:
  - compare-reporting-windows
```

Search the approved notes directly for the old ID. The preview skips the header, so it can miss this correction even if it finds the original note. Check exact list entries under `revises`, then follow any further corrections. If both feeds are current, the earlier advice still fits. Do not rename or migrate old notes. An older `attendance.md` without metadata can be referenced as `attendance`.

The Markdown files remain authoritative. Keep any future search index private and rebuildable, with reuse feedback separate from the judgment.

## Record reuse

Lookup and saving a new lesson grant no right to append. To opt in, add “After work, append only non-sensitive evidence of verified improvements or harm from reuse to the original notes in my authorized lesson folder using the installed capture helper.” Remove that permission to stop. Notes and feedback use English. Discuss them in the user's language.

After applying the [evidence test](guide.md#record-reuse-after-the-work), verify the approved folder and any required mount. Pass four separate arguments to [append.py](scripts/append.py).

1. The absolute path to the existing note in that folder.
2. A random task key of 12 to 32 lowercase hexadecimal digits. Use one key across lessons and retries for this task. Never use a session ID.
3. `Improved` or `Harmful`.
4. One non-sensitive English line of at most 500 characters comparing the earlier plan, change and verified effect. Omit names, paths, queries, transcripts and raw logs.

Example from the installed `agent-company/` folder, assuming the fictional note already exists in an authorized test folder:

```sh
python3 -IB references/capture/scripts/append.py "$HOME/example-notes/attendance.md" a013ec209d47 "Improved" "The draft compared unequal periods. Matching elapsed days corrected the reported decline from 12% to 2%."
```

Run with Python 3.11+ only after checking scope and privacy. If the helper or share is unavailable, skip the append. Inspect for partial entries before retrying. Never bypass a lock, rewrite a note or use a fallback log. Check the text for English and privacy before passing it in. The helper accepts only `Improved` and `Harmful`. The caller must verify the effect and privacy before writing. A shared directory lock serializes cooperating writers. The helper verifies the original bytes and new entry. It cannot judge sensitivity, guarantee recovery after a crash or protect against other editors. If a lock persists, stop and inspect before any manual recovery.

## What was worth learning?

These examples adapt project work. Details are illustrative. Pick the lesson that fits rather than filling out a form.

**When a passing check hides a failure.** Two sites can both write to the same folder name while disconnected. If both require one shared ledger, test what happens when the share disappears. In a disposable copy, an accepted local booking can reveal a second ledger. A system designed for offline work needs a reconciliation check instead.

What did recalling that lesson add? These examples illustrate the decision for real work. Never log a simulation. Skip unverified effects without a placeholder. Keep existing records unchanged.

| Earlier plan | After lookup | Supported conclusion |
| --- | --- | --- |
| Check online writes only | The added disconnect test exposed a local copy | Improved. Record the defect found only. |
| Already test the same outage | Same check and result | Skip. No observed change. |
| No record of the plan | Outage test passed | Skip. The test passed but added value is unknown. |
| Offline drafts are required | Blocking drafts interrupted work | Harmful if reuse caused the interruption. |

**A successful rollout.** Matching files on two machines tell us what was copied. Fresh sessions also showed one enabled skill at the expected path on each machine. In a separate test, copying just `SKILL.md` produced the same listing with three references missing. If the examples are part of the promise, open one from the installed folder and check the rest of the links. For source publication alone, verify the published revision. Neither check establishes teaching quality.

**A failed handoff.** A reviewer returned `**KEEP**` for a sound draft. The receiver recognized only `KEEP` and delivered the marker instead of the draft. Compare the reviewer's message with what the recipient saw before changing the review instructions. Replay both forms against the agreed interface. If the reviewer instead requested the wrong correction, changing the receiver would leave that judgment error intact.

**A late correction.** A buyer requested five new seats for eight people because three existing seats appeared available. The buyer later learned that two were reserved and the third was reusable. Update the request to seven. If the reservations were visible before the first request, check reservations when counting usable seats. If they were made later, recheck availability before committing funds. The same revised total can teach different lessons.

**Several changes at once.** A new prompt, a stronger model and better source data accompanied a better report. Keep the improved report as an example. The prompt's contribution remains a candidate. Compare both prompts on the same input and model before crediting the wording alone.

## Keep it or contribute it

Turning on recognition only allows suggestions in chat. To keep a private [structured note](#saved-note), ask “Save this lesson locally.” The default is `~/.agent-company/captures/<id>.md` on the machine running the skill. You can specify another private location. For standing permission, specify the scope and location, for example “For this project, save new, non-sensitive packaging lessons locally in the default folder. Do not edit existing notes.” Use “Stop automatic saving” to suspend it. Remove standing permission from your active instructions to disable it across sessions. No background scanner runs.

## Saving a judgment from reflection

Check original evidence, a second setting and a counterexample. Keep single-event claims local. Compare the cue, action and boundary with prior notes, including reflections. A paraphrase or new setting alone adds no evidence. Write one note for one decision. Keep the example, reason, check and limit together so the next reader can act without reading a transcript. A missed case and a new insight share the same format and folder.

**Fictional example: Check which requests never reach the queue**

A service team reviewed only submitted requests. In a separate usability test, a required field prevented one person from submitting. To investigate missed requests, compare a sample of attempts with queue entries. Verify why an entry is absent before calling it a failure. One blocked attempt does not establish a failure rate. To assess the wording of recorded requests alone, the queue is sufficient.

If this check is already covered, skip it. Changing the setting to a different queue is not a new lesson. A review that finds no new decision creates nothing.

## Weekly review

For Windows and WSL, point both environments at one private folder outside Git. With permission, create a temporary file from each side and check its exact contents from the other. Two writable directories with similar names can still be separate. If the share is offline, skip saving there.

To review manually or with a local scheduled task, use this request with your approved folder.

> Use the capture guide in $agent-company. First sample up to three consequential corrections from this chat or explicitly authorized records since the last successful review (the past week on the first run). Do not scan other chats. Check earlier cues, reminders and possible misses even if no notes were saved. Missing records leave coverage unknown.
>
> Check new notes, related corrections in both directions and dated reuse entries on older notes. Allow a small overlap for clock skew. Count each task key once across notes and keep each judgment's result separate. Compare the earlier plan with what reuse changed and the observed result. Report only verified improvements and harm in real work. Preserve historical entries without treating their labels as proof. A quiet log cannot establish a usage or success rate.
>
> Offer one decision to practice and, only for a real gap, a small improvement with contrasting checks. Report only unless review saving is explicitly enabled. Never append feedback, edit prior records or publish during review.

To opt in, add this to the review request or standing instructions:

> During reviews, you may create at most one new non-sensitive English note in my approved private folder for a missed lesson or a distinct transferable judgment grounded in original evidence. Check prior coverage and a counterexample first. Use the saved-note format and link any corrected judgment through `revises`. Skip uncertain cases and never save the review itself.

This permission is independent of ordinary capture. An explicit read-only request always prevents writes.

Schedule once on a machine with access to the folder. Installing the skill alone does not schedule reviews. If the same event appears twice, count it once. A missing folder needs attention. An empty week needs no proposal.

## Contribute

For a requested issue preview, give a title, a labeled fictional example, the smallest proposed change to a specific skill, prompt or test and how to check it. Credit public sources. Omit identifiers, private links and logs. Withhold a preview that would still reveal sensitive information. Posting requires separate approval of the content and destination.

To propose an improvement, ask “Draft an AgentCompany issue using a fictional example.” Review the exact text before deciding whether to share it through [GitHub Issues](https://github.com/xiongxianfei/AgentCompany/issues). Saving locally does not authorize posting. Keep sensitive reports out of public issues.

**Example issue draft — Check partial periods in trend comparisons**

In a fictional shop, comparing a partial week with a complete week exaggerates a decline in orders. Consider a worked example in `think` showing when to compare matching hours. Test it on two reports. Flag the incomplete period in the first and accept the matching periods in the second without asking for more data.

## Why try it?

[Cognitive task analysis](https://pubmed.ncbi.nlm.nih.gov/9819582/) helps locate the difficult choice and the cues available to the person making it. [NASA’s lessons learned system](https://www.nasa.gov/nasa-lessons-learned/) connects an event with recommendations for future work. Here the event and the reason to act can fit in one short note.

[Claudeception](https://github.com/blader/Claudeception) looks for discoveries that could help on a later task. [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin/blob/main/docs/guides/ce-compound.md) considers whether a test, rule or written lesson would prevent a repeat. Here a useful observation can remain a candidate while the cause is uncertain.

**External example** — A project catches inconsistent totals with a test. Credit its example and consider the same check where the inputs and arithmetic are known. A passing sum cannot establish that the team selected the right contract.

**Already covered** — An internal review email became clearer after the writer stopped asking the reviewer to approve funding. Check the existing “Review or approval?” lesson in `think`. A clearer draft alone gives no evidence that funding was approved.

**Skip capture** — A routine spelling correction needs no new practice. An impressive example from a team with live data may also be irrelevant to a team that only receives weekly exports.

## What remains open

Study 112 compared native Codex, an earlier version of this skill and the skill with an extra rule about cause and effect. On three fictional cases run twice, the extra rule gained half a point out of 24 on Sol High and none on Astra High. One disputed judgment accounted for the Sol difference. The study assessed the lesson at the time of writing.

Study 112 did not test this revision, the short prompt or later reuse. Try the lesson on unfamiliar work where it fits and where it should be ignored. Track repeated errors, inappropriate reuse, human attention, cost and latency.
