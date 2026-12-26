# Project Kickoff

**Experimental.** Try this when you know roughly what you want to improve but haven't chosen the first thing to make. The [start-project prompt](https://github.com/xiongxianfei/AgentCompany/blob/main/PROMPTS.md#start-project) needs no installation. For repeated use, copy this folder to a skill directory and call the [skill](SKILL.md) by name. It works on its own.

## Try it

For a quick comparison, paste this shorter prompt and add your request.

```text
Help me get one result I can use now. If the choice is open, try what already exists. Ask me directly if a missing fact would change what we try. Could my idea work perfectly and still leave me stuck? Give me a way to find out. Keep advice in chat. Honor the full scope I request, permissions and required reviews.
```

Try this fictional case with the skill. For a prompt or an ordinary chat, omit the skill name.

```text
$project-kickoff People cycle to our tool library and leave empty-handed. I'm tempted to build a live calendar. We already have a sheet with requests, offers and confirmed pickups. I have one volunteer at the desk on Saturday. What should we try first? Show me something the volunteer can use. Keep it in chat. No names, messages or changes to the sheet.
```

**Where did the trip go wrong?** Ask about the last failed pickup. If nobody knows, here's one possible desk slip.

> For each unsuccessful pickup, ask “What made you decide to come today?” Record one anonymous line. Skip personal details. Mark gaps unknown.
>
> What they expected and why ___ · Status at departure and how you know ___ · What stopped collection ___

Give another volunteer just the lines. Could they tell what to try next?

- A rider read Saturday's offer as a booking. Try a clearer notice. Show it to someone on its own. When would they travel? They should wait for confirmation on an offer and know when to travel once pickup is confirmed.
- A rider knew it was an offer and stopped in while nearby. That visit gives little reason to rewrite the notice.
- The owner confirmed before the rider left, but the drill was still on loan. Check how staff establish that a tool is back before promising it.
- The sheet says “confirmed” now. Nobody knows when that changed. Leave the earlier status open.

A calendar displaying every date correctly could leave all those situations unchanged. One shift can suggest a cause to check. It leaves out people who stayed home. If the current process works, stop there.

## What would justify keeping it?

In a simulation, one volunteer followed each version’s advice for four library visits. Another saw just the records. With this skill, the reader could tell that two riders had seen offers and only one thought the booking was firm. The tallies from the [previous skill](https://github.com/xiongxianfei/AgentCompany/blob/3bcea4b28c0586d6f280d2a37e3928835e36f21a/lab/project-kickoff/SKILL.md) and both versions of the catalog prompt lost that distinction. Even the new card lost the source of a confirmation. The slip above asks how you know. This was a familiar case, tried once per version.

At a fictional festival, only a direct question got the user’s account of a “broken handoff.” This skill, the catalog prompt and the [previous prompt](https://github.com/xiongxianfei/AgentCompany/blob/3bcea4b28c0586d6f280d2a37e3928835e36f21a/PROMPTS.md#start-project) elicited it on all four tries each. Ordinary chat and the previous skill often offered useful advice but never got the account in four tries each. A reader used the resulting cards to catch clipped captions or flag late deliveries. The short prompt above worked on both its tries too.

These were fresh Codex sessions with explicit instructions. Another exchange costs attention. Benefits for people and the convenience of installation remain untested.

Try a new request in separate chats with no guidance, the catalog prompt and this skill. Can someone use just the result again when the facts change? Count unnecessary questions and repairs. A typo should still get just the correction. Keep the simplest approach that works reliably.
