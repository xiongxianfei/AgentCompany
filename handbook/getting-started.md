# Getting started with AgentCompany

Start with a piece of work you actually need to finish. Tell the assistant what someone should be able to do with the result. If you aren't sure yet, share the part that's bothering you.

## Try one conversation

This example comes from a software purchase discussion. The wording is reconstructed. Try the first message in any chat, then add the next one.

> I'm preparing a buying plan for team review. We need eight software seats. I'm thinking of three premium and five standard. What might I have missed?

**Check the advice.** Can you tell who needs the premium features and why? A neat cost table can still price the wrong mix. A useful answer gives you a way to test the split, such as asking which recurring job each person couldn't do on the standard plan.

> The budget is still pending. Today's meeting is only to check the proposed allocation. Give me one opening sentence for the team.

**Check the sentence.** “Before we request funding, could you check whether the proposed three premium and five standard seats match the work your team needs to do?” The team can answer that question without authorizing a purchase.

If that gets you ready for the meeting, stop here. To practice, try “Now the team has confirmed the split and I need the director to approve funding. Let me write the opening first, then tell me what my wording asks the director to do.” [Compare the feedback and approval examples](best-practices.md).

Starting a project? Try the [start-project prompt](../PROMPTS.md#start-project) with your goal and one example. [Follow a paper journal into Markdown](starting-a-project.md) to see what to preserve and how to check it.

## Choose by what you need

Say it in your own words. You can copy the prompts into any chat. In Codex you can also [install a skill](../README.md#optional-codex-setup). If the assistant misses your intent, name the installed skill, for example `$express`, and say what you want back.

| When you're stuck | Try saying | Start here |
| --- | --- | --- |
| A proposal sounds right too quickly | “Which fact could change your recommendation?” | [think](../PROMPTS.md#think) |
| You need better wording | “Help me ask about the budget.” | [Choose by intent](#help-with-wording) |
| Someone else will do the work | “Draft a brief for a colleague. We agreed on the goal. Leave the method open.” | [task-writer](../PROMPTS.md#task-writer) |
| You're combining work from several assistants | “Take over the files in this folder. Finish the pack for review. Leave sending to me.” | [take-over](../PROMPTS.md#take-over) |
| Someone else will resume the work | “What has passed, what's still open and where should they start?” | [wrap-up](../PROMPTS.md#wrap-up) |
| You want to do it yourself next time | “Here's my attempt. Which clue did I miss? Let me try again.” | [teach-me](../PROMPTS.md#teach-me) |
| A correction could help on another project | “What should we check earlier next time? When would that check mislead us?” | [capture](../PROMPTS.md#capture) |

Curious about a topic you wouldn't have thought to ask about? The experimental [expand-my-horizons](../lab/expand-my-horizons/README.md) offers a short article connected to your interests.

## Help with wording

Tell the assistant what the reader should do. You can use the same rough phrase for either job.

- **Make the question precise.** “By ‘check the budget’ I mean permission to spend. Just give me the question.” → “Are we authorized to spend this amount?” Try [terminology](../PROMPTS.md#terminology).
- **Edit the message.** “Polish ‘check the budget’ for a colleague. I need feedback only, by Friday. Just the English sentence.” → “Please send your feedback on the budget by Friday.” Try [express](../PROMPTS.md#express).

## Keep control of the work

- **Only need the wording?** `terminology` normally shows what you wrote, a rewrite and a short lesson you can use again. Say “Just the rewrite” to get the sentence alone.
- **Only need a small fix?** “Just correct the spelling.” A normal `express` edit includes a translation. “Just the revised text” keeps the answer to one version.
- **Still exploring?** “Keep the draft in chat.” Approving a task can save it where permitted. Authorizing execution is a separate decision.
- **Missing context?** Share the relevant excerpt you can disclose. A prompt alone gives no access to another chat. For a private reflection, say “Keep this in chat. Don’t save a note.”

Next, [find a phrase you use at work](best-practices.md) or practice [on one sheet of paper](daily-work.md) without an assistant.
