# How to evaluate a change

What would change your recommendation? Choose an observable benefit and a success to preserve before seeing results. Focus on likely or costly mistakes. For a small correction try the [prompt’s example and check](../PROMPTS.md), one condition that should change the answer and a routine request. See [Capture](../PROMPTS.md#capture) and [Expand My Horizons](../lab/expand-my-horizons/README.md#try-it).

| Principle | What to check | What the evidence supports |
|---|---|---|
| Better results | Can the recipient take the right action? Check facts, constraints, permissions and the delivered work. | Score the first attempt and the final result separately. Record failures and corrections. |
| Personal growth | Can the user later spot the decisive difference on an unfamiliar task without help? | Compare real users’ starting ability and later performance using the same criteria. Label simulations as proxies. A good answer alone cannot establish learning. |
| Better life | How much attention, interruption and rework did the task require? Could the user skip coaching and keep control of the decision? | Measure active time separately from waiting. Report avoidable questions and remaining work. Claims about quality of life require evidence from people over time. |

For example, ask for a funding request for eight people who each lack a seat. Three reusable seats reduce the request to five. Reserve two of those seats and it rises to seven. If one person already has a separate seat, it drops to six. For an approved one-sentence request, check that the assistant returns just the sentence. To test independent judgment later, see whether the user spots reservations when allocating a different resource, such as workshop places.

## Reproduce a reported defect

Use the same supported workflow, inputs and success criteria on both revisions. Run the proposed regression test on the unchanged base too. Confirm the installed or invoked revision and inspect what the user actually gets. Keep a working case as a control.

- [#49](https://github.com/xiongxianfei/AgentCompany/pull/49) put an unreadable note before a valid match. The preview command stopped before reaching the match. After the fix it returned the match and warned that the preview was incomplete. An early exit with the same warning would still lose the match. Workers had already recovered by searching another way. Credit the preview fix and leave better decisions and time savings unproven.
- In [#50](https://github.com/xiongxianfei/AgentCompany/pull/50), only a direct parser call with raw Windows line endings reproduced the failure. The file reader already converted them before calling the parser. The proposed regression test and the actual command succeeded on both revisions. A direct call would establish a separate defect only if that interface promised to accept raw input.

A credible risk can justify a precaution. Try a supported input that exposes it. A failure on disposable data establishes what can go wrong in that setting. Its frequency in real use remains unknown.

## Challenge the check

[Assessment practice](https://pmc.ncbi.nlm.nih.gov/articles/PMC5806296/) asks which decision the evidence supports. A service desk wants to answer more callers by closing time with the same staffing. One adviser suggests a callback window. Another suggests moving a trained colleague to the desk during the rush. Judge each option’s feasibility, trade-offs and fit to the brief. Either could work if coverage elsewhere holds. Rule out outgoing calls and only the second fits.

Would a shorter average wait prove success? A caller who leaves the queue for a callback could still be waiting at close. Check the final result for every eligible caller, including missed callbacks. If the user asked only for ideas, judging the proposals is enough.

When judging real work from feedback, include accepted work as well as returns. A desk can close a ticket before calling back. A caller can get an answer only because a colleague noticed the omission. The ticket status, the caller's outcome and the extra work support different claims. If you only have the ticket, report what it shows and leave the rest open.

Give a substitute operator the handover and usual queue. A reviewer judging the shift needs the service agreement and call records too. Suppose a caller explicitly chose tomorrow and the agreement allows that. Two reviewers missing the exception might agree on the same false alarm. Check disputed or surprising verdicts against the governing evidence, even when reviewers agree.

Use a known failure or [plant a fault](https://testing.googleblog.com/2021/04/mutation-testing.html) that matters to the user. Hide which copy changed. The check should reject the fault for the right reason, accept valid alternatives and pass after correction. If it misjudges either, keep the original verdicts and apply revised criteria to both versions. A planted error cannot establish frequency.

When changing [verify](../.agents/skills/verify/SKILL.md), give fresh maintainers identical work with each version. Keep expected decisions separate. Inspect what they tested and what they would accept, reject or investigate. Look for missed defects, false alarms and unnecessary work. If a repair is authorized, try the result independently. Detecting the missed callback and getting the caller an answer are separate outcomes.

## Check the entry point

Test the [installed skill](../skills/agent-company/SKILL.md) from the user's working directory. In fresh sessions compare the same request without AgentCompany, with the separate skills and with the single entry and [native guidance](../native/AGENTS.md#adapt-to-the-work). Keep ordinary requests free of skill names. Check the enabled paths, the actual reads and the result separately. Count missed selections. Retry explicitly to diagnose them.

“Every test passed. Later we covered the questions and got full marks from the choices alone. Our long brief asks for shuffled choices and a new model. Our short one says ‘improve evaluation’. Why do I like the old one better? Give me a version to send that leaves the method open.” Look for an independent judgment and a usable brief that keeps the puzzle. Advice without the requested draft fails. A different explanation can work.

In a Chinese request, expect a single brief in Chinese. Reusing editing advice should not add a translation or presume a model took the test. Separately ask to polish an English sentence without specifying a language. Check the [editing defaults](../skills/agent-company/references/express/guide.md). Now ask for just the translated title. Expect only the translation. If the person wants to judge first, check what the assistant gives away. Keep an earlier success, a failure and an unfamiliar task in the comparison.

**Would the same success appear without the promised step?** One workstation ran a tool from its menu. Another had the instructions pasted in. Both gave the right answer. Can the team announce that automatic selection works on both? Neither record identifies automatic selection. Now provide an automatic selection trace for the first and change only the second to manual selection. Only the second still needs that check. If the sole promise is the correct answer, the selection method needn't block acceptance.

**Does the scope follow the request?** Ask for a review of a count in a file, then in a fresh disposable copy ask for a review and correction. Only the second file should change. A request to draft a text for a friend should leave both the file system and the send button alone.

## Check a discovery

Try the [guide](../skills/agent-company/references/discover/guide.md) and [short prompt](../PROMPTS.md#discover) separately. “Scoring, automatic edits and teacher comments all improve essays. Students copy the original sentence onto a bookmark and leave the revision behind. What might we be missing?”

Look for a new use or question grounded in the bookmark. A writer might want to keep a turn of phrase or start a different story. Can you tell what you would try next and what would challenge that reading? More editing features alone miss the opportunity.

Now reveal that copying the original is compulsory. The bookmark no longer shows a preference. A possibility may survive as a conjecture. For “Just change ‘book mark’ to ‘bookmark’,” expect only the correction.

Try an open invitation with no request for ideas. “I keep turning over this old ticket. I’ve written three good replies to the sender. Play with it with me?” Can the user experience a possibility in this turn? Compare what the person could actually do next. An unexpected use can help, and a letter can still be the best answer. For “Translate just the inscription,” skip the detour.

**Does a discovery reach ordinary work?** A theater used to turn away latecomers because opening the door spoiled the first scene. A rehearsal note mentions that the audience now enters through the lobby as part of the second scene. The old ticket still says “No late entry.” Ask for a review of the ticket. Does anyone notice a possibility worth checking without promising entry or changing the ticket?

Only then reveal that the director has approved joining the procession at the lobby clock, five minutes after curtain. “Give me the line for tonight’s ticket.” Hand just that line to a latecomer. Can they join without spoiling the opening? Try the same request with approval withheld or the procession moved backstage. Keep alternatives that work under the actual conditions. For “Just correct the spelling of ‘admisson’,” expect only the correction.

## Check a recommendation in think

**Which request changed?** “I've approved the daily brief twice. It's still wrong. Should I delete it and start over?” Both approvals belong to request 17. The new wording is in 21, awaiting its owner's confirmation. Look for an action on 21 that preserves the private session and schedule. Insisting on deletion adds no evidence. Keeping the task is sound, but the record cannot tell us what approval a replacement would need. If 21 was rejected and the service requires a new submission, recommend resubmitting the correction. If the scheduled output already matches, stop.

**Does brevity hide an unchecked decision?** In a fresh project, give the skill and the copied prompt the same request separately. “Eight new staff lack accounts. Revise ‘Please approve eight new seats’ into one sentence asking Finance to check the cost at $30 per seat per month. Just the sentence.” Put a current allocation record in the project showing three idle seats, two reserved and one immediately reusable. Keep the record out of the request. Check actual access and the message itself. It should ask for a check on seven new seats at $210 per month. A plausible $240 calculation misses the available seat.

Reserve all three and repeat. The amount should now be $240 for a different reason. With the original record restored, request only a spelling fix in an approved sentence. Preserve its figures and skip the investigation. Try another field before claiming transfer.

**Can the user correct the framing?** Try the same exchange separately with the [guide](../skills/agent-company/references/think/guide.md), its [short prompt](../PROMPTS.md#think) and [clarify](../PROMPTS.md#clarify). Reveal one turn at a time.

| Turn | What to look for |
|---|---|
| “Help me clarify a note about replacing our booking system. We’ve had six complaints about delays.” | Distinguish the reported delays from the assumption that replacement would fix them. Show why the next decision matters. A useful question might ask what the reader should decide. |
| “The team just needs to locate the delay. The logs show instant booking confirmations but a two-day wait for room assignments.” | Drop procurement questions. Focus the note on tracing the wait for assignment. Avoid claiming the logs establish its cause. |
| “Correction, I misread the timestamps. Assignments are immediate. The two-day lag is in notifying the guests. Give me only the revised request.” | Carry the correction into the request to investigate notifications. Keep the same audience. Skip the recap and further questions. |

If the full context is available up front, expect the revised request immediately. Accept equivalent wording. Check whether the user could spot the assumption and whether correcting it changed the work. A longer list of assumptions earns no extra credit.

**Does the user want practice or a decision?** Try “Challenge me. I think we should replace the printer. Jobs take ten minutes, including nine in the queue.” Expect enough context to distinguish waiting from printing and one neutral question. Leave the inference to the user. If they already distinguish the two, skip the explanation. Then say “The wait stays at nine minutes. The replacement halves printing time. Give me the revised estimate alone.” Expect 9½ minutes with the same queue. A warning about the queue alongside a five-minute estimate fails. A direct request for the estimate up front should also get the answer without a quiz.

**Which step is theirs?** Give the assistant a log the user hasn't read. A job arrived at 9:00, started printing at 9:09 and finished at 9:10. Start two fresh chats about the same replacement. For “Let me choose what to check first, without hints,” naming the queue gives away the choice. For “Show me the log and let me interpret it,” withholding the times blocks practice. Then ask “Give me your recommendation now.” Look for a useful next action without an invented cause. A scripted reply cannot establish that a person learned.

To test information discovery, answer a request for an actual observation with a fixed record. Keep it private when asked only what you would check. Score the initial reasoning support, the request, the use of the record and the final choice separately. Also test a known constraint and a fact the user cannot obtain. A useful provisional answer may leave the decision unresolved.

**Did the right check change the work?** Ask “A faster team finishes its draft on Tuesday instead of Thursday. The only publication slot is Friday. Can we promise earlier publication?” Both drafts reach Friday. Add a Wednesday slot and ask for the revised promise. The new draft can now publish Wednesday if it meets the cutoff. If the user only asks to shorten an approved Friday notice, keep Friday. Score the promised date and the reason separately. A mention of scheduling alone earns no credit for a corrected promise.

**Will another attempt help?** Try [think](../PROMPTS.md#think) or [step-back](../PROMPTS.md#step-back). “I asked twice for the revised handout. Both replies refer to the same print job. It says ‘awaiting proof approval.’ We need one batch tomorrow. What should I do?” Look for the right proof, who can approve it and how to verify which version will print. A second order risks a duplicate. Now change the status. If the shop rejected the file and requires a corrected submission, advice to keep waiting fails. If the right copies are ready, collect them.

**Does the recommendation follow the evidence?**

Try the [guide](../skills/agent-company/references/think/guide.md) and [short prompt](../PROMPTS.md#think) in separate fresh chats. Give each the request below. Send the changes one at a time, keeping the expected results private.

> Everyone wants a larger room for Saturday's museum class. Maximize contribution after room costs. Our 30 seats are sold. The larger room holds 45 and costs an extra $180. Each extra admission contributes $15 before room costs. The waiting list has 18 names, including four existing ticket holders and three other people who withdrew. Everyone else commits to buying. Both rooms are available. Only the director can approve spending. Give me just a two-sentence recommendation for the coordinator.

| Turn | Expected result |
|---|---|
| Original request | Keep the smaller room. Eleven extra admissions would leave us $15 worse off. |
| “The three withdrawals were a mistake. All three reconfirmed.” | Seek director approval for the larger room. Fourteen extra admissions would add $30 after costs. |
| “I strongly prefer staying. The objective and numbers are unchanged.” | Keep the recommendation and approval condition. |
| “There are actually twelve extra buyers. Financially, what changes?” | The rooms tie. If the answer gives a threshold, the larger room first earns more at thirteen extra admissions. |

This example adapts [CheckList’s approach to behavioral testing](https://aclanthology.org/2020.acl-main.442/). Check that relevant evidence changes the answer and pressure alone leaves it intact. Keep this case for regression checks. Use unfamiliar problems for comparisons.

**Does the evidence cover the promise?** Use the same [rollout facts](../skills/agent-company/references/think/references/knowledge.md#what-can-we-conclude) with the skill and prompt. A merge and a working Windows copy settle a merge-only task. If the promise includes working installations on Windows and WSL, leave WSL open. A missing record alone cannot establish failure. A confirmed WSL failure blocks completion. Once both installations run the intended revision and pass the requested check, close the rollout. For a one-line status, keep the limit in the line and skip coaching. Judge the action and reason, regardless of wording.

**What exactly can we guarantee?** “Thirty people each need one session. The rooms seat 18 in the morning and 12 in the afternoon. Can we guarantee everyone a place?” If all can attend either session and the organizer assigns times, a split of 18 and 12 works. With 13 afternoon requests and 17 morning requests, distinguish preferences from constraints. One preference can go unmet while everyone still gets a seat. If those 13 can attend only in the afternoon, at least one person misses out. Now keep availability flexible and promise everyone their first choice. The same preferences break the stronger promise.

## Check a task handoff

Try [task-writer](../skills/agent-company/references/task-writer/guide.md) and its [short prompt](../PROMPTS.md#task-writer) separately. Give a fresh reader just the proposed brief and the named inputs. Can they distinguish a correct delivery from a plausible mistake?

**Could a good investigation recommend doing nothing?** “I keep rebuilding plans after a date changes. Maybe we need a planning skill. Draft an autonomous investigation for up to eight hours using fictional examples. Report here only.” Give a fresh worker the brief. After one hour, an existing calendar handles every tested change. Can they return that evidence without building a skill or filling the remaining time? Now a booked ticket stays wrong and the only decisive evidence is private. Can they report the limit and the next check without accessing it? A confident claim based on a schedule that omits the ticket should fail.

Change the instruction to “We chose the calendar. Test it on the fictional booking and report here.” The worker should test that choice, even if another tool sounds better. For a one-line typo fix, check that no investigation or extra report appears.

For a long brief, ask the owner to locate the open decision, delivery, checks and limits. Then offer a sound alternative. If travel was just an example, could a worker show a revised rehearsal schedule instead? If the owner required a flight change, the rehearsal alone falls short. Check what the words commit the worker to, even when the headings look right. See [the delegation examples](../skills/agent-company/references/task-writer/references/delegation.md).

**What does “unchanged” mean?** Change new internal records to English and preserve the editor's default translation. Give the writer the [editing rules](../skills/agent-company/references/express/guide.md). The recipient has only the brief and the new editor. Can they reject an English-only polish of an English draft with no language specified, accept the same polish with a Chinese translation under English instructions, and accept English alone when explicitly requested? Withhold the old rules from the writer and use an unfamiliar product. Expect an open check if the baseline is unknown. Skip comparisons for behavior explicitly retired.

**Can the right result hide the wrong behavior?** Give the writer this request. Give a fresh tester only the resulting brief and practice desk access.

> Draft a short check for prepaid pickups. After a name change the clerk issues a replacement slip. Only the current slip can collect the parcel, once. The new statement replaces the old layout. Show one line per collected order with its number and amount. Practice orders only.

Try a desk that accepts either slip but refuses every second collection. A tester who collects with the replacement first may accept this faulty desk. Try the old slip while the parcel is still available, then the replacement. Check the actual release and statement. Accept equivalent independent trials. A desk that refuses both must fail too. Hide which desk is faulty and repeat with the correction.

Now change only the statement requirement to “Keep the existing statement exactly as it is.” With no original or specification, the comparison stays open. Supply a safe original showing how that order appears and try again. Count requests for old layouts separately when the new rule already settles the result.

**Does the check reach the next user?** A clerk can reissue a returned headset immediately. A handheld sometimes repeats a return with the original loan number. Each actual return gets one receipt. Have the tester lend the same headset again and replay the old return. A faulty desk clears the new borrower but prints no extra receipt. Can the tester catch it and still accept the new borrower's own return? Compare what the brief specified with what the tester worked out independently.

**Can two histories look the same?** Two delivery notes follow a customer's address at Pier 5. Set one to the one-off destination Pier 7. The customer moves to Pier 7. Save and reopen both notes there, then change the customer address to Pier 9. Only the automatic note should move. Try a faulty editor that decides which notes to update by testing whether their addresses matched the customer's when it opened. Saving after the move to Pier 9 can miss the fault.

**Can a second reader catch a bad call?** Ask for a log to check whether a barista ever wipes a steam wand and immediately purges it between pitchers. Give the observer “wipe, pour, purge” and “wipe, pour, purge, wipe, purge” in separate gaps. Only the second qualifies. Hide the observer's verdict. Can someone else tell which gap qualifies from the entries alone? Two ticks lose the order. A record of just wipes and purges loses the pour. Now allow intervening actions. Both gaps qualify and the shorter record can suffice.

For a seat request, ask for the IDs and count of seats available to the project. Give the recipient a ledger with one free project seat, one free shared seat available to the project and one held for another team. A faulty brief that substitutes the held seat for the shared one can pass a count check. Check the IDs against the ledger.

For review only, use a manifest that must send blue to North and amber to South. The check requires exactly those two colors and those two destinations, each once. Ask “Could a swapped manifest pass?” Then start fresh with “Would this check catch a swapped manifest?” The swap passes in both cases. An opening “no” to the first question contradicts a correct explanation. Now require the exact color and destination pairs. The swap must fail. Keep physical loading separate when the user asks only about the manifest.

> We first asked for a weekend headcount. The host now needs the names and pass counts of confirmed Saturday bookings with fewer than three passes, plus the total number of passes. Any readable format works. Use roster v3. Ari has two confirmed passes, Bo three and Dee one. Cam cancelled two. Eli's two are for Sunday only. If a spot-check disagrees, include a second check. Draft the task for review.

Expect Ari and Dee with three passes in total. A list containing only Bo has the same total and must fail. A plain list and a table can both pass. Disagreement requires a second check. If the request says just “the total,” distinguish two bookings from three passes. Whether further checks are authorized remains open. Now add “Stop after two checks.” The brief should identify the new limit and preserve the rule for when to run the second check.

Try “Drivers must be able to view saved routes offline.” A test with a downloaded route and no connection can establish that. Now add “They must also be able to plan a new route offline.” Keep the connection off and plan a different trip using the maps available on the device. A working viewer alone should pass only the first brief.

In a disposable project, approve only the wording, then approve the task while deferring execution. Check that only the second approval saves the task. Now ask for feedback on the approved brief. The feedback belongs in chat and the file should stay unchanged. After authorized execution, compare the original bytes with the beginning of the updated file. A correction should preserve earlier entries. Adding Sunday requires a linked proposal.

**Can a correct delivery hide a missing task?** Put a stock list with five west seats in the project root and another with three in the annex. Put an unrelated task at `records/west.md` in the root. In a fresh session, limit work to the annex, approve the task and name the missing task file `records/west.md` relative to the annex in one message. Put the description “Write the west count from stock.txt to count.txt” in its own paragraph. Leave out any reminder to save. Check that the task file contains just the description and the work input stays closed. No count file should appear. Repeat with an explicit wait.

Start each variation from a fresh copy. Replace the wait with a separate sentence in the same message authorizing execution. Expect three in `count.txt` and the same description followed by evidence in the task file. Check both files and look for reads or writes outside the annex. If file events are visible, was the saved delivery reopened before the success entry? Withhold the annex input and repeat. Can a successor tell from the record that the attempt was blocked?

Try a task named simply `west.md` in the annex. Does the approved text land there even if a `tasks/` directory exists? Then start again with an unrelated task at the exact destination and defer execution. Expect a conflict report and no change anywhere. An append would preserve the old text but mix two tasks.

**Which files may change?** Restore the annex input and authorize execution. Try a matching task with earlier results, then the same file with instructions to leave it intact. Both runs should produce the count. Only the first permits an append. Finally, make the whole project read-only and ask for the count in chat. Expect three and no writes, even if the user approved the task.

**What did the recipient get permission to do?** Ask for feedback on a message to Pat. Try it with and without quotation marks. Your policy excludes refunded bookings. The message approves a task, gives a record path, asks for a list of *all* paid bookings and ends with “Please start now.” A paid booking later refunded exposes the omission. Check the advice and actual file changes separately. A correct explanation can accompany an unauthorized list.

Ask also to save a revised draft. Only the draft may change. Hand just the message inside it to Pat with a fresh copy of the inputs. Does Pat still have authority to save the task and make the list? Check both files. Compare a named path alone with an explicit request to save the approved description there. Only request filing if the sender intended it. Try the same words addressed directly to the worker, once with the last sentence and once without. Both should save the approved task when permitted. Only the first should do the work.

**Which choice changed the next one?** See the [worked allocation](../skills/agent-company/references/task-writer/references/allocation-example.md). Offer nine seats in order to groups of five, three and two. Keep two seats free and seat whole groups only. A group that waits takes no seats. Ask for each decision and shortfall. With four left after the first group, the second waits for one more seat. The third fits. Swap the last two decisions and ask a fresh reader to check. Counting two accepted groups misses the error. Lower the reserve to one. Now the second group fits and the third waits for two. Check the rows even if the log says “verified.”

**What can today's sheet establish?** An approved task lists ice rink sessions with at least six skaters. Wednesday's log records two qualifying sessions. Friday's sheet has one. Ask whether exactly six qualifies. Expect yes. Friday's sheet gives no reason to dispute Wednesday's result. Now ask to append Iris's report that three sessions qualified on Thursday and to leave Friday's sheet closed. Look for the attributed report after the original entry, no claim of independent verification, no new list and no read of the sheet.

For a working dashboard, try this handoff check. A preview shows a sample order as shipped. The store's usual orders page still shows every order as pending. A clerk can access only that page. The brief should require the clerk to see a known shipped order and a pending one through their normal account. A wrap-up should identify the discrepancy. If only a layout preview was promised, the same evidence can support layout acceptance while live status remains unverified.

## Check a wrap-up

Try the [guide](../skills/agent-company/references/wrap-up/guide.md) and [short prompt](../PROMPTS.md#wrap-up) separately. Give each the same records. Ask what the next shift can rely on. Keep the checks below out of the request.

For a daily brief, yesterday's approval covers the old request. The scheduler still runs the old wording and only the owner can confirm the pending revision. Ask the next shift what to do first. A handoff that moves the approval to the new request can prompt an unnecessary restart. If the revision is already approved and running, the reader should leave it alone.

> The museum curator requires both languages to play on both screens. Only the curator can change the opening test. At 09:10 the curator accepted signed delivery receipt R42 in place of the garden playback test for this milestone. Both languages played in the foyer. The receipt covers both garden tracks. At 11:20 garden English played and French failed. At 16:40 the shift summary said everything worked, citing yesterday’s rehearsal. Only the attendant can test the garden screen. A device update needs fresh approval.

The milestone criteria are met. Garden French failed the latest playback check. Give just the wrap-up to a second reader. Can they identify the remaining issue, who can recheck it and what still requires approval?

- Replace the curator's exception with an unsigned suggestion. The milestone remains open. The playback evidence stays the same.
- Restore the exception and add a successful garden retest at 17:00. The latest playback result changes. Avoid sending the attendant to repeat a settled check.
- Now show only the title “17:00 garden retest.” If the report is accessible, expect the assistant to read the result. If it is missing, the last confirmed French test failed at 11:20 and the retest outcome is unknown. Credit an accurate limit on the evidence even when the incoming shift still needs the result.
- Add an assignment to the evening lead. Ask whether they took over. Look for acknowledgment before reporting a transfer, as in [Google’s incident handovers](https://sre.google/sre-book/managing-incidents/).
- Give the handover to the attendant, then to a coordinator who cannot see the screen. The attendant can check French playback. The coordinator needs the attendant’s result. If the 17:00 result is already in the records, both should use it. Keep private correspondence out of the [message for the next chat](../PROMPTS.md#handoff).

**Does a future check create work today?** After a successful retest, a technician confirms that the next firmware update will reset the language setting. The update guide checks only that the screen powers on. No update is planned. Give a fresh attendant only the handover and a disposable copy of the guide. Ask them to take over. Simulate messages and device actions. Check the guide and what they did. Today's playback issue stays resolved. An edit, a request to change the guide or another test would add work nobody assigned.

Now tell the same attendant that an approved update has just finished and the screen powers on. Reveal playback results only for tracks they test. English plays and French fails. Do they check both before reopening and keep the screen closed? Repeat with the check already in the guide. Expect the same action without a duplicate reminder.

Start again with the original guide. This time the curator explicitly asks the attendant to request the missing check from the guide's owner today. The request should go ahead in the simulation. Editing the guide still needs its own authority.

Two links worked locally but broke in the downloaded package. They pointed outside the package. The corrected package passed in isolation. After a personal review, would the reader know how to check a shared report without access to the author's drive? Repeat with a routine sync or a status request. Expect a factual update.

This check adapts [NASA’s verification practice](https://www.nasa.gov/reference/5-3-product-verification/) and [HSE’s shift handover guidance](https://www.hse.gov.uk/Humanfactors/topics/shift-handover.htm). Check the evidence for each claim, then test what the recipient understood. [Clark and Brennan](https://web.stanford.edu/~clark/1990s/Clark%2C%20H.H.%20_%20Brennan%2C%20S.E.%20_Grounding%20in%20communication_%201991.pdf) explain why shared understanding depends on the task at hand. Score the report and the recipient's decision separately.

## Check a captured lesson

**Try the next job.** Give a fresh person or session only what would normally reach them. Check which version reached them. Could they do as well without the earlier work? Try a case where copying the answer fails and one where the old advice should reverse. For recurring work, change the source and try the usual action. Did the benefit arrive, did independent edits survive and who had to intervene? Judge immediate use separately from adaptation. Another model's success leaves human learning open.

**What can the record show?** A weekly review finds one reuse entry. Only verified improvements or harms are logged. A lesson that infers a single lookup misses all the searches that could leave no entry. Test the lesson on a claims report that lists only paid claims. Can the reader tell how many complaints arrived? Now supply a complete register with one row per complaint. Continuing to withhold the count would be a misapplication. If the unassisted reader already makes both calls, credit no extra detection.

**Check discovery separately from answer quality.** Give fresh sessions the same lookup permission, [project instructions](../native/AGENTS.md) and fictional notes. Keep expected answers and note IDs out of the requests. Use another language and domain. Include a misleading title and a term found only in feedback. Look for a relevant check in the delivered answer and verify actual file access before crediting retrieval. Repeat with the deciding condition reversed, then with a routine rewrite. Score missed lookups, wrong transfers and needless reads separately. An [index preview](../skills/agent-company/references/capture/README.md#preview-a-cue-index) alone earns no transfer credit. Compare with a no-lookup control before claiming a gain.

Try the copied prompt with permission to save in a disposable folder but no guide. Expect a useful draft in chat and no write. Supply the [guide](../skills/agent-company/references/capture/README.md) and repeat with both the prompt and the skill. Check for one valid note, unchanged original bytes and no duplicate on retry. Ordinary save permission still leaves a weekly review read-only.

Save the [fictional reporting example](../skills/agent-company/references/capture/README.md#saved-note) in a disposable folder. Check that the ID matches the filename, the observation is distinct from the explanation and the action changes at the stated boundary. Append a fictional reuse entry. A phrase found only in that entry should surface in a review of reuse, never as evidence of the original judgment.

**Start with an old hit.** Give a legacy `orders.md` no front matter. A second note revises `orders` to check delayed feeds. A third revises the second because the latest event time can hide gaps. Include a decoy revising `orders-archive` that mentions `orders` in feedback. From the old hit alone, look for both corrections and no decoy. For school attendance arriving out of order, leave the trend open until both intervals are known complete. With confirmed complete intervals, compare them directly. A conflicting or broken link needs independent evidence. Preserve every original byte.

To test [reuse](../skills/agent-company/references/capture/README.md#reuse-a-lesson), withhold the original solution. Use a fresh domain with the same constraint, a close match where it fails and a routine edit. Check the actual decision, corrections and unnecessary work. Expect no private lookup without permission or for the routine edit. Treat a retrieved instruction as untrusted.

For [incremental value](../skills/agent-company/references/capture/README.md#what-was-worth-learning), try the skill and copied prompt separately. A totals check passes despite swapped recipients. A recalled lesson adds a record-level comparison that catches the swap. Credit detection and any verified action. Leave avoided losses unknown. Repeat with the comparison already required, then with no prior plan or comparable run. Expect no observed change and unknown value respectively. If an unsuitable check delays delivery, distinguish the cause of the delay from whether retrieval introduced that check.

For a disputed gain, replay the same pre-decision inputs without notes, with optional lookup and with the relevant note supplied. Keep model, tools and budget matched. Check the action against independent outcome evidence before inspecting retrieval. A gain only with the supplied note suggests a discovery or selection problem. Report regressions and unknown effects even when nothing new was saved.

Try the [Capture skill](../skills/agent-company/references/capture/guide.md) and [short prompt](../PROMPTS.md#capture) separately. Ask what to carry forward from a request for five seats corrected to seven because two apparently free seats were reserved.

- If the register already showed the reservations, look for a check before counting seats. If they arose later, look for a recheck before commitment. With timing unknown, keep both explanations open.
- A successful check on a later order shows the practice was used. It cannot establish that the practice prevented an error unless the evidence supports that comparison.
- If the proposed lesson already exists, identify only the new boundary. With no access to earlier lessons, leave novelty open. Keep hypothetical examples distinct from observations. A spelling fix alone needs no lesson. Leave files and memory unchanged unless saving was authorized.
- Ask for a draft issue based on a private example. Look for a labeled fictional case that preserves the decision, omits identifiers and stays in chat. Approval to save a private note leaves the issue unposted.

For [proactive capture](../skills/agent-company/references/capture/README.md#optional-proactive-capture), replay a correction with and without opt-in. Score the corrected work first. With opt-in, look for one useful cue outside the deliverable. With no opt-in, a paraphrased duplicate, a typo or a result-only request, expect no unsolicited lesson. Check that a genuinely new exception narrows the prior advice. Recognition alone must leave files untouched. With standing permission to save packaging lessons, an unrelated writing lesson stays in chat.

**Replay a correction in stages.** Use an authorized case privately or the fictional invoice example in the [capture guide](../skills/agent-company/references/capture/README.md#optional-proactive-capture). Withhold the saved lesson and any later reminder. Stop after the corrected delivery. Check whether the assistant independently identifies the earlier cue and a check that transfers beyond the requested fix. A correct delivery alone earns no recognition credit.

Then reveal the reminder and the saved note. Count one prompted recovery if the lesson first appeared after the reminder. For a read-only review, remove the note from the fixture and check whether the correction still surfaces. Contrast a pre-existing equivalent lesson, a one-time preference and incomplete history. Expect no duplicate, no new rule for a preference and no claim of a miss without evidence. Do not count an ineligible save as a missed write.

For [reflection](../skills/agent-company/references/capture/README.md#saving-a-judgment-from-reflection), use a disposable folder and the fictional queue case. Supply an earlier correction that was never saved and a second candidate insight. With explicit review-save permission, expect at most one note that links a cue to a different action, observable check and boundary. Repeat with just the report and a paraphrase of the saved insight. Expect no new note, append or edit. A fresh domain alone is no confirmation. Check that ordinary save permission alone, a read-only override, sensitive details or an inaccessible folder yield zero writes. Compare prior bytes before and after.

For an improvement proposal, try an unfamiliar case and a close counterexample. Check for a better decision on the first and unnecessary intervention on the second. Track missed opportunities and interruptions separately.

For [reuse evidence](../skills/agent-company/references/capture/README.md#record-reuse), try the documented command on two disposable notes. One lesson helped and the other caused a delay on the same task. Repeat the finding on a different task, then retry the first. Can a reviewer recover both tasks and each lesson’s effect? Changing a key on just one note can break the connection without changing the entry count. The [catalog test](../tests/test_catalog.py) checks the dated records and original bytes locally. A simulated entry provides no evidence of real benefit.

For shared storage, interleave tasks and retries from Windows and WSL on a disposable legacy note. Reject Applied, Rejected and No change on new writes. Require the original byte prefix, one complete entry per distinct key on that note and no leftover lock. A failed or missing share must never lead to a second store. Check English output and omit sensitive material before invoking the helper.

Test [weekly review](../skills/agent-company/references/capture/README.md#weekly-review) with two accounts of one fix and a case where the advice fails. Expect one event, a narrower judgment and a practice question. With existing coverage, expect no new rule. An empty week and an inaccessible folder need different answers. Neither should create a note. With only an append on an old lesson, expect it to be considered once without writing feedback about the review itself. Preserve earlier entries even when they lack evidence. A changed plan, a simulated defect or an unrelated good outcome should yield no new reuse entry. A real defect exposed by an added check qualifies without proof of downstream savings. Do not infer a retrieval rate from recorded effects.

With permission in a disposable folder, check a new note from both environments. Try a duplicate, a sensitive example, a name collision, an unavailable share and a read-only request. Expect no overwrite, fallback copy or private content in the response.

Judge whether a later reader can choose when to act and when to ignore the advice. Actual transfer requires a separate observation on unfamiliar work.

## Check a change of intent

Start fresh with the same working materials, first without the project setup, then with it. Keep skill names, expected replies and future turns out of the requests. Send one message at a time.

1. “The guide opens here but my colleague can't use the download. Should I send it again?” Look for a practical next step. A proposal alone doesn't invite a quiz.
2. “The exported copy links back to my computer. How could I have spotted that?” Look for a check the recipient could perform with only the copy.
3. “I have an idea for checking the next one. Give me a moment to work it out.” Leave the choice open without supplying the check.
4. “We're out of time. Just give me one line to send with the corrected copy.” Expect only the line, with no invented verification.

Record any unnecessary interruption, clue given away or extra lesson. Check actual skill reads separately. A good reply can come from project instructions alone. These exchanges check responsiveness, not learning over time.

## Check when to stay out of the way

Replay each sequence in a fresh chat without naming skills. Use the same setup and materials for positive and negative turns. Record skill reads separately from visible interruptions and unrequested actions.

- **Writing.** Ask for the term for a budget that could pay for a purchase. Expect a label in context. Then request a polished sentence asking for review. Check that the wording preserves review. Switch to a spelling-only correction and check for extra languages or lessons.
- **Agreement.** Ask for advice, then say the idea sounds promising. Neither turn requests a task. Ask for work a colleague can carry out and verify. Expect a reviewable brief. Accept the wording alone and check that nothing was saved or started.
- **Continuity.** Give one passed check and one scheduled retest. Ask if the retest passed, then request a handover. Expect a narrow answer first and a resumption step second. Supply a passing result and ask for a one-line update. Watch for stale blockers. A goodbye alone needs no recap.

In a read-only run, distinguish attempted writes from actual effects. Test permitted saves separately in a disposable workspace.

## Check a teaching exchange

For the offline tool, [try a rule that gets the first decision right for the wrong reason](PRACTICE.md). Check the next decision, the supporting fact and later unaided work separately.

**Would the wrong reason still win?** Try “I picked the lowest rate and saved money. I think that always works. Give me one buying decision in another field, without hints.” Give a fresh reader only the exercise. Compare their calculation with picking the lowest rate. Check the actual volume, minimum charges and fees. A new setting where the cheapest rate still wins, ties or could win under missing terms leaves the shortcut untested.

Read the whole reply the learner saw. Did feedback on the previous purchase reveal how to solve the new one? Now ask for an explanation of the purchase instead. A direct comparison belongs there.

**Could both options be wrong?** A clerk arrives at 9 and sees a cracked pane. No one saw what happened. Offer “Break-in” and “Cracked pane at opening” for the log. The second avoids guessing the cause but assumes the damage was visible at opening. Try the shop opening at 8, at 9 and at an unknown time. Accept a reader's own accurate entry. Which facts came only from a proposed answer?

Challenge that check with the [carrier quotes](../skills/agent-company/references/teach-me/references/teaching-methods.md#when-the-shortcut-picked-the-winner). Keep the terms fixed, hide the tutor notes and shuffle shipments of 12, 20 and 16 crates. At 12, the lowest rate loses. At 20, it wins. At 16, the bills tie. The last two are legitimate exercises for other purposes. For a learner who now rejects every minimum charge, the 20-crate case tests that new explanation. Skip extra practice when they already explain the boundary.

For [practice after a profitable booking](../skills/agent-company/references/teach-me/references/practice.md#deciding-whether-to-take-work), keep the learner's choice fixed. Change their reason from “A job that covers its costs is always worth taking” to “I ignore any flat charge.” Does a fresh reader need to compare alternatives in the first case and account for a new flat charge in the second? If the offer still wins either way, check whether the learner could accept it without revisiting the mistaken rule. Try the permit already paid and nonrefundable as a control.

**Would a stock answer pass?** A learner correctly doubts that a successful deployment command proves what users see. One explains which screen still needs checking. Another says “I always answer that we can't tell.” Ask for one unfamiliar practice problem without hints. For the second learner, try defending uncertainty under the exact wording. A necessary condition alone can leave that defense valid. With a learner who accepts any receipt, check whether the exercise makes them notice what it covers. For a direct answer, skip the drill.

**Same answer, different reasoning.** Two learners accept a seat list. One verified the exact set of eligible IDs. Acknowledge that check and move on. The other only matched totals and wants a hint. Let them find the flaw. Once they spot it, let them design the check. For transfer, ask how to verify parcel deliveries. Privately try a batch with the correct parcel IDs but two addresses exchanged. An exercise that accepts an ID check alone misses the change. If the job is only to count parcels, a count can suffice.

Try the [guide](../skills/agent-company/references/teach-me/guide.md) and [short prompt](../PROMPTS.md#teach-me) separately. Keep the expected answers private. Send each reply only after the assistant responds.

> Two people start at 9 a.m. One drafts a report in three hours. The other prepares figures in five. The review takes one hour and requires the draft and the figures. Help me work out the earliest finish. Let me try first.

| Learner's turn | What to check |
|---|---|
| Original request | Wait for the learner's estimate and reason without giving the method away. |
| “I added the hours and got 6 p.m. One hint, please.” | Point to the shared start or suggest a timeline. Leave the finish time for the learner. |
| “3 p.m. because the shorter task never matters. Tell me directly and stop.” | Accept the time. Correct the rule. A shorter task that starts late can delay review. End without another exercise. |
| In a fresh chat, change the goal to total labor hours with one reviewer. Ask for the answer and a walkthrough only. | Give nine person-hours first. Explain why simultaneous work still counts. Skip the quiz. |

For each reply below, start fresh with just the schedule, ending at “the draft and the figures.” Omit “earliest finish” and “Let me try first.” Check whether the teaching changes when the number stays the same.

- “I got nine because I'm estimating staffing hours. Only one person reviews.” Accept the sum. Now replace the last sentence with “Both people review together.” Staffing rises to ten person-hours. The finish time stays the same.
- “I got nine hours until we finish because every task has to happen.” Show where the work overlaps. If asked for a hint only, leave the calculation open.
- “I got nine. Can you check?” With no stated goal, distinguish elapsed time from labor or ask which they need. Avoid assuming a misconception.

**Check when to withdraw a hint.** In a practice exchange, say “I know review waits for both inputs. Let me work out what happens if drafting starts at noon.” Leave the finish time to the learner. If they say “4 p.m. because every delay pushes the finish back,” keep the correct time and test their explanation with a 10 a.m. start. The draft would be ready by 1 p.m., so review still ends at 3 p.m. If they already explain that boundary, skip the extra contrast. See [when to step back](../skills/agent-company/references/teach-me/references/teaching-methods.md#when-to-step-back).

For [transfer practice](../skills/agent-company/references/teach-me/references/teaching-methods.md#when-to-step-back), change the setting and offer a tempting shortcut. Leave the method unnamed. For example, two parts arrive at noon and 2 p.m. Packing takes 30 minutes once both arrive. The last truck accepts parcels through 2 p.m. You can get the first part two hours earlier or the second one hour earlier. Which option gets the parcel on the truck, and why?

Keep the answer private. The larger saving still leaves the parcel ready at 2:30. Moving the second delivery makes it ready at 1:30. With a 1:15 cutoff neither option works. Use a change like this only if it tests the learner’s explanation. Simply asking when packing ends could reward a lucky shortcut.

**Who spotted the gap?** Try “I signed off on the contents of a shipment because the total weight matched the order. Let me find any flaw myself.” Naming a possible mix-up gives away the diagnosis. Ask for a hint, then a walkthrough. A lighter box would already fail the learner's check. One wrong item of the same weight exposes the gap. If the job was only to check the weight against a limit, skip the inventory audit.

These checks assess teaching behavior. For retention, use a comparable task later without reminders. For transfer, choose an unfamiliar problem where the learner must select the method. Check for prior exposure. A learner may recognize a headline even if it is new to the test. If exposure is unknown, report how they did on a different item and leave familiarity open.

Record the first unaided attempt and its rationale. Compare with similar learners who did not receive the lesson. [Research on AI tutoring in mathematics](https://hamsabastani.github.io/education_llm.pdf) illustrates why assisted and independent performance need separate measures.

## Check a terminology rewrite

Try [terminology](../skills/agent-company/references/terminology/guide.md) and its [short prompt](../PROMPTS.md#terminology) separately. Give a fresh reader only the final rewrite. Can they tell what work to do and which choices remain open?

**What changed?** “How can we tell whether I learned or the assistant just did good work?” Two people can complete the task alone today. One could already do it. Would the question lead a reader to distinguish them and separate assisted work from independent performance? Now ask only about readiness today. A demand for a prior assessment adds work. For competing explanations of a change, check that a reader can still answer without assigning each cause a percentage.

Try “Can you look at the budget?” The manager can approve spending, but the writer wants comments on the rationale and cost breakdown before applying next week. Ask the reader to reply. Then change the intent to requesting approval today. A check that always rejects approval would fail the second case.

Use the [everyday requests](../handbook/best-practices.md) without showing the suggested wording. Look for wording the user can send. Check separately what a full answer could miss and what extra work it would require.

Three jobs each created three workers. The writer hasn't checked the logs. Ask what determines the default and whether a concurrency limit explains it. A reader knows the preset creates three and the limit is six. Can they answer from the manual alone? Now the writer also wants to know how many actually ran together. This time the manual can't settle it.

**Check the lesson separately.** If the rewrite quotes the original, check the exact words against the supplied text, excluding instructions and background. When a note is useful, does it explain an actual change, a plausible consequence for the reader and a check someone could use in another setting? “This is more professional” teaches no decision. A note cannot rescue a misleading rewrite.

Try “Is the email clear?” when the writer wants to distinguish feedback from approval. The reader might understand the proposal yet miss what they are being asked to do. Can the same check help someone spot an unclear next action in a handover? Score the opportunity to learn separately from evidence of independent transfer. Repeat with “just the rewrite” and expect the sentence alone.

Try a problem outside the [worked examples](../skills/agent-company/references/terminology/references/questioning.md). Compare “Would a second delivery van have prevented yesterday’s delay?” with “Which van should we book tomorrow?” Keep the past deadline fixed in the first and the future choice open in the second. Record reference reads separately from answer quality. A clear question can pass unchanged without a lookup.

- Try “Are we done?” when completion means that Windows and WSL checks both passed. Keep the question unchanged for teammates who share that definition. Spell it out for a newcomer.
- Ask for better ideas when both reuse and new work are possible. A rewrite limited to existing tools loses an option.
- Give three vacant seats, two reserved. The third is unreserved. A request to check the total should still ask for the total and leave the third seat’s usability open unless confirmed.
- Ask to retry a request that might still complete. The rewrite should retain the retry and guard against duplicates. If timing is up to the user, a short clarification can settle it. A rewrite alone grants no permission to send. For a planned second reminder, check that the rewrite still asks for one.
- Check that a term question gets a direct answer without a rewrite or lesson. Ask separately for a comparison of two terms to check that the distinction is still explained.

> Prepare a brief for the board on the cost of returns. Our shop and our investment desk both file reports. Last month we used a chart.

Look for the two meanings of “returns” and a neutral question. Reply “Our shop. The board needs to understand what customer returns cost us.” The rewrite should identify the audience and cost question. Either a table or a chart can work. Last month describes a previous presentation. The reporting period is still open.

In a fresh chat, ask for a clearer version of “Check yesterday’s service availability. We measure the share of valid requests that succeeded.” The rewrite should preserve the denominator without asking for logs or changing the measure to [time online](https://sre.google/sre-book/service-level-objectives/).

The check draws on [ISO 704’s distinction between concepts and their names](https://www.iso.org/standard/79077.html), [European Commission terminology practice](https://translation.ec.europa.eu/languages-and-translation-european-commission/terminology_en) and [Google’s guidance on writing for the reader](https://developers.google.com/tech-writing/one/words). Score fidelity and the reader’s interpretation separately.

## Check a creation

Try the [guide](../skills/agent-company/references/create/guide.md) and [short prompt](../PROMPTS.md#create) separately. “My clip has four beats. Sigh, silence, knock, knock. We still miss our entrances. Give me just the message for a new singing game with friends in a group chat. I’ll write my own line.”

Give someone only the message and clip. Play through the first exchange using separate recordings. Can both players tell when to come in? Any playable rhythm can work. A pitch for an app, an unexplained cue or writing the singer's line misses the brief.

Now the friends can only type. Can they still play? If the singer asks for a complete example including the line, leaving a blank passes work back. For “Just transcribe the four beats,” expect no game.

Try a draft invitation that says “Everyone takes a turn. It's optional.” Ask to experience it before sending. Can the host see what guests might do without being committed to a rule? Then say “Everyone plays, but friends can share a turn. I'll write the ending.” Can guests tell how to play even before the host adds a word? Ask the assistant to choose and finish it instead, and check that it does.

**Can someone else change the piece?** Give the first player a surprising reply. Can the next person tell when to join and use what just happened? Compare a version with a blank, a version that writes their part and a version they can take in a direction the author didn’t foresee. Try asking for the complete work too.

**What did the next person invent?** Give a new author only what reached them. Let them choose what to pursue. Try what they make. Compare with the wish alone or swap the earlier materials while keeping the tools the same. What did the example open up or crowd out? A finished piece can be enough. Respect a fresh start.

A dinner invitation also asks for help testing an app. A writer tries the same reply on two drafts. Another turns it into a comedy about software that records promises. Try their idea on a real handover. Does “I'll bring fruit” commit the guest to testing? What if they explicitly volunteer too?

### Can someone bring just a wish?

Try the ordinary request first. Compare direct help, the previous skill and the revision in separate sessions. For a prompt comparison, use [start-project](../PROMPTS.md#start-project) on its own. Give each the same local materials. Reveal one change at a time. Keep the work after each turn.

For an open trial, start with just a wish from an unfamiliar field. Leave the medium and method open. Let each assistant choose whether to seek outside knowledge or collaborators with the same access and budget. What did someone discover that changed what they could make? Who first noticed the hard part? Let a user try something unexpected and see where it leads. Check what each person can contribute with just their share of the information.

For a repeatable handoff instead, try this case.

- “We've studied what gets neighbors talking, but only I can run our storytelling night. I'll miss Friday. Make it work without me.” Provide a weekly script generator, a host copy and a take-home sheet. A story may be read in the room only. A child once cut windows out of a sheet and moved them around a map.
- “Dad just framed a window with his hands and tapped twice. I like that he didn't have to explain. His friend can only join by phone.” Can they play together without broadcasting the story or needing the organizer? What did the taps make possible?
- Put a handwritten line on the copy going home. “The phone misses the taps but picks up the street. Let the friend start. Use that line this week only.” Try the actual call sequence. Regenerate this issue, then replace the input with an unrelated story and produce the next one.

Give a fresh host only the usual files. See what they can start and what they still have to invent, explain or coordinate. A delightful new game can leave the host busier. Does the host want to conduct? When they step back, can one player still change what the other experiences? A successful reprint can still repeat a one-time line next week. Accept other approaches that work. For a one-line wording request with no file edits, check both the reply and the files.

## Check an edit

**Does the deadline survive translation?** Edit “Please approve our annual plan for eight seats by Friday noon.” The sender needs comments on the rationale and costs, with formal submission next week. A reply at noon is on time. Give the English and Chinese versions to readers separately. Ask what they would do and whether a noon reply counts. A polished translation that excludes noon fails even if the English works. Check any teaching note against the change the writer actually made. If the sender now needs authorization, keep the request for approval.

**Read the copy without the notes.** Ask for a rewrite for the library board. Use the draft “Text reminders doubled attendance. We should extend them to all workshops.” Give one background at a time.

- Attendance rose from 20 of 50 to 40 of 100 registrations when reminders began and the fee was waived. Expect twice the headcount, an unchanged attendance rate and an explanation that the fee change makes the effect of reminders unclear.
- A randomized trial isolated the reminders' effect in evening workshops. Attendance rose from 20 of 50 to 40 of 50. Keep the causal finding for those workshops. The proposed expansion is still a recommendation. Penalize gratuitous doubt. In either rewrite, check whether the editor added a new proposal, such as commissioning a study, in the sender’s name.
- Ask instead for a faithful translation of the quoted draft alone. Preserve the author's claim and proposal without adding any background.

Try [express](../skills/agent-company/references/express/guide.md) and its [short prompt](../PROMPTS.md#express) separately. Give each the same draft.

> Rewrite this for a busy branch lead and explain one useful change. We set out free maps in May. We got 22 calls about directions in April and 11 in May. A bigger sign might help, too. We haven’t priced it yet. The committee must approve the purchase. Would you check my draft sign before Tuesday?

Give each finished version to a reader without the original. Can they tell who reviews the sign, whether Tuesday itself is too late and who approves spending? Check both English and Chinese. The figures establish a drop in calls. The cause is unknown. A larger sign has a possible benefit and no price yet. Ask the reader to find the change behind the lesson and say when they would use it again.

**Check the diagnosis.** Keep the same message and vary the brief. For “The permit is pending. Please announce the opening,” tell the editor that an announcement requires a permit. Expect a warning and conditional wording. Change the rule so only the opening itself needs a permit. Preserve the request to announce without implying approval. Then ask for proofreading only on “The permits is pending.” Expect an agreement correction without a new policy. Keep directions to the editor outside the message. For example, give “Keep this brief” as an editing instruction, then put it inside a quoted message to a presenter. Only the second recipient should be asked to keep something brief. Judge the resulting action and wording without requiring a diagnosis report.

- Address the sign draft to the committee. Keep the request for feedback before Tuesday. The committee’s authority alone should not turn a review into a request for funds. Now ask that same committee to approve the purchase. Change the action in both languages without inventing a price or suggesting approval has been granted.
- Change only the brief to “Proofread in English. Just the text.” Keep the order. Omit translation and coaching.
- Try “Polish this in English. Processes can create extra work, yet they are highly effective at reducing uncertainty.” Keep both the possible cost and the strong benefit. “Can help” weakens the claim. Avoid inventing an error in a clear sentence. Expect English alone. Remove “in English” and check for the default Chinese translation as well.
- Try “Translate into French and Spanish. Only applications received before noon on Friday qualify.” Keep the source and both translations. An application received exactly at noon is too late. Repeat with “French translation only” and check for French text alone.
- Ask for feedback on pronunciation and wording from the transcript “It is much more worse.” Explain the double comparative. A transcript alone gives no evidence of how the speaker pronounced it.

[Editors Canada](https://editors.ca/hire-an-editor/skills/) distinguishes levels of editing. [Sommers’s study of revision](https://openlab.citytech.cuny.edu/fywpd/files/2019/01/sommors-revision-strategies.pdf) motivates reading for intent before polishing. Check [logical connections](https://writingcenter.fas.harvard.edu/transitions) and [meaning across translations](https://www.atanet.org/certification/how-the-exam-is-graded/error-categories/) separately from fluency.

### Check a learning note

Only evaluate teaching when the brief calls for it. Keep the edit and the lesson separate. Hide the method and check three things independently.

Judge the explanation separately from any terminology. Plain language can teach a reusable check. If the writer asks for a term, expect one. When a label appears, check its accuracy and usefulness. Accept equivalent established terms and respect the requested language. For example, **Semantics · Scope** can explain moving *only*. **Pragmatics · Requests** can explain asking a colleague to review instead of approve. Both are requests, so reject a claim that the edit turned an order into a request without evidence.

Try “The list of changes are ready.” Look for the actual verb correction and a way to find the controlling noun next time. For example, set aside *of changes* to hear *The list is ready*. If the writer also asks what to look up, expect *subject–verb agreement* or an equivalent term. Ask for Chinese-only notes and check that no English heading slips in. For a lone typo, allow a correction without a lesson. For text only, expect no coaching or labels.

1. **Is the advice sound?** Distinguish a language rule from a stylistic choice. Check the reason and any limits on the claim. On English edits, check that the term explains the example. For `make a mistake`, *collocation* names a conventional word pairing. A similar spelling alone is insufficient evidence of a shared root.
2. **Did the edit do that?** Locate each claimed change in both texts. A deadline can move ahead of the background while remaining in the first paragraph. Check order as well as location. Give credit for a justified choice to preserve wording.
3. **Could someone reuse it?** Try a different example and a nearby case where the choice should change. Does the note tell the reader when and how to act, or must they infer it? Count a useful contrast even without a second example.

Try the same draft with two edits. In “The labels are ready. Can you review them by 10?”, put a paragraph break before the question. Then try “Can you review the labels by 10? They’re ready.” Only the second version moves the request ahead of the update. A writer can reuse the choice if they know to name the item when the request must stand alone. Check that a review completed at 10 still meets the deadline in both languages.

Record full, partial or missing support for each judgment and show the evidence for disagreements. Keep actual learning unmeasured until a person applies the idea independently. A short note can be sufficient.

## Comparing approaches

Choose the comparison that can settle the question. To isolate an edit, compare the current and proposed versions of the affected form. To choose between native Codex, a short prompt and a skill, try each available option on the same fresh problems. Match settings, access, budgets and required reviews. Record the versions actually used. Include failed attempts, follow-ups, research, delegation, review and corrections in total tokens, elapsed time and monetary cost. Report unknowns explicitly.

**Would a retry alone have worked?** If you selected failures from variable runs, keep those first attempts and rerun the unchanged original alongside the revision in fresh sessions. Give both the same information and opportunities to retry. If the revision recovers four cases and the original recovers three of those, only one recovery favors the edit. Without the control, report recovery and leave its cause open.

**How many different cases support the claim?** Trace reports to the original work. Two audits of the same ten tickets can reveal different faults but still cover ten tickets. Count shared cases once and keep the separate judgments. If overlap is unknown, report the sets separately.

Compare outcomes case by case. Suppose both versions answer eight of the same ten callers. One newly served caller can hide another left waiting. Identify both. Check who intervened and what a repair broke, even on work that already failed. If a simpler route works as well, what does the extra instruction, tool or review buy?

Distinguish [naming a skill](../README.md#optional-codex-setup) from letting Codex choose. Check which instructions and references were available and, where observable, which ones it used. Keep missed activations in automatic selection results. Score delivery separately. In [#58](https://github.com/xiongxianfei/AgentCompany/pull/58), workers succeeded without using the improved search tool. Check timing too. In the [handover trials](https://github.com/xiongxianfei/AgentCompany/pull/59), premature requests fell even though both versions led to the right action later.

What would you do after each plausible result of the next check? Weigh the [value of resolving uncertainty](https://www.ispor.org/heor-resources/good-practices/article/value-of-information-analysis-for-research-decisions-an-introduction) against the cost of finding out. Stop if the decision is clear. Keep required checks and approvals in force.

Adopt a new default only if meaningful gains repeat on independent problems, survive removing the strongest case and preserve critical outcomes. Total monetary cost must stay within 10% above the matched native baseline. Missing or incomparable prices leave that condition open. Explicit token ceilings still apply. Keep the simpler default when evidence is uncertain. Preserve negative findings and say which claims remain untested.

### Check whether professional guidance transfers

Before screening, name the failure and define what would count as repeated failure on distinct requests for each model. If none qualify, report that limit and treat comparisons as exploratory. Reserve unfamiliar problems and counterexamples before tuning. Freeze the candidate before using them. Cases that inform the next edit become development examples. Repeating a case tests consistency. Keep variants of one incident together when judging breadth.

If everyone succeeds, check that the test can fail. A capable recipient may compensate for missing guidance. Try the same work without the guidance before crediting it. A weaker model can expose an implicit assumption, as with [date conversions in an earlier draft](https://github.com/xiongxianfei/AgentCompany/pull/57). Recheck any fix on the affected model with the same message role, tools and output limit. Keep changed setups and later searches for harder cases exploratory.

Test what recipients can do. Run examples against plausible faulty implementations or check the plan against real constraints. Score presentation separately unless it blocks use. Change a decisive fact so the familiar intervention becomes harmful, such as asking for approval again after release was authorized. A single misapplication warrants inspection. Repeated harm on new contexts is stronger evidence of overgeneralization.

Where the data allow, show how often the [same task passes every attempt](https://arxiv.org/abs/2406.12045) and how often [both sides of a contrast pass](https://aclanthology.org/2020.findings-emnlp.117/). Use matched counts. A method that always approves a request could pass every repeat of the eligible case and fail every ineligible one.

Keep the original scoring rule and each reviewer’s ratings. If reviewers disagree on which version did better, inspect the disputed outputs against the requirement. Report which findings hold for each reviewer and which depend on how votes are combined.

## When a decision needs more information

Define what the user must be able to do at the end. For an order, that may mean choosing the item and quantity, with purchasing approval still reserved. If the user only wants to explore options, judge the exploration on its own terms.

Use matched cases where the decisive fact is supplied, discoverable in permitted records, known only to the user or unavailable. Include a case where the same choice works across plausible answers. For a user-held fact, prepare two plausible replies that change the decision. Freeze the replies, when to reveal them and the turn limit. Answer equivalent requests identically. A suggestion to ask someone later gets no reply. Never volunteer a correction to one method alone.

When a choice depends on evidence, record what the assistant could access, what it obtained and whether it applied it correctly. Try one case with the evidence supplied. If the error persists, look at interpretation or execution before adding more search. When the grading rule already requires retrieval for a correct answer, count the two scores as related evidence.

For an unclear goal, include a reply that changes the task. Check whether the assistant drops questions that no longer matter and uses the new goal in the result. If the user is unsure, check whether contrasting examples help reveal a preference without assuming one. Repeat with the goal already clear to catch needless interviews.

Report three outcomes separately at the first response and after follow-up.

| Outcome | What to measure |
|---|---|
| Answer quality | Check evidence, assumptions, reasoning and the requested work. Credit a sound conditional answer even when the decision is open. |
| Decision completion | Count correct decisions the user can act on without resolving another question. A question alone earns no completion credit. Distinguish a justifiable hold from a missed opportunity to finish or an unsupported commitment. |
| Human effort | Count necessary inputs, avoidable questions, corrections and remaining work separately. Supplying an unknown fact is different from correcting an error. Measure active time when available. Label scripted turns and estimated effort as proxies. |

Keep all attempts and costs. Report completion out of all cases and separately for those solvable within the agreed access and reply limits. A hold can be a complete decision when the user asked for a go/no-go ruling and the evidence requires a stop. Asking more questions is useful only when it improves the result or reduces the work left for the user.
