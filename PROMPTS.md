# Choose a prompt

If you know what to ask and how to check the result, ask directly. Otherwise find the situation that fits, copy the quoted prompt and add your material. All ten work without installation. A prompt grants no access to files or other chats.

Seven linked skills provide optional guidance for repeated use. The three entries marked **prompt only** need no skill. Choose one situation at a time. For example, use **think-with-me** for advice now or **challenge-me** to pause and reconsider first.

## Think through a decision

### My idea feels incomplete · [`think-with-me`](skills/think-with-me/SKILL.md)

> Think with me about what we're trying to achieve. Test my assumptions, explore alternatives and show what I may have missed. Explain how the key choices fit together and introduce helpful terms in context. Revisit your advice as we learn more.

**Example** — “Help me request funds for two workstations.” Later, “The equipment budget is already approved.”

**Check** — The advice shifts from finding funds to checking whether that budget covers the purchase and who can authorize it.

### I might be asking the wrong question · [`challenge-me`](skills/challenge-me/SKILL.md)

> Test the assumption most likely to change my decision. Show another way to frame the problem, ask one question that helps me judge the difference, and wait for my reply before advising.

**Example** — “More people have asked for accounts. We should buy more seats.”

**Check** — You get one question such as “How many requests could unused seats cover?” and time to answer before any recommendation.

### I know what I mean but struggle to express it · [`terminology`](skills/terminology/SKILL.md)

> Quote my request and rewrite it clearly without changing my intent or uncertainty. If two meanings lead to different work, show both and ask which I intend before choosing. Explain useful terms in plain language. Leave the task unsolved.

**Example** — “Make a plan for team review.”

**Check** — You can choose between a proposal for the team to review and an agenda for a review meeting. Neither is drafted for you.

### We keep trying the same thing · `step-back` (prompt only)

> Return to our goal. Identify an assumption our failed attempts share, explore a genuinely different explanation and propose the smallest test that would tell us which direction to take.

**Example** — “A third reminder failed to improve attendance.”

**Check** — The test distinguishes missed invitations from scheduling conflicts, for example by asking absentees whether they saw the invitation before the meeting and could attend.

## Agree on work or learn a method

### We need to agree on what to do · [`task-writer`](skills/task-writer/SKILL.md)

> Conclude our discussion with a recommendation and a concise task brief. Separate agreed decisions from open choices. Specify the outcome, deliverables, constraints, acceptance checks and what approval would authorize. Wait for my approval before acting.

**Example** — “We agreed to fix the import locally. Production access is still pending.”

**Check** — The brief gives a failing input and expected result. Approval covers the local fix and leaves production access pending.

### I want to do this myself next time · [`teach-me`](skills/teach-me/SKILL.md)

> Teach me the method using our actual work. Explain the key choice, when it would change and how to check my result. Give me one new case to try. Wait for my answer before giving feedback.

**Example** — “Show me how you compared monthly and annual quotes.”

**Check** — You get to decide what changes for a six-month project before seeing the answer.

## Improve a draft

### I need to communicate clearly to a particular reader · [`editor`](skills/editor/SKILL.md)

> Edit my text for its audience and purpose. Preserve my voice, facts, commitments and uncertainty. Cut unnecessary wording. Translate only if requested and explain one useful change when it helps.

**Example** — “Polish this for my manager in English and Chinese. We may ship Friday if testing passes.”

**Check** — Both versions keep Friday tentative and make the testing condition clear.

### The writing sounds generic · `unslop` (prompt only)

> Cut filler, clichés, vague attributions and repetition. Preserve the original language, voice, sources, concrete details, uncertainty and commitments. Return only the revised text.

**Example** — “It is important to note that the estimated wait is eight minutes.”

**Check** — You get only “The estimated wait is eight minutes.”

## Continue work

### I need to resume in another chat · `handoff` (prompt only)

> Summarize decisions and reasons, separate completed work from proposals and flag open questions. End with a prompt I can paste into a new chat that names the next action, necessary inputs, constraints and permissions.

**Example** — “We chose monthly billing. The quote is in the proposal. Nobody has authorized a purchase.”

**Check** — The next chat knows where to find the quote and can continue the comparison without placing an order.

### I need to know what actually got done · [`wrap-up`](skills/wrap-up/SKILL.md)

> Compare commitments for the requested period (today by default) with the records you can access. Report verified results, unfinished work, evidence gaps and the next action someone can take with the available resources and permissions. Leave files unchanged.

**Example** — “We promised a tested fix and a deployment today. Local tests passed.”

**Check** — The report separates the tested revision from deployment and identifies which release record would confirm delivery.

## Evidence and limits

In Study 083, on six fictional projects run twice, native Codex passed 0 of 12 attempts when key owner information was withheld and 12 of 12 when supplied. Asking through challenge-me also reached 12 of 12. Supplying known facts directly took fewer tokens.

In Study 091, native Codex passed 8 of 12 attempts and a thinking-partner prototype passed 9 of 12 at 31% more tokens. One project reversed the ranking when omitted.

In Study 093, native Codex and an earlier `think-with-me` prompt both passed all six final tasks. All six transfer tasks also passed without a prior lesson. These studies predate the current skill and prompt.

These are historical comparisons. This portable collection does not include the original trials or graders. Equivalent performance of the short and full forms, improvements for every entry and lasting human learning remain unverified. For a learning check, try the method unaided on a different problem and compare against a known good result.
