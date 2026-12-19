# Choose a recommended prompt

If you know what to ask and how to check the answer, ask directly. Otherwise copy one of the nine recommended prompts and add your material. Six have an optional skill for repeated use. A prompt grants no access to files or other chats.

Use **think** for slow thinking when the obvious answer deserves a closer look. Say “Let me reason first” to practice your judgment or “Give me your view” for advice. Use **teach-me** to learn a method you can repeat.

The experimental Lab offers two more options.

- [Capture](lab/capture/README.md#try-it) ([skill](lab/capture/SKILL.md)) to learn from an example or compare attempts for future reuse.
- [Expand My Horizons](lab/expand-my-horizons/README.md#try-it) ([skill](lab/expand-my-horizons/SKILL.md)) to discover what to learn next.

## Think through a decision

### I need to test an idea, discover alternatives or practice judgment · [`think`](skills/think/SKILL.md)

> Give your independent view. For “challenge me” or “let me reason first,” ask one neutral question at a time, wait and offer hints as needed. Switch to advice on request. Identify the real decision, respect settled choices and compare the strongest alternative. Check available evidence first. If a gap matters, search across fields or languages for existing solutions and theory. Keep private details out. Reframe failed searches before assuming novelty. Verify decisive claims at the source, recheck calculations and cite findings where used. Ask only for input I can give that changes the choice. If nothing fits, adapt or invent a solution, explain its limits and propose a small test. Share a reusable insight and reconsider as we learn.

**Example** — “I’m sure we need eight new subscriptions. Eight people need access at $30 per seat per month. What funding should I request?”

**Check** — Look for seats that can be reassigned before asking. With three available, request five new seats at $150 per month. Confidence alone leaves that figure unchanged. If records show two of those three are reserved, revise the request to seven at $210. For “Let me reason first,” ask one question such as “What determines how many new seats you need?” and wait. Give the recommendation when asked.

For a stalled search, try “We need to flag duplicate suppliers offline. What could we reuse?” The [worked example](skills/think/references/methods.md#when-you-lack-the-right-search-terms) checks both false matches and missed pairs. For a [research handoff](skills/think/references/research.md#research-handoff), ask which records support the seat count and what would change it. Use [decision lessons](skills/think/references/knowledge.md) when they fit.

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

> Recommend a concise task covering the goal, inputs and versions, constraints, deliverables, any required methods and acceptance checks. Separate decisions and reasons from assumptions and open choices. Name any decisive feasibility check. State what approval covers and wait. Save the task automatically upon approval, within existing permissions. Preserve the approved task description unchanged. Append execution results and verification evidence to the same file. If the agreed scope or acceptance criteria change, create a new task referencing the original. Execute only when authorized. Correct earlier results by appending a new entry.

**Example** — “I said page two, but the CSV needs the full filtered month for reconciliation. Use sample v2. Local work only.”

**Check** — Task approval saves the full-month brief when permitted. Once authorized, compare the export with all matching rows in v2. Append the outcome, including any failed attempt and recovery. Adding XLSX needs a linked task. Deployment stays outside scope.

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

In Study 095, an earlier Socratic prompt let the user reason first in six of six trials. There was no clear winner on final advice. The merged skill keeps this option and the lesson on [investigating before asking](skills/think/references/research.md#when-the-assistant-asked-too-soon).

Study 100A reused human datasets when recruiting volunteers was impractical. Correcting mistakes with help predicted some related math performance but did not generalize to independent news judgments. Check what existing evidence actually measures.

Study 101 gave four research approaches 24/24 checks each. Direct early research used 25% more tokens yet cost an estimated $0.688 versus $0.752 for native. Sequential delegation used 71% more tokens and cost $0.808 (+7.4%, estimated with searches). Cache use affected the ranking. Parallel research was outside this comparison.

Study 102 tested an earlier search prompt in chat and in temporary project instructions. Both passed 24/24 checks across six cases against 23/24 for native, using 65% and 20% more tokens respectively. Both found a reusable supplier matching tool. Accepting the native process suggestion erases the difference. On four matched repeats both passed 16/16 against 15/16 for native. The difference came from comparing offline and live exhibits. The supplier case was not repeated. Neither improvement was confirmed twice.

In Study 103, early research and self-checking each gained four points on six historical decisions. All methods tied on the three repeated cases. In Study 104, the combined instruction and native found and used every target fact on six projects and four repeats.

In Study 105, native Codex and a separate combined instruction each passed 32 of 32 checks. Two of eight decisions still needed input. Both advised the team to check later. Neither asked the user directly.

Studies 106–108 tested an earlier `thought-partner` skill. Extra reasoning steps showed no reliable advantage over that version. Study 108 found no contradictions in 38 main decisions by native Sol High. These tests left little room to measure improvement. They did not test the current optional references.

In Studies 109–110, native research was fastest. Delegation cost less in estimated dollars. One final answer repeated a researcher's counting error. In Study 110 all methods passed 24/24 practical checks, but native linked 10/12 findings to sources compared with 6/12 for a single delegate and 7/12 for parallel research. These results motivated the optional handoff. They establish neither a benefit from this revision nor the originality or field performance of proposed solutions.

The latest revisions to the skills and prompts have not been benchmarked. These are historical comparisons. This portable collection does not include the original trials or graders. Equivalent performance of the short and full forms, improvements for every entry and lasting human learning remain unverified. For a learning check, try the method unaided on a different problem and compare against a known good result.
