# AgentCompany

AgentCompany helps people aim for expert-quality work on the first attempt and build judgment they can use again.

Start with ordinary chat for routine work. For a recurring need, [choose a recommended prompt](PROMPTS.md) or use its linked skill. To try an idea with mixed evidence, visit the [experimental Lab](#experimental-lab).

## Recommended skills

| What you want to do | Optional Codex skill |
|---|---|
| Expand an idea and see what you missed | [think-with-me](skills/think-with-me/SKILL.md) |
| Test your judgment one question at a time | [challenge-me](skills/challenge-me/SKILL.md) |
| Express a request precisely and understand key terms | [terminology](skills/terminology/SKILL.md) |
| Agree on scope and how to check delivery | [task-writer](skills/task-writer/SKILL.md) |
| Learn a method you can use independently | [teach-me](skills/teach-me/SKILL.md) |
| Improve a draft and learn from the edits | [editor](skills/editor/SKILL.md) |
| Capture decisions, open issues and the next action | [wrap-up](skills/wrap-up/SKILL.md) |

All ten [recommended prompts](PROMPTS.md) work without installation. Three are prompt only — `step-back`, `handoff` and `unslop`. Recommendations describe when each tool is useful. See [evidence and limits](PROMPTS.md#evidence-and-limits) for what has been tested.

For example, when a team requests more subscriptions, use `think-with-me` to compare buying seats with reassigning unused ones. Use `challenge-me` if you want to test your own assumption about demand first. It offers hints when needed and steps back as you take the lead. Ask for direct advice at any time.

## Experimental Lab

The Lab preserves ideas you can try, the reasoning behind them and what happened when we tested them. Try a prompt directly or install its skill separately. The recommended skills work without the Lab.

**[Search and Innovation](lab/search-and-innovation/README.md)** · [Short prompt](lab/search-and-innovation/README.md#try-it) · [Installable skill](lab/search-and-innovation/SKILL.md)

Try it when you suspect someone has solved your problem under a different name. The prompt surfaced an existing tool in one case and added research costs in others. The new skill awaits evaluation.

## Optional Codex setup

1. Check both `.agents/skills` and `.codex/skills` under your home directory first. Keep customized versions and avoid duplicates. Copy a complete folder from [skills](skills/) or the optional [search-and-innovation](lab/search-and-innovation/) folder into `%USERPROFILE%\.agents\skills` on Windows or `~/.agents/skills` in WSL.
2. Start a fresh session and select the skill by name, for example `$challenge-me` or `$search-and-innovation`. Installed skills can also be selected automatically.
3. For continuing projects, merge [the portable instructions](native/AGENTS.md) into your project rules without weakening local restrictions. They request outcome checks and preserve decisions and review boundaries. Instructions guide behavior and cannot guarantee compliance.

**Upgrading from ten skills** — Before copying, move the previous unmodified folders you intend to replace or retire to a backup outside both skill directories. Record their original locations. Keep personal variants in place. Check that a fresh session lists each selected skill once. To roll back, set the new copies aside, return the originals to their recorded locations and check again in a fresh session.

## Maintenance and reporting

The maintainer, [xiongxianfei](https://github.com/xiongxianfei), reviews changes, checks compatibility and licensing, and publishes updates. Use GitHub issues for ordinary feedback. Follow [private reporting instructions](SECURITY.md) for sensitive concerns.

## Contributing

For a Lab idea, include a short prompt and an installable skill. Explain the problem and record benefits, failures, costs and an open question. Provide a small fictional example, the expected result and a case where the change should have no effect. Keep personal records private. Run `python -B -m unittest discover -s tests` with Python 3.11 or later. The offline checks cover structure, references and instructions. They do not run a model or reproduce the historical comparisons.

## Licensing

Five skills are modified versions of [Skillsmith](https://github.com/xiongxianfei/skillsmith/tree/ae71fc8cbb0680db3289d2341b7b8ebf05803971) under the [MIT license](skills/LICENSE). Keep the copyright and permission notice with `challenge-me`, `editor`, `task-writer`, `teach-me` and `wrap-up` when redistributing them. The portable export includes a copy in each folder.

The rest of AgentCompany, including `terminology`, `think-with-me`, the prompt catalog and the Lab, uses [Apache-2.0](LICENSE). Include the applicable license with any redistribution and mark modified Apache-licensed files.
