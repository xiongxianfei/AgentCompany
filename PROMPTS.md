# Choose a recommended prompt

If you know what to ask and how to check the result, ask directly. Otherwise find the situation that fits, copy the quoted prompt and add your material. All ten recommended prompts work without installation. A prompt grants no access to files or other chats.

Looking for solutions under unfamiliar names? The Lab offers a separate [Search and Innovation prompt](lab/search-and-innovation/README.md#try-it) and [experimental skill](lab/search-and-innovation/SKILL.md).

Seven linked skills provide optional guidance for repeated use. The three entries marked **prompt only** need no skill. Choose one situation at a time. For example, use **think-with-me** to explore options together, **challenge-me** to reason first or **teach-me** to practice a method.

## Think through a decision

### My idea feels incomplete · [`think-with-me`](skills/think-with-me/SKILL.md)

> Think with me about what we're trying to achieve. Check your framing and mine. Investigate missing facts that could change the decision before asking me. Weigh alternatives and show what I may have missed. Explain how the choices fit together and introduce useful terms in context. If we stall, question self-imposed limits, look for existing solutions and propose a small test. Revisit your advice as we learn more.

**Example** — “Help me request funds for two workstations.” Later, “The equipment budget is already approved.”

**Check** — The advice shifts to whether that budget covers the equipment and who can authorize the purchase. If cost is still a barrier, consider reassigning available equipment.

### I want to test my own judgment · [`challenge-me`](skills/challenge-me/SKILL.md)

> Check your own assumptions and investigate missing facts that could change the question. Then challenge my judgment with one open question at a time and wait for my reply. Let me clarify my goal, notice what I’ve missed and test my assumptions against evidence. If I’m stuck, give a hint or show how to test a similar case, then let me try. Step back as I take the lead. When questions stop helping or I ask for advice, give your independent assessment and one test I can reuse.

**Example** — “We need more seats because access requests rose.” You’re asked, “What would show that buying more seats is necessary?” If you’re stuck, a hint might be “Two requests can come from the same person.”

**Check** — Once you start checking who still needs access and which unused seats would work, the hints stop. You get an independent assessment and a test you can reuse.

### I know what I mean but struggle to express it · [`terminology`](skills/terminology/SKILL.md)

> Quote my request and give me a copyable rewrite that preserves my intent, constraints, numbers and uncertainty. Explain useful terms plainly and show how they change what I’d ask or check. If two meanings lead to different work, show both and wait for my choice. Leave the task unsolved.

**Example** — “Check whether we have the budget to buy eight seats.”

**Check** — You can distinguish checking available funds from checking permission to spend. The wording keeps eight seats and assumes neither answer.

### We keep trying the same thing · `step-back` (prompt only)

> Set aside our current solution. Restate the goal and separate real constraints from assumptions our failed attempts share. Find a genuinely different approach, including existing solutions. Design the smallest test that distinguishes the options. Run it only when authorized and feasible. Explain how the evidence should guide us.

**Example** — “Three reminders failed to improve attendance. Suggest a way to find out why.”

**Check** — The test distinguishes missed invitations from scheduling conflicts. If people saw the invitation but could not attend, try a different time. No invitations are sent.

## Agree on work or learn a method

### We need to agree on what to do · [`task-writer`](skills/task-writer/SKILL.md)

> Conclude our discussion with a recommendation and a brief covering the goal, inputs and versions, constraints, deliverables, required approach and acceptance checks. Separate decisions and reasons from open choices. State what approval covers and wait for my approval. When I authorize execution, do the agreed work, run the checks and record results within scope.

**Example** — “I said page two, but reconciliation needs the full filtered month. Use sample v2. Local work only.”

**Check** — The brief explains what changed from a page-only export. After authorization, the check compares the exported rows with all matching rows in v2. Deployment stays outside scope.

### I want to do this myself next time · [`teach-me`](skills/teach-me/SKILL.md)

> Teach me from our actual work at my level. Explain the underlying idea, the decisive choice and how to check my result. Give me one new case and wait for my answer. Use my reasoning to correct misconceptions and show when to apply the lesson again. Skip practice if I only want a walkthrough.

**Example** — “I know how to compare monthly prices. Use our quotes to teach me how contract length affects the choice.”

**Check** — You try a six-month project before seeing the answer. If you prorate a nonrefundable annual fee, the feedback explains why the full commitment matters.

## Improve a draft

### I want a stronger draft and a writing lesson · [`editor`](skills/editor/SKILL.md)

> Make my draft as effective as possible for its audience and purpose. Restructure freely while preserving my intent, voice, facts, commitments and uncertainty. Default to natural English and Chinese versions. Follow my language and format requests. Unless I ask for text alone, explain key edits and translation choices through before-and-after examples from my draft. Name useful techniques, show when to reuse them and distinguish corrections from style preferences.

**Example** — “Our budget still needs approval. We have a new equipment proposal. Can you take a look before Friday?”

**Check** — Both versions lead with a request for review before Friday and keep approval pending. The lesson shows how moving the request to the opening helps a busy reader act.

### The writing sounds generic · `unslop` (prompt only)

> Cut filler, clichés and repetition. Keep the original language, voice, facts, numbers, quotations, sources, uncertainty and commitments. Cut vague attributions only if the claim remains supported. Never invent evidence or sources. Return only the revised text.

**Example** — “It is worth noting that the report estimates a wait of eight minutes.”

**Check** — You get only “The report estimates a wait of eight minutes.” The source and uncertainty survive.

## Continue work

### I need to resume in another chat · `handoff` (prompt only)

> Reconcile later corrections with earlier decisions. Keep the reasons that matter, including why alternatives were rejected. Check claims against available evidence. Separate agreements, proposals, verified work and unknowns. End with a prompt for a new chat that preserves permissions, names the next decision or authorized action, and gives the inputs and check needed to continue.

**Example** — “We dropped annual billing because of its cancellation fee. The draft still says annual. Compare monthly quotes only.”

**Check** — The new chat knows why the draft is stale and which quotes to compare. It has no permission to order.

### I need to know what actually got done · [`wrap-up`](skills/wrap-up/SKILL.md)

> Review commitments for the requested period (today by default) against available records. Check relevant documentation against actual results, even for work marked complete. Report verified outcomes, conflicts, gaps and the next action possible with current access and permissions. Keep the review read-only.

**Example** — “The release notes say deployed. We have local test results for revision A, but the release uses B.”

**Check** — The report flags the evidence gap and identifies which release record could confirm deployment of B. It leaves the notes and project files unchanged.

## Evidence and limits

In Study 083, on six fictional projects run twice, native Codex passed 0 of 12 attempts when key owner information was withheld and 12 of 12 when supplied. Asking through an earlier version of `challenge-me` also reached 12 of 12. Supplying known facts directly took fewer tokens.

In Study 091, native Codex passed 8 of 12 attempts and a thinking-partner prototype passed 9 of 12 at 31% more tokens. One project reversed the ranking when omitted.

In Study 093, native Codex and an earlier `think-with-me` prompt both passed all six final tasks. All six transfer tasks also passed without a prior lesson. These studies predate the current skill and prompt.

The revised guidance to investigate before asking in `challenge-me` and `think-with-me` has not been benchmarked. [See the case that motivated it](lab/search-and-innovation/README.md#when-the-assistant-asked-too-soon).

These are historical comparisons. This portable collection does not include the original trials or graders. Equivalent performance of the short and full forms, improvements for every entry and lasting human learning remain unverified. For a learning check, try the method unaided on a different problem and compare against a known good result.
