# AgentCompany

AgentCompany helps people aim for expert-quality work on the first attempt and build judgment they can use again.

**[Choose a prompt](PROMPTS.md)** by the situation you recognize. All ten prompts can be pasted directly into chat. Seven also have an optional Codex skill for repeated use.

For example, try [think-with-me](PROMPTS.md#think-through-a-decision) when a team asks for more subscriptions. If unused seats turn up, the next decision may be how to reassign them. Compare the access each person needs with what those seats provide before recommending another purchase.

Try [`$challenge-me`](skills/challenge-me/SKILL.md) with “We need more seats because access requests rose.” It asks one question at a time so you can test your own assumptions. If you get stuck, it offers a hint or example, then steps back as you take the lead. Ask for a recommendation at any time for direct advice.

Choose [teach-me](skills/teach-me/SKILL.md) to learn a method and try it on another case.

## Optional Codex setup

1. Check both `.agents/skills` and `.codex/skills` under your home directory first. Keep customized versions and avoid duplicates. Copy a complete folder from [skills](skills/) into `%USERPROFILE%\.agents\skills` on Windows or `~/.agents/skills` in WSL.
2. Start a fresh session and select the skill by name, for example `$challenge-me`. Use the [catalog](PROMPTS.md) for `step-back`, `handoff` and `unslop`. These three are now prompts only.
3. For continuing projects, merge [the portable instructions](native/AGENTS.md) into your project rules without weakening local restrictions. They request outcome checks and preserve decisions and review boundaries. Instructions guide behavior and cannot guarantee compliance.

**Upgrading from ten skills** — Before copying, move the previous unmodified folders you intend to replace or retire to a backup outside both skill directories. Record their original locations. Keep personal variants in place. Check that a fresh session lists each selected skill once. To roll back, set the new copies aside, return the originals to their recorded locations and check again in a fresh session.

Use ordinary chat for routine tasks. No agent team, launcher or history database is required. The [catalog](PROMPTS.md#evidence-and-limits) explains the limits of the evidence.

## Maintenance and reporting

The maintainer, [xiongxianfei](https://github.com/xiongxianfei), reviews changes, checks compatibility and licensing, and publishes updates. Use GitHub issues for ordinary feedback. Follow [private reporting instructions](SECURITY.md) for sensitive concerns.

## Contributing

Provide a small fictional example, the expected result and a case where the change should have no effect. Keep personal records private. Run `python -B -m unittest discover -s tests` with Python 3.11 or later. The offline checks cover structure, references and instructions. They do not run a model or reproduce the historical comparisons.

## Licensing

Five skills are modified versions of [Skillsmith](https://github.com/xiongxianfei/skillsmith/tree/ae71fc8cbb0680db3289d2341b7b8ebf05803971) under the [MIT license](skills/LICENSE). Keep the copyright and permission notice with `challenge-me`, `editor`, `task-writer`, `teach-me` and `wrap-up` when redistributing them. The portable export includes a copy in each folder.

The rest of AgentCompany, including `terminology`, `think-with-me` and the prompt catalog, uses [Apache-2.0](LICENSE). Include the applicable license with any redistribution and mark modified Apache-licensed files.
