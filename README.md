# AgentCompany

AgentCompany helps people aim for expert-quality work on the first attempt and build judgment they can use again.

**[Choose a prompt](PROMPTS.md)** to clarify a decision, plan, learn, resume work or edit a draft. Copy one prompt and add your situation. No installation is required.

For example, a team wants more subscriptions. Before drafting a purchase order, ask whether anyone has checked unused seats. A good proposal shows the evidence for the quantity, the allocation rule and who must approve the purchase. Next time, try identifying the limiting resource yourself.

## Optional Codex setup

1. For repeated use, copy one complete folder from [skills](skills/) into your home directory under `.agents/skills/`. On Windows use `%USERPROFILE%\.agents\skills` and in WSL use `~/.agents/skills`. Check both that directory and `.codex/skills` first. Keep any customized copy and avoid duplicates.
2. Start a fresh session and select the skill by name, for example `$challenge-me`. For an upgrade, save the previous folder outside the skill directories first. To roll back, remove only your added copy and restore any previous version.
3. For continuing projects, merge [the portable instructions](native/AGENTS.md) into your project rules without weakening local restrictions. They request outcome checks and preserve decisions and review boundaries. Instructions guide behavior and cannot guarantee compliance.

Use ordinary chat for routine tasks. No agent team, launcher or history database is required. The [catalog](PROMPTS.md#evidence-and-limits) explains the limits of the evidence.

## Maintenance and reporting

The maintainer, [xiongxianfei](https://github.com/xiongxianfei), reviews changes, checks compatibility and licensing, and publishes updates. Use GitHub issues for ordinary feedback. Follow [private reporting instructions](SECURITY.md) for sensitive concerns.

## Contributing

Provide a small fictional example, the expected result and a case where the change should have no effect. Keep personal records private. Run `python -B -m unittest discover -s tests` with Python 3.11 or later. The offline checks cover structure, references and instructions. They do not run a model or reproduce the historical comparisons.

## Licensing

The following seven folders use the [MIT license](skills/LICENSE) from [Skillsmith](https://github.com/xiongxianfei/skillsmith/tree/ae71fc8cbb0680db3289d2341b7b8ebf05803971). Compared with that revision, `challenge-me` is unchanged. `editor`, `handoff`, `step-back`, `task-writer`, `teach-me` and `wrap-up` contain local revisions. Keep the copyright and permission notice with each folder you redistribute. The portable export puts a copy inside each one.

The rest of AgentCompany, including `terminology`, `think-with-me`, the independently written `unslop`, and the prompt catalog, uses [Apache-2.0](LICENSE). Include the applicable license with any redistribution and mark modified Apache-licensed files.
