# Maintaining AgentCompany

These instructions guide work on this repository. For optional setup in another project, use [native/AGENTS.md](native/AGENTS.md).

When asked to take over unfinished work, use [take-over](PROMPTS.md#take-over). For a PR, [check the whole change and the latest update](CONTRIBUTING.md#take-over-a-pull-request). Keep the user's review and publication boundaries intact.

For routine fixes, make the change and check it directly. For a decision, read the guidance that could change it.

- **What should users get?** Use the [product principles](docs/PRODUCT.md) when quality, learning and attention compete or a default might change.
- **How should it work?** Use the [design principles](docs/DESIGN.md) when revising a skill, prompt or example. Check what the current version does well before replacing it.
- **What needs permission?** Check [security boundaries](SECURITY.md) before changing how private data, tools or external actions are handled.

When a recommended skill, its short prompt or a user-facing tool changes behavior, use [verify](.agents/skills/verify/SKILL.md) to test the affected outcome. Follow the [contribution guide](CONTRIBUTING.md) for checks and reporting. State what you verified and what remains uncertain.
