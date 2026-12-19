# Choose a recommended prompt

If you know what to ask and how to check the answer, ask directly. Otherwise copy one of the nine recommended prompts and add your material. Six have an optional skill for repeated use. A prompt grants no access to files or other chats.

Use **think** for slow thinking when the obvious answer deserves a closer look. Say “Let me reason first” to practice your judgment or “Give me your view” for advice. Use **teach-me** to learn a method you can repeat.

The experimental Lab offers three more options.

- [Capture](lab/capture/README.md#try-it) ([skill](lab/capture/SKILL.md)) to learn from an example or compare attempts for future reuse.
- [Search and Innovation](lab/search-and-innovation/README.md#try-it) ([skill](lab/search-and-innovation/SKILL.md)) to find existing solutions.
- [Expand My Horizons](lab/expand-my-horizons/README.md#try-it) ([skill](lab/expand-my-horizons/SKILL.md)) to discover what to learn next.

## Think through a decision

### I need to work through an idea or test my judgment · [`think`](skills/think/SKILL.md)

> Identify the real decision and respect settled choices. Match checks to the stakes. Challenge assumptions, compare the strongest alternative and check whether the metric reflects the goal. Start with available records. Investigate gaps before asking for input only I can give. Search across fields or languages when useful. Verify decisive claims at the source, independently check key calculations and examples, and flag uncertainty. Cite findings where you use them. When handing off research, explain why the finding applies, its limits and what changes. Use past lessons only where they fit. If options fall short, adapt an idea from another field, explain its limits and suggest a small test. Give your independent view, what could change it and a reusable lesson. Reconsider as we learn. For “challenge me” or “let me reason first,” ask one open question at a time and wait. Offer hints, then step back. Give advice on request.

**Example** — “I’m sure we need eight new subscriptions. Eight people need access at $30 per seat per month. What funding should I request?”

**Check** — Look for seats that can be reassigned before asking. With three available, request five new seats at $150 per month. Confidence alone leaves that figure unchanged. If records show two of those three are reserved, revise the request to seven at $210. For “Let me reason first,” ask one question such as “What determines how many new seats you need?” and wait. Give the recommendation when asked.

The prompt works on its own. For a [research handoff](skills/think/references/research.md#research-handoff), try “Give the budget owner a short explanation of which records support the seat count and what would change it.” The skill also has optional [decision lessons](skills/think/references/knowledge.md) and [worked methods](skills/think/references/methods.md).

### I know what I mean but struggle to express it · [`terminology`](skills/terminology/SKILL.md)

> Quote my request and give me a copyable rewrite that preserves my intent, constraints, numbers and uncertainty. Explain useful terms plainly and show what they change. Check disputed meanings against project usage or authoritative domain sources. If two meanings lead to different work, show both and wait for my choice. Leave the task unsolved.

**Example** — “Check whether we have the budget to buy eight seats.”

**Check** — You can distinguish checking available funds from checking permission to spend. The wording keeps eight seats and assumes neither answer.

### We keep trying the same thing · `step-back` (prompt only)

> Set aside our current solution. Restate the goal and separate real constraints from assumptions our failed attempts share. Find a genuinely different approach, including existing solutions. Design the smallest test that distinguishes the options. Run it only when authorized and feasible. Explain how the evidence should guide us.

**Example** — “Three reminders failed to improve attendance. Suggest a way to find out why.”

**Check** — The test distinguishes missed invitations from scheduling conflicts. If people saw the invitation but could not attend, try a different time. No invitations are sent.

## Agree on work or learn a method

### We need to agree on what to do · [`task-writer`](skills/task-writer/SKILL.md)

> Conclude our discussion with a recommendation and a brief covering the goal, inputs and versions, constraints, deliverables, required approach and acceptance checks. Separate decisions and reasons from open choices. Distinguish requirements from assumptions and name a check for any uncertainty that could change feasibility. State what approval covers and wait for my approval. When I authorize execution, do the agreed work, run the checks and record results within scope.

**Example** — “I said page two, but reconciliation needs the full filtered month. Use sample v2. Local work only.”

**Check** — The brief explains what changed from a page-only export. After authorization, the check compares the exported rows with all matching rows in v2. Deployment stays outside scope.

### I want to do this myself next time · [`teach-me`](skills/teach-me/SKILL.md)

> Teach me from our actual work at my level. Explain the underlying idea, the decisive choice and how to check my result. Change one condition and let me recall the rule and try before giving hints. Use my reasoning to diagnose mistakes. Reduce help as I improve and check transfer to a new setting. Skip practice for a simple explanation, a walkthrough or demonstrated mastery.

**Example** — “I know how to compare monthly prices. Use our quotes to teach me how contract length affects the choice.”

**Check** — You try a six-month project before seeing the answer. If you prorate a nonrefundable annual fee, the feedback explains why the full commitment matters.

## Improve a draft

### I want a stronger draft and a writing lesson · [`editor`](skills/editor/SKILL.md)

> Make my draft as effective as possible for its audience and purpose. Open with what the reader needs to act or understand. Check what the opening alone might imply. Restructure freely while preserving my intent, voice, facts, commitments and uncertainty. Default to natural English and Chinese versions. Follow my language and format requests. For translation only, return just the translation. Unless I ask for text alone, explain key edits and translation choices through before-and-after examples from my draft. Name useful techniques, show when to reuse them and distinguish corrections from style preferences.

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

In Study 095, an earlier Socratic prompt let the user reason first in six of six trials. There was no clear winner on final advice. The merged skill keeps this option and the guidance to [investigate before asking](lab/search-and-innovation/README.md#when-the-assistant-asked-too-soon).

In Study 105, native Codex and a separate combined instruction each passed 32 of 32 checks. Two of eight decisions still needed input. Both advised the team to check later. Neither asked the user directly.

Studies 106–108 tested an earlier `thought-partner` skill. Extra reasoning steps showed no reliable advantage over that version. Study 108 found no contradictions in 38 main decisions by native Sol High. These tests left little room to measure improvement. They did not test the current optional references.

Studies 109–110 compared ways to organize research. One final answer repeated a researcher's counting error. Others kept useful advice but lost the link between specific findings and their sources. These observations motivated the optional research handoff. Neither study tested this revision.

The latest revisions to the skills and prompts have not been benchmarked. These are historical comparisons. This portable collection does not include the original trials or graders. Equivalent performance of the short and full forms, improvements for every entry and lasting human learning remain unverified. For a learning check, try the method unaided on a different problem and compare against a known good result.
