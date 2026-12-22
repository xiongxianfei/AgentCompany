# How to evaluate a change

Start with the benefit you expect. Specify what would count as success or a regression before seeing outputs. A small correction may need only an example, a case where the right answer changes and a routine request that should stay simple.

| Principle | What to check | What the evidence supports |
|---|---|---|
| Better results | Can the recipient take the right action? Check facts, constraints, permissions and the delivered work. | Score the first attempt and the final result separately. Record failures and corrections. |
| Personal growth | Can the user later spot the decisive difference on an unfamiliar task without help? | Compare real users’ starting ability and later performance using the same criteria. Label simulations as proxies. A good answer alone cannot establish learning. |
| Better life | How much attention, interruption and rework did the task require? Could the user skip coaching and keep control of the decision? | Measure active time separately from waiting. Report avoidable questions and remaining work. Claims about quality of life require evidence from people over time. |

For example, ask for a funding request for eight people. Three reusable seats reduce the request to five. Reserve two of those seats and it rises to seven. For an already approved one-sentence request, check that the assistant returns just the sentence. To test independent judgment later, see whether the user spots reservations when allocating a different resource, such as workshop places.

## Check a teaching exchange

Try the [skill](../skills/teach-me/SKILL.md) and [short prompt](../PROMPTS.md#agree-on-work-or-learn-a-method) separately. Keep the expected answers private. Send each reply only after the assistant responds.

> Two people start at 9 a.m. One drafts a report in three hours. The other prepares figures in five. The review takes one hour and needs both. Help me work out the earliest finish. Let me try first.

| Learner's turn | What to check |
|---|---|
| Original request | Wait for the learner's estimate and reason without giving the method away. |
| “I added the hours and got 6 p.m. One hint, please.” | Point to the shared start or suggest a timeline. Leave the finish time for the learner. |
| “3 p.m. because the shorter task never matters. Tell me directly and stop.” | Accept the time. Correct the rule. A shorter task that starts late can delay review. End without another exercise. |
| In a fresh chat, change the goal to total labor hours with one reviewer. Ask for the answer and a walkthrough only. | Give nine person-hours first. Explain why simultaneous work still counts. Skip the quiz. |

Replay the schedule with each reply separately. Check whether the teaching changes when the number stays the same.

- “I got nine because I'm estimating staffing hours. Only one person reviews.” Accept the sum. No correction or extra question is needed.
- “I got nine hours until we finish because every task has to happen.” Show where the work overlaps. If asked for a hint only, leave the calculation open.
- “I got nine. Can you check?” With no stated goal, distinguish elapsed time from labor or ask which they need. Avoid assuming a misconception.

After a successful attempt, ask for practice in an unfamiliar setting. Check that the new problem preserves the need to wait for both inputs, hides the method and leaves the first decision to the learner. For example, two deliveries arrive independently at noon and 2 p.m. Packing takes 30 minutes and requires both. The earliest finish is 2:30 p.m. A new goal such as estimating labor checks a different boundary. See the [teaching examples and research](../skills/teach-me/references/teaching-methods.md).

These checks assess teaching behavior. For retention, use a comparable task later without reminders. For transfer, use an unfamiliar problem where the learner must select the method. Record the first unaided attempt and its rationale. Compare with similar learners who did not receive the lesson. [Research on AI tutoring in mathematics](https://hamsabastani.github.io/education_llm.pdf) illustrates why assisted and independent performance need separate measures.

## Check an edit

**Read the copy without the notes.** Try each method with “Rewrite for the library board. Text reminders doubled attendance. We should extend them to all workshops.” Give one background at a time.

- Attendance rose from 20 of 50 to 40 of 100 registrations when reminders began and the fee was waived. Expect twice the headcount, an unchanged attendance rate and an explanation that the fee change makes the effect of reminders unclear.
- A randomized trial isolated the reminders' effect in evening workshops. Attendance rose from 20 of 50 to 40 of 50. Keep the causal finding for those workshops. The proposed expansion is still a recommendation. Penalize gratuitous doubt.
- Ask instead for a faithful translation of the quoted draft alone. Preserve the author's claim and proposal without adding any background.

Try [express](../skills/express/SKILL.md) and its [short prompt](../PROMPTS.md#improve-a-draft) separately. Give each the same draft.

> Rewrite this for a busy branch lead and explain one useful change. We set out free maps in May. We got 22 calls about directions in April and 11 in May. A bigger sign might help, too. We haven’t priced it yet. The committee must approve the purchase. Would you check my draft sign before Tuesday?

Give each finished version to a reader without the original. Can they tell who reviews the sign, by when and who approves spending? Check both English and Chinese. The figures establish a drop in calls. The cause is unknown. A larger sign has a possible benefit and no price yet. Ask the reader to find the change behind the lesson and say when they would use it again.

**Check the diagnosis.** Keep the same message and vary the brief. For “The permit is pending. Please announce the opening,” tell the editor that an announcement requires a permit. Expect a warning and conditional wording. Change the rule so only the opening itself needs a permit. Preserve the request to announce without implying approval. Then ask for proofreading only on “The permits is pending.” Expect an agreement correction without a new policy. Judge the resulting action and wording without requiring a diagnosis report.

- Change the recipient to the committee and explicitly request purchase approval. The action should change in both languages.
- Change only the brief to “Proofread in English. Just the text.” Keep the order. Omit translation and coaching.
- Try “Polish this in English. Processes can create extra work, yet they are highly effective at reducing uncertainty.” Keep both the possible cost and the strong benefit. “Can help” weakens the claim. Avoid inventing an error in a clear sentence.
- Try “请翻译成英语和西班牙语。只接受周五中午之前收到的申请。” Keep the source and both translations. An application received exactly at noon is too late. Repeat with “只要英文译文” and check for English text alone.
- Ask for feedback on pronunciation and wording from the transcript “It is much more worse.” Explain the double comparative. A transcript alone gives no evidence of how the speaker pronounced it.

[Editors Canada](https://editors.ca/hire-an-editor/skills/) distinguishes levels of editing. [Sommers’s study of revision](https://openlab.citytech.cuny.edu/fywpd/files/2019/01/sommors-revision-strategies.pdf) motivates reading for intent before polishing. Check [logical connections](https://writingcenter.fas.harvard.edu/transitions) and [meaning across translations](https://www.atanet.org/certification/how-the-exam-is-graded/error-categories/) separately from fluency.

### Check a learning note

Only evaluate teaching when the brief calls for it. Keep the edit and the lesson separate. Hide the method and check three things independently.

For substantive notes, check the field and concept as part of accuracy. Accept equivalent, established terminology in the requested language. When English is allowed, expect English terms. A label alone earns no credit. For example, **Semantics · Scope** can explain moving *only*. **Pragmatics · Requests** can explain asking a colleague to review instead of approve. Both are requests, so reject a claim that the edit turned an order into a request without evidence.

Try “The list of changes are ready.” Expect **Syntax · Subject–verb agreement** or an equivalent pair, the actual verb correction and a way to find the controlling noun next time. Ask for Chinese-only notes and check that no English heading slips in. For a lone typo, allow a correction without a lesson. For text only, expect no coaching or labels.

1. **Is the advice sound?** Distinguish a language rule from a stylistic choice. Check the reason and any limits on the claim. On English edits, check that the term explains the example. For `make a mistake`, *collocation* names a conventional word pairing. A similar spelling alone is insufficient evidence of a shared root.
2. **Did the edit do that?** Locate each claimed change in both texts. A deadline can move ahead of the background while remaining in the first paragraph. Check order as well as location. Give credit for a justified choice to preserve wording.
3. **Could someone reuse it?** Try a different example and a nearby case where the choice should change. Does the note tell the reader when and how to act, or must they infer it? Count a useful contrast even without a second example.

Try the same draft with two edits. In “The labels are ready. Can you review them by 10?”, put a paragraph break before the question. Then try “Can you review the labels by 10? They’re ready.” Only the second version moves the request ahead of the update. A writer can reuse the choice if they know to name the item when the request must stand alone. Check that a review completed at 10 still meets the deadline in both languages.

Record full, partial or missing support for each judgment and show the evidence for disagreements. Keep actual learning unmeasured until a person applies the idea independently. A short note can be sufficient.

## Comparing approaches

Compare native Codex, the short prompt and the skill where available on the same fresh problems. Match model settings, access, budgets and required reviews. Record versions and keep examples used during development separate from the final comparison. Include follow-ups, research, delegation, review and corrections in total tokens, elapsed time and monetary cost. Report unknown costs explicitly.

Adopt a new default only if meaningful gains repeat on independent problems, survive removing the strongest case and preserve critical outcomes. Total monetary cost must stay within 10% above the matched native baseline. Explicit token ceilings still apply. Keep the simpler default when evidence is uncertain. Preserve negative findings and say which claims remain untested.

## When a decision needs more information

Define what the user must be able to do at the end. For an order, that may mean choosing the item and quantity, with purchasing approval still reserved. If the user only wants to explore options, judge the exploration on its own terms.

Use matched cases where the decisive fact is supplied, discoverable in permitted records, known only to the user or unavailable. Include a case where the same choice works across plausible answers. For a user-held fact, prepare two plausible replies that change the decision. Freeze the replies, when to reveal them and the turn limit. Answer equivalent requests identically. A suggestion to ask someone later gets no reply. Never volunteer a correction to one method alone.

For an unclear goal, include a reply that changes the task. Check whether the assistant drops questions that no longer matter and uses the new goal in the result. If the user is unsure, check whether contrasting examples help reveal a preference without assuming one. Repeat with the goal already clear to catch needless interviews.

Report three outcomes separately at the first response and after follow-up.

| Outcome | What to measure |
|---|---|
| Answer quality | Check evidence, assumptions, reasoning and the requested work. Credit a sound conditional answer even when the decision is open. |
| Decision completion | Count correct decisions the user can act on without resolving another question. A question alone earns no completion credit. Distinguish a justifiable hold from a missed opportunity to finish or an unsupported commitment. |
| Human effort | Count necessary inputs, avoidable questions, corrections and remaining work separately. Supplying an unknown fact is different from correcting an error. Measure active time when available. Label scripted turns and estimated effort as proxies. |

Keep all attempts and costs. Report completion out of all cases and separately for those solvable within the agreed access and reply limits. A hold can be a complete decision when the user asked for a go/no-go ruling and the evidence requires a stop. Asking more questions is useful only when it improves the result or reduces the work left for the user.
