# Getting started with AgentCompany

Start with a piece of work you actually need to finish. Tell the assistant
what someone should be able to do with the result. If you aren't sure yet,
share the part that's bothering you.

## Try one conversation

This example comes from a software purchase discussion. The wording is
reconstructed. Try the first message in any chat, then add the next one.

> I'm preparing a buying plan for team review. We need eight software
> seats. I'm thinking of three premium and five standard. What might I
> have missed?

**Check the advice.** Can you tell who needs the premium features and
why? A neat cost table can still price the wrong mix. A useful answer
gives you a way to test the split, such as asking which recurring job
each person couldn't do on the standard plan.

> The budget is still pending. Today's meeting is only to check the
> proposed allocation. Give me one opening sentence for the team.

**Check the sentence.** “Before we request funding, could you check
whether the proposed three premium and five standard seats match the
work your team needs to do?” The team can answer that question without
authorizing a purchase.

If that gets you ready for the meeting, stop here. To practice, try
“Now the team has confirmed the split and I need the director to approve
funding. Let me write the opening first, then tell me what my wording
asks the director to do.” [Compare your opening](best-practices.md#before-you-write-the-email).

## Choose by what you need

Say it in your own words. Each link opens a prompt you can copy into
any chat. In Codex you can also [install a skill](../README.md#optional-codex-setup).
If the assistant misses your intent, name the installed skill, for
example `$express`, and say what you want back.

| When you're stuck | Try saying | Skill |
| --- | --- | --- |
| A proposal sounds right too quickly | “Which fact could change your recommendation?” | [think](../PROMPTS.md#think) |
| Two terms suggest different actions | “Does ‘funded’ mean we can place the order?” | [terminology](../PROMPTS.md#terminology) |
| You have a draft | “Will this sound like a request for approval? Feedback only.” | [express](../PROMPTS.md#express) |
| Someone else will do the work | “Turn our decision into a task a colleague can deliver and I can check.” | [task-writer](../PROMPTS.md#task-writer) |
| Someone else will resume the work | “What has passed, what's still open and where should they start?” | [wrap-up](../PROMPTS.md#wrap-up) |
| You want to do it yourself next time | “Here's my attempt. Which clue did I miss? Let me try again.” | [teach-me](../PROMPTS.md#teach-me) |
| A correction could help on another project | “What should we check earlier next time? When would that check mislead us?” | [capture](../PROMPTS.md#capture) |

Curious about a topic you wouldn't have thought to ask about? The
experimental [expand-my-horizons](../lab/expand-my-horizons/README.md)
offers a short article connected to your interests.

## Keep control of the work

- **Only need a small fix?** “Just correct the spelling.” A normal
  `express` edit includes a translation. “Just the revised text” keeps
  the answer to one version.
- **Still exploring?** “Keep the draft in chat.” Approving a task can
  save it where permitted. Authorizing execution is a separate decision.
- **Missing context?** Share the relevant excerpt you can disclose.
  A prompt alone gives no access to another chat. For a private
  reflection, say “Keep this in chat. Don’t save a note.”

Next, try [a case where the obvious fix could make things worse](best-practices.md#before-you-try-again)
or practice [on one sheet of paper](daily-work.md) without an assistant.
