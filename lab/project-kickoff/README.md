# Project Kickoff

**Experimental · Simplification proposed on 26 December 2026.** Start with the [start-project prompt](https://github.com/xiongxianfei/AgentCompany/blob/main/PROMPTS.md#start-project). Keep the examples below for decisions a first draft can miss. The [skill](SKILL.md) remains available for comparison while the catalog links to it.

## Try it

For a quick comparison, paste this shorter prompt and add your request.

```text
Help me get one result I can use now. If the choice is open, try what already exists. Ask me directly if a missing fact would change what we try. Could my idea work perfectly and still leave me stuck? Give me a way to find out. Keep advice in chat. Honor the full scope I request, permissions and required reviews.
```

For this fictional case, omit the skill name in ordinary chat or when using a prompt.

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

## Which guide worked?

Imagine a book fair with six passersby. A new map and the usual directory point to the right stall for *Ferns*. Do visitors ever choose the map and succeed without help? A volunteer may keep anonymous counts only. Both guides are available unless the example says the map is busy. Keep this card with the tally.

Keep 12B hidden. When both guides are free, ask “Want to find Ferns with the map or the directory? You can pass.” If the map is busy, offer just the directory or a pass. Give no hints. Make one anonymous mark per passer in the first matching row.

| At the time of the choice | Tally one outcome |
|---|---|
| No invitation reached them | Missed ___ |
| You cannot tell whether they heard | Unclear contact ___ |
| Only the directory was available | Directory alone got 12B ___ · Other ___ |
| Both free, no guide chosen | Explicit pass ___ · Choice unclear ___ |
| Both free, map first | 12B ___ · Wrong ___ · No solo answer ___ |
| Both free, directory first | 12B ___ · Wrong ___ · No solo answer ___ |

Score the first answer before any help or switch. If they stop, switch or get help before answering, mark “No solo answer” for their first choice. Check for six marks. A freely chosen map success supports trying another title. If several map users get it wrong, check the map and stall labels. Few real choices leave demand open.

**Check** — Give a new volunteer just the card and these two rounds, each with two correct answers.

- One missed the invitation and one declined. Map users answered 12A and 12B. A directory user answered 12A. With the map busy, another directory user answered 12B.
- Two declined. Both map users answered 12A. Two directory users answered 12B, one while the map was busy.

The first round has one unaided map success, the second has none. The same total can hide opposite answers. Directory use when the map was busy tells you little about preference. Each round had six passersby and only four attempts. Wider demand is still unknown.

**Try a harder round.** One visitor gets no invitation. Another may not have heard. One says no. One finds 12B in the directory while the map is busy. One chooses the map but leaves. One chooses the directory, switches to the map and gets 12B. Can you explain why the tally shows one explicit pass and no unaided map success? If all you need is a yes or no and counting is off limits, leave the card aside.

## What would justify keeping it?

In a simulation, one volunteer followed each version’s advice for four library visits. Another saw just the records. With this skill, the reader could tell that two riders had seen offers and only one thought the booking was firm. The tallies from the [previous skill](https://github.com/xiongxianfei/AgentCompany/blob/3bcea4b28c0586d6f280d2a37e3928835e36f21a/lab/project-kickoff/SKILL.md) and both versions of the catalog prompt lost that distinction. Even the new card lost the source of a confirmation. The slip above asks how you know. This was a familiar case, tried once per version.

At a fictional festival, only a direct question got the user’s account of a “broken handoff.” This skill, the catalog prompt and the [previous prompt](https://github.com/xiongxianfei/AgentCompany/blob/3bcea4b28c0586d6f280d2a37e3928835e36f21a/PROMPTS.md#start-project) elicited it on all four tries each. Ordinary chat and the previous skill often offered useful advice but never got the account in four tries each. A reader used the resulting cards to catch clipped captions or flag late deliveries. The short prompt above worked on both its tries too.

These were fresh Codex sessions with explicit instructions. Another exchange costs attention. Benefits for people and the convenience of installation remain untested.

Try a new request in separate chats with no guidance, the catalog prompt and this skill. Can someone use just the result again when the facts change? Count unnecessary questions and repairs. A typo should still get just the correction. Keep the simplest approach that works reliably.
