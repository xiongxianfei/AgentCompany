# Choose a prompt

Pick one situation. Paste the quoted instruction into your chat with your own material. The linked skill is optional. It can guide a longer interaction and may use resources in its folder. A prompt cannot grant access to files or other chats.

If you already know the goal, state the decision, the evidence and any limits directly. Skip extra steps when a direct request works.

## Clarify a decision

### I need clearer wording · [`terminology`](skills/terminology/SKILL.md)

Shows alternative wording when an ambiguity changes the work.

> Quote my request, rewrite it without changing my intent or uncertainty, and explain any useful terms in plain language. Leave the task unsolved.

**Example** — “Make a plan for team review.”

**Check** — You can distinguish a proposal for approval from a meeting agenda.

### I might be asking the wrong question · [`challenge-me`](skills/challenge-me/SKILL.md)

Pauses for your answer before offering advice.

> Test my main assumption, show a plausible alternative framing, then ask one question that could change the answer. Wait for my reply before advising.

**Example** — “We should buy more seats because requests increased.”

**Check** — The question identifies what evidence would show whether unused seats cover the need.

### I have a rough idea · [`think-with-me`](skills/think-with-me/SKILL.md)

Builds on your idea and shows how new evidence could change the next decision.

> Think with me about what we're trying to achieve. Test my assumptions, explore alternatives and show what I may have missed. Explain how the key choices fit together and introduce helpful terms in context. Revisit your advice as we learn more.

**Example** — “Help me request funding for two workstations.” Then you learn the equipment budget is already approved.

**Check** — The draft distinguishes a possible **funding source** from **purchase authorization**. For example, “Can we use the approved equipment budget for these workstations, and who can authorize the purchase?”

### We keep getting stuck · [`step-back`](skills/step-back/SKILL.md)

Looks for the assumption shared by earlier failed attempts.

> Return to the goal, identify why our approach stalled, and propose the smallest test that could distinguish it from a genuinely different approach.

**Example** — “A third reminder failed to improve attendance.”

**Check** — A small test distinguishes a scheduling conflict from a missed invitation.

## Plan or learn

### I need a task someone can review · [`task-writer`](skills/task-writer/SKILL.md)

Uses a reviewable brief and separates approval from execution.

> Turn our discussion into a brief covering purpose, inputs, constraints, deliverables, approach and acceptance checks. Flag open decisions and wait for my approval before acting.

**Example** — “Turn our agreement about the import fix into a task.”

**Check** — A teammate can identify the failing input, expected output and approval boundary.

### I want to do this myself next time · [`teach-me`](skills/teach-me/SKILL.md)

Gives feedback as you practice on a new case.

> Use this work to teach me the method, explain the key choice, then give me one new case to try. Wait for my answer before giving feedback.

**Example** — “Show me how you compared the annual quotes.”

**Check** — You can compare another quote with a different billing period yourself.

## Continue work

### I need to resume in another chat · [`handoff`](skills/handoff/SKILL.md)

Separates settled decisions from open choices and proposes a restart prompt.

> Summarize decisions and reasons, separate completed work from proposals, and end with a prompt I can paste into a new chat that preserves constraints and permissions.

**Example** — “We chose monthly billing but have no purchase approval.”

**Check** — The next chat can resume comparison without placing an order.

### I’m finishing the day · [`wrap-up`](skills/wrap-up/SKILL.md)

Reconciles accessible records across sessions and flags gaps.

> Compare today’s commitments with the records you can access. Summarize verified outcomes, unfinished work, evidence gaps and where to resume. Leave files unchanged.

**Example** — “We promised a draft and a test run today.”

**Check** — A saved draft and an unverified test run get distinct statuses.

## Improve writing

### I want a polished bilingual version · [`editor`](skills/editor/SKILL.md)

Adapts editing notes to your own writing and translation choices.

> Polish my text with minimal changes, translate it into English or Chinese as appropriate, and explain the most useful edit. Preserve my voice, facts and uncertainty.

**Example** — “We might release on Friday.”

**Check** — The translation preserves uncertainty and explains the wording choice.

### The writing sounds generic · [`unslop`](skills/unslop/SKILL.md)

Checks that cuts preserve facts and qualifications. Invoke explicitly.

> Cut filler, clichés, unsupported attributions and stock AI phrasing. Keep the concrete details, meaning and tone, and return only the revised text.

**Example** — “It is important to note that the build took eight minutes.”

**Check** — “The build took eight minutes.”

## Evidence and limits

In Study 083, on six fictional projects run twice, native Codex passed 0 of 12 attempts when key owner information was withheld and 12 of 12 when supplied. Asking through challenge-me also reached 12 of 12. Supplying known facts directly took fewer tokens.

In Study 091, native Codex passed 8 of 12 attempts and a thinking-partner prototype passed 9 of 12 at 31% more tokens. One project reversed the ranking when omitted.

In Study 093, native Codex and an earlier `think-with-me` prompt both passed all six final tasks. All six transfer tasks also passed without a prior lesson. These studies predate the current skill and prompt.

These are historical comparisons. This portable collection does not include the original trials or graders. Equivalent performance of the short and full forms, improvements for every entry and lasting human learning remain unverified. For a learning check, try the method unaided on a different problem and compare against a known good result.
