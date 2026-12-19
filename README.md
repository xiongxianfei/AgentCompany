# AgentCompany

AgentCompany helps people aim for expert-quality work on the first attempt and build judgment they can use again.

Start with ordinary chat for routine work. For a recurring need, [choose a recommended prompt](PROMPTS.md) or use its linked skill. To try a new idea, visit the [experimental Lab](#experimental-lab).

## Recommended skills

| What you want to do | Optional Codex skill |
|---|---|
| Challenge a proposal, find alternatives or practice your judgment | [thought-partner](skills/thought-partner/SKILL.md) |
| Express a request precisely and understand key terms | [terminology](skills/terminology/SKILL.md) |
| Agree on scope and how to check delivery | [task-writer](skills/task-writer/SKILL.md) |
| Learn a method you can use independently | [teach-me](skills/teach-me/SKILL.md) |
| Improve a draft and learn from the edits | [editor](skills/editor/SKILL.md) |
| Capture decisions, open issues and the next action | [wrap-up](skills/wrap-up/SKILL.md) |

All nine [recommended prompts](PROMPTS.md) work without installation. Three are prompt only — `step-back`, `handoff` and `unslop`. Recommendations describe when each tool is useful. See [evidence and limits](PROMPTS.md#evidence-and-limits) for what has been tested.

Try `$thought-partner I’m sure we need eight new subscriptions. What should we request?` It checks what the team needs and which seats you can reuse. It investigates facts that could change the decision before asking you. For a closer look, see the [worked methods](skills/thought-partner/references/methods.md) for testing claims, researching alternatives and trying a new approach.

Add “Let me reason first” or “Challenge me” to practice. It asks one question at a time, offers hints if needed and steps back as you take the lead. Say “Give me your view” at any point for a recommendation.

## Experimental Lab

The Lab preserves ideas you can try, the reasoning behind them and what happened when we tested them. Try a prompt directly or install its skill separately. The recommended skills work without the Lab.

**[Search and Innovation](lab/search-and-innovation/README.md)** · [Short prompt](lab/search-and-innovation/README.md#try-it) · [Installable skill](lab/search-and-innovation/SKILL.md)

Try it when you suspect someone has solved your problem under a different name. The prompt surfaced an existing tool in one case and added research costs in others. The new skill awaits evaluation.

**[Expand My Horizons](lab/expand-my-horizons/README.md)** · [Short prompt](lab/expand-my-horizons/README.md#try-it) · [Installable skill](lab/expand-my-horizons/SKILL.md)

Discover a concept connected to your work in a short article. The skill adapts to feedback you provide. It produces one article per request. Daily delivery needs a separate schedule. Learning gains are unverified.

## Optional Codex setup

1. Check both `.agents/skills` and `.codex/skills` under your home directory first. Keep customized versions and avoid duplicates. Copy a complete folder from [skills](skills/) or a single experimental folder from [lab](lab/) into `%USERPROFILE%\.agents\skills` on Windows or `~/.agents/skills` in WSL.
2. Start a fresh session and select the skill by name, for example `$thought-partner` or `$expand-my-horizons`. Installed skills can also be selected automatically.
3. For continuing projects, merge [the portable instructions](native/AGENTS.md) into your project rules without weakening local restrictions. They request outcome checks and preserve decisions and review boundaries. Instructions guide behavior and cannot guarantee compliance.

**Upgrading** — `thought-partner` replaces `think-with-me` and includes the Socratic questioning from `challenge-me`. Use `$thought-partner` in saved requests. Before copying, move the previous unmodified folders you intend to replace or retire to a backup outside both skill directories. Record their original locations. Keep personal variants in place. Check that a fresh session lists each selected skill once. To roll back, set the new copies aside, return the originals to their recorded locations and check again in a fresh session.

## Maintenance and reporting

The maintainer, [xiongxianfei](https://github.com/xiongxianfei), reviews changes, checks compatibility and licensing, and publishes updates. Use GitHub issues for ordinary feedback. Follow [private reporting instructions](SECURITY.md) for sensitive concerns.

## Contributing

For a Lab idea, include a short prompt and an installable skill. Explain the problem and record benefits, failures, costs and an open question. Provide a small fictional example, the expected result and a case where the change should have no effect. Keep personal records private. Run `python -B -m unittest discover -s tests` with Python 3.11 or later. The offline checks cover structure, references and instructions. They do not run a model or reproduce the historical comparisons.

## Licensing

The [MIT notice](skills/LICENSE) from [Skillsmith](https://github.com/xiongxianfei/skillsmith/tree/ae71fc8cbb0680db3289d2341b7b8ebf05803971) applies to the adapted material in `editor`, `task-writer`, `teach-me`, `wrap-up` and the Socratic guidance incorporated into `thought-partner` from `challenge-me`. Keep the notice with those skills.

Original AgentCompany material, including the rest of `thought-partner`, the prompts and the Lab, uses [Apache-2.0](LICENSE). Include the license when redistributing that material and mark modified Apache-licensed files. The portable export includes both notices in the merged skill folder. For a standalone copy from source, include `skills/LICENSE` as `LICENSE` and the root `LICENSE` as `LICENSE-APACHE` in `thought-partner`.
