# AgentCompany

AgentCompany helps people aim for expert-quality work on the first attempt and build judgment they can use again.

Start with ordinary chat for routine work. For a recurring need, [choose a recommended prompt](PROMPTS.md) or use its linked skill. To try a new idea, visit the [experimental Lab](#experimental-lab).

## Recommended skills

| What you want to do | Optional Codex skill |
|---|---|
| Examine an uncertain decision, find alternatives or practice your judgment | [think](skills/think/SKILL.md) · Slow Thinking |
| Express a request precisely and understand key terms | [terminology](skills/terminology/SKILL.md) |
| Agree on scope and how to check delivery | [task-writer](skills/task-writer/SKILL.md) |
| Learn a method you can use independently | [teach-me](skills/teach-me/SKILL.md) |
| Improve a draft and learn from the edits | [editor](skills/editor/SKILL.md) |
| Capture decisions, open issues and the next action | [wrap-up](skills/wrap-up/SKILL.md) |

All nine [recommended prompts](PROMPTS.md) work without installation. Three are prompt only — `step-back`, `handoff` and `unslop`. Recommendations describe when each tool is useful. See [evidence and limits](PROMPTS.md#evidence-and-limits) for what has been tested.

Try `$think Eight people need access. Should we buy eight subscriptions?` It checks whether existing seats can be reassigned, what evidence supports the count and what would change the recommendation. A single decisive check may be enough.

When someone else needs to act on your findings, try `$think Give me a short research handoff for the budget owner using these notes.` The [optional questions](skills/think/references/research.md#research-handoff) help connect evidence to the decision. A short answer can cover several questions. You can use existing notes without starting another agent.

Use [decision lessons](skills/think/references/knowledge.md) for approvals, capacity, metrics and process changes, [research choices](skills/think/references/research.md) for difficult lookups and [worked methods](skills/think/references/methods.md) to test claims and analogies. Load only what helps.

Add “Let me reason first” or “Challenge me” to practice. It asks one question at a time, offers hints if needed and steps back as you take the lead. Say “Give me your view” at any point for a recommendation.

## Experimental Lab

The Lab preserves ideas you can try, the reasoning behind them and what happened when we tested them. Try a prompt directly or install its skill separately. The recommended skills work without the Lab.

**[Capture](lab/capture/README.md)** · [Short prompt](lab/capture/README.md#try-it) · [Installable skill](lab/capture/SKILL.md)

Turn an example from another project or a change in results into a lesson to try again. Start with `$capture What changed between these two attempts?` Review the lesson in chat, ask to save it locally or request a sanitized issue draft. Neither version has been benchmarked.

**[Search and Innovation](lab/search-and-innovation/README.md)** · [Short prompt](lab/search-and-innovation/README.md#try-it) · [Installable skill](lab/search-and-innovation/SKILL.md)

Try it when you suspect someone has solved your problem under a different name. An earlier prompt surfaced an existing tool in one case. The revised prompt and skill explore multilingual search and optional delegation. Both await evaluation.

**[Expand My Horizons](lab/expand-my-horizons/README.md)** · [Short prompt](lab/expand-my-horizons/README.md#try-it) · [Installable skill](lab/expand-my-horizons/SKILL.md)

Discover a concept connected to your work in a short article. The skill adapts to feedback you provide. It produces one article per request. Daily delivery needs a separate schedule. Learning gains are unverified.

## Optional Codex setup

1. Check both `.agents/skills` and `.codex/skills` under your home directory first. Keep customized versions and avoid duplicates. Copy a complete folder from [skills](skills/) or a single experimental folder from [lab](lab/) into `%USERPROFILE%\.agents\skills` on Windows or `~/.agents/skills` in WSL.
2. Start a fresh session and select the skill by name, for example `$think` or `$expand-my-horizons`. Installed skills can also be selected automatically.
3. For continuing projects, merge [the portable instructions](native/AGENTS.md) into your project rules without weakening local restrictions. They request outcome checks and preserve decisions and review boundaries. Instructions guide behavior and cannot guarantee compliance.

**Upgrading** — `think` replaces `thought-partner` and the earlier `think-with-me` and `challenge-me` skills. Update saved requests to use `$think`. Before copying, move the previous unmodified folders you intend to replace or retire to a backup outside both skill directories. Record their original locations. Keep personal variants in place. Check that a fresh session lists each selected skill once. To roll back, set the new copies aside, return the originals to their recorded locations and check again in a fresh session.

## Maintenance and reporting

The maintainer, [xiongxianfei](https://github.com/xiongxianfei), reviews changes, checks compatibility and licensing, and publishes updates. Use GitHub issues for ordinary feedback. Follow [private reporting instructions](SECURITY.md) for sensitive concerns.

## Contributing

For a Lab idea, include a short prompt and an installable skill. Explain the problem and record benefits, failures, costs and an open question. Provide a small fictional example, the expected result and a case where the change should have no effect. Keep personal records private. Run `python -B -m unittest discover -s tests` with Python 3.11 or later. The offline checks cover structure, references and instructions. They do not run a model or reproduce the historical comparisons.

## Licensing

All recommended skills, Lab skills and short prompts are licensed under [Apache-2.0](LICENSE). When redistributing a single skill, include the root license and mark any files you modified.

This edition includes work by xiongxianfei originally published in [Skillsmith](https://github.com/xiongxianfei/skillsmith/tree/ae71fc8cbb0680db3289d2341b7b8ebf05803971).
