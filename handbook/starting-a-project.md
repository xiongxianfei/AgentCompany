# Start a project

**What should someone be able to do the first time they use this?** Describe the last time they tried, what they had and where they got stuck. For a new idea, picture the first occasion. A rough example is enough.

Try the [start-project prompt](../PROMPTS.md#start-project) with your example. Say how far to go. “Show me a draft here” keeps work in chat. “In this folder, make the tool and run it on the sample” asks for a working result. If the job is clear, ask for it directly.

## Would a perfect solution help?

Imagine your choir wants a practice app. “We keep missing the last chorus” could mean two things. Do the singers lose their place in the recording or come in late even when they find it? Ask what happened last time. Here's the answer.

> We jump straight to the first word and miss it. In Tuesday’s uncut recording, the first chorus starts at 1:12 and the last at 3:08. We need four seconds to take a breath and hear our pitch before coming in. Our player can jump to a time. What can we try tonight? Give me something I can send to the singers. Leave the recording alone.

**What would you send?** Try it before reading on.

Here’s one message they could use tonight.

> **Tuesday rehearsal · Uncut recording** — For the first chorus, start playback at **1:08** and sing at **1:12**. For the last, start at **3:04** and sing at **3:08**.

The singer needs the lead-in. An index that lands exactly on the right words can still make them late. Give a singer just the message and the recording. Can they sing the last chorus on cue without your help?

**Try it yourself.** The editor cuts ten seconds between the choruses. Which times change?

<details>
<summary>Check your call</summary>

Keep the first cue. For the last chorus, start at **2:54** to sing at **2:58**. Label the new message for the edited recording. The original cue still works on the uncut version.

</details>

You can check the arithmetic here. You need the recording to hear whether the lead-in includes the pitch, and a singer to test the entrance.

## Is there more to do?

If tonight’s message solves the problem, stop. Otherwise [test what could change your decision](https://www.gov.uk/service-manual/agile-delivery/how-the-alpha-phase-works).

- **Too many times to remember?** Look for named markers in the player people already use. A choir leader using Audacity can [import point labels](https://manual.audacityteam.org/man/importing_and_exporting_labels.html) at 68 and 184 seconds in the uncut recording. Check whether singers can use those marks in their own player before depending on them.
- **Will it work here?** If singers need to practice on the train without reception, try reopening the downloaded recording and finding the last cue offline. An online demo leaves that step untested.
- **Is it worth doing every week?** Leave the usual recording available. At the next rehearsal ask singers to show you how they found their entrance. Separate people who chose their old method from those who never saw the cues or had no chance to practice. Praise alone won't tell you whether to keep preparing them.

## What happened last time?

A tool library is considering a live calendar because riders leave empty-handed. Before building it, ask what happened on the last trip. If nobody knows, try this anonymous desk slip with permission. Leave gaps unknown.

> What made the rider set out? ___ · Pickup status when they left and how we know ___ · What prevented collection? ___

An offer mistaken for a booking calls for a clearer notice. Try “Saturday offered. Wait for confirmation before travelling.” Change the status to confirmed and check that the reader now knows when to go. Someone who understood the offer and stopped by anyway gives little reason to rewrite it. If staff confirmed a drill still on loan, check returns before promising pickup. A sheet marked “confirmed” today cannot establish what the rider knew yesterday.

**Would people switch?** Offer the calendar alongside the usual option. With permission to count anonymously, mark one line per visit.

> First set aside visits where an option was unavailable or the choice was never offered. Otherwise mark declined, choice unknown, or the chosen option alongside its result (unaided, helped, unfinished or unknown).

Three calendar users and three successful pickups could describe entirely different people. A first-time user can show uptake, but only someone who used the old method can show a switch. Leave prior use unknown unless established.

## Start from existing work

In `20261225-notes`, a sheet of paper divided into **Target**, **Inbox** and **Resume** already worked well for the writer. The open question was what to carry into a searchable monthly file. A shorter draft had dropped a useful idea. Copying every line would make the evening review harder to sustain.

Try this reconstructed request.

> Help me start 20261225-notes. It's Friday, 25 December 2026. I want to find useful ideas later without copying my whole paper page. Today I wondered whether AI could spot repeated problems without counting weekly recaps twice, and whether Notes could show how to start another project. I haven’t committed to either. At my next daily review I want to check what I remember before looking at the paper. Show me a first entry in plain Markdown here. Use only these details.

A first entry could look like this.

```markdown
## 2026-12-25 Fri

### Open ideas

- Could AI detect recurring problems without counting the same incident again in a weekly recap?
- Could Notes show how to start another project?

### Next

- At the next daily review, recall the day before looking at the paper.
```

An idea can be worth saving without becoming an assignment. Keeping the questions apart from the next action makes that distinction visible in the file.

## Check the result

Copy just the Markdown entry. Close the chat. Can a reader recover both ideas, tell that neither was chosen and know when to try the recall check? A deadline in the assistant’s commentary disappears when you copy the entry. Try three changes.

- **Lose one idea.** Replace the second idea with a paraphrase of the first. Two bullets still look complete. Can the reader still find the idea about starting a project?
- **Move the action.** Change “at the next daily review” to “next week.” If the writer reviews tonight, the new date can cause a missed check.
- **Change one fact.** Suppose the writer now agrees to prepare the project example on Monday. Preserve the other idea as an option and make Monday’s commitment visible.

A draft passing these checks establishes what the text preserves. To find out whether a heading helps in practice, recall the day unaided, scan the headings, then check the paper. Note which step brought a useful detail back. At the weekly review, see whether you wanted that detail again. On a quiet day, check that you can stop after a single line.

## Leave a way back in

If someone will face the choice again, keep an example that would help them make it. Reuse the README or an existing test.

For software, choose a second input that makes a convincing mistake visible. Suppose a report shows 13 plays on one display and 8 on another. Swap the counts in a test copy and run the command again. The total stays at 21 even if the tool just repeats yesterday’s report. Check each display.

In `20261225-notes`, three templates share one worked example in `examples/2026-12.md`. A weekly review once omitted a moment the monthly review recovered from the daily entry. Reading only weekly summaries would lose it. That’s a reason to keep a path back to the day.

Notes keeps the writer’s priorities in `docs/PRODUCT.md`, design choices in `docs/DESIGN.md`, [privacy boundaries](../SECURITY.md#what-we-protect) in `docs/SECURITY.md` and checks awaiting real use in `docs/VALIDATION.md`. This draws on [Boris Cherny’s experiment with shared guidance](https://x.com/bcherny/status/2135821797371326959) and [OpenAI’s use of short instructions pointing to project knowledge](https://openai.com/index/harness-engineering/). In a small project, a few lines can be enough.

> Keep quiet days quick. Allow blank headings. Try a one-line day and a day with two open ideas. Use fictional examples. Keep personal entries outside the project.

When working with files, open the intended folder and [check the active instructions](../README.md#optional-codex-setup). AgentCompany’s own root instructions are for maintaining this repository. The [portable guidance](../native/AGENTS.md) is optional. Say what to save and what to leave untouched.

Start a fresh chat with only what you saved. “What can I use now, which choice is still open and how would you check it?” Fix any missing clue at its source. As tools improve, [retest any workaround](../docs/DESIGN.md#design-for-model-evolution).

If you only need to [weigh a decision](../PROMPTS.md#think), [assign work](../PROMPTS.md#task-writer) or [save a lesson](../PROMPTS.md#capture), ask for that directly.
