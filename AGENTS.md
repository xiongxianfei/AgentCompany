# Maintaining AgentCompany

These instructions guide work on this repository. For optional setup in another project, use [native/AGENTS.md](native/AGENTS.md).

For routine fixes, make the change and check it directly. For a decision, read the guidance that could change it.

- **What should users get?** Use the [product principles](docs/PRODUCT.md) when quality, learning and attention compete or a default might change.
- **How should it work?** Use the [design principles](docs/DESIGN.md) when revising a skill, prompt or example. Check what the current version does well before replacing it.
- **What needs permission?** Check [security boundaries](SECURITY.md) before changing how private data, tools or external actions are handled.

When a recommended skill, its short prompt or a user-facing tool changes behavior, use [verify](.agents/skills/verify/SKILL.md) to test the affected outcome. Follow the [contribution guide](CONTRIBUTING.md) for checks and reporting. State what you verified and what remains uncertain.

## Reviewing parallel work

When asked to triage delegated work or when another open PR may affect your delivery, check the [review queue](CONTRIBUTING.md#review-parallel-work) if network reads and temporary writes are permitted. For a read-only review, use available records and identify any untested combination.

Resolve routine issues in your own authorized work and retest. For each remaining decision, give one recommendation, the evidence that changes it and a link to the relevant diff or test. Group duplicate reports under the same decision. Keep waiting items out of the decision list. If nothing needs the user's attention, say so. Never treat a passing check as acceptance or change another contributor's work without permission.
