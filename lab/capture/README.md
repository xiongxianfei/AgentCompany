# Capture

**Experimental · Skill and short prompt awaiting comparison**

Use this when you see something worth trying again, even if you cannot yet explain why it worked. A link, an example or two attempts are enough to start.

## Try it

Paste this prompt with your example, or install the [skill](SKILL.md) by copying the `capture` folder into `~/.agents/skills/` after checking for an existing copy. Start a fresh session to use it by name.

> Capture what is valuable in this example or experience. Identify what worked, what changed, why it may have worked and where it could apply or fail. Preserve the decisive evidence and distinguish observations from conclusions. Check whether we already possess this knowledge. Suggest the simplest way to reuse it or improve AgentCompany. Preserve unverified ideas as candidates. Obtain permission before saving or sharing anything.

```text
$capture Our first report showed a 12% drop in orders. A reviewer
noticed that the last day was incomplete. Comparing the same hours
in both weeks showed a 2% drop. What should we carry forward?
```

**Example response to this fictional case**

### Check the reporting window before explaining a trend

The two report versions give different estimates. Comparing the same hours reduced the apparent drop from 12% to 2%. Check the cutoff and time zone before comparing periods. Matching hours still leaves differences such as holidays unexplained. Try a test with one incomplete day and another with two complete days.

## Keep it or contribute it

The skill starts in chat. To keep a private Markdown note, ask “Save this lesson locally.” The default is `~/.agent-company/captures/<topic>.md` on the machine running the skill. You can specify another private location. A note is available when you point to it later. There is no background collection or automatic recall.

To propose an improvement, ask “Draft an AgentCompany issue using a fictional example.” Review the exact text before deciding whether to share it through [GitHub Issues](https://github.com/xiongxianfei/AgentCompany/issues). Saving locally does not authorize posting. Keep sensitive reports out of public issues.

**Example issue draft — Check partial periods in trend comparisons**

In a fictional shop, comparing a partial week with a complete week exaggerates a decline in orders. Consider a worked example in `think` showing when to compare matching hours. Test it on two reports. Flag the incomplete period in the first and accept the matching periods in the second without asking for more data.

## Why try it?

[Claudeception](https://github.com/blader/Claudeception) looks for discoveries that could help on a later task. [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin/blob/main/docs/guides/ce-compound.md) considers whether a test, rule or written lesson would prevent a repeat. Here a useful observation can remain a candidate while the cause is uncertain.

**External example** — A project catches inconsistent totals with a test. Credit its example and consider the same check where the inputs and arithmetic are known. A passing sum cannot establish that the team selected the right contract.

**Already covered** — An internal review email became clearer after the writer stopped asking the reviewer to approve funding. Check the existing “Review or approval?” lesson in `think`. A clearer draft alone gives no evidence that funding was approved.

**Skip capture** — A routine spelling correction needs no new practice. An impressive example from a team with live data may also be irrelevant to a team that only receives weekly exports.

## What remains open

Extra notes take time to review. A successful second attempt can also hide changes in the input, audience or workload. Neither version has been benchmarked. Compare a direct request, the prompt and the skill on the same examples. Test the lesson on unfamiliar work where it fits and where it should be ignored. Track repeated errors, inappropriate reuse, human attention, cost and latency.
