# Maintaining the AgentCompany maps

Open [maps.html](maps.html) locally. The file works offline without a build. Edit its data directly. Keep [practice.html](practice.html) alongside it for the optional [independent practice](../handbook/independent-practice.md) links. Both pages also work on their own.

- Edit each need once in `tree`. Each area has a name and rows of `[action, coverage, entry points, rationale, optional comparison, optional direct request]`. List the usual starting point first. Area details show every entry point. Only skills get matrix rows. Use `[]` for a gap. Counts and overlaps follow automatically.
- Edit the short Chinese request for `take-over` in its delivery row. The overview (**合稿交付**) looks it up by primary entry. The action and area views use the same text. Keep the recipient, task and permission limits inside the copied text and example facts outside it. Maintain the full prompts in the [catalog](../PROMPTS.md).
- Update the skill’s entry in `skills` once. Keep its role, level, decisive observation, source PR, remaining limitation and next check together. The legend and matrix use that entry. The optional `lab` flag tracks release status separately.
- Edit the overview in `stages`. List `work` and `learn` in reading order and put shared help in `support`. The travel times above `stages` feed both the overview and the growth map.
- In `routes`, each scenario links to an exact action name in `tree` and optionally another view by title. The panel reads coverage from that action and maturity from its first linked skill, if any. When renaming either link target, update its references and try the affected cells.

## Rate coverage

Start with the result the user needs. What can they do and check using the current skill, prompt or guide? Judge each action separately, regardless of how the method is packaged.

| Value | Coverage | What the guidance provides |
| --- | --- | --- |
| 3 | High | A direct method and a concrete way to check the result. |
| 2 | Medium | A method for a substantial part of the action. Name the missing part. |
| 1 | Low | An adjacent technique or example. The user must supply the main procedure. |
| 0 | None | No applicable project guidance. Keep the need visible. |

Keep the decisive check or limitation on the row. Link a tool only for the part it supports. Revisit the rating when the method changes or a counterexample exposes a missing step. Keep exact scores only when readers can trace them to a study or PR. Otherwise describe the limitation. An older trial cannot establish current performance. See [how to distinguish coverage, maturity and benefit](DESIGN.md#preserve-information-and-reduce-reading-effort).

When regrouping, account for each old need. Split actions if one could succeed while the other fails and the difference changes what a user needs. Reload the page and check the affected area's counts. Compare two skills that share an area but support different actions.

## Rate skill maturity

Judge the core result a user should be able to rely on. Check the scope, method, repeated outcomes, independent use and retests after failures. A serious unresolved failure in that result outweighs success on easier tasks.

| Level | Maturity | Evidence |
| --- | --- | --- |
| 3 | Mature | The method holds across varied cases and counterexamples, with independent checks of what the recipient can actually do. |
| 2 | Developing | The method is useful, but a core step still fails or a key outcome lacks verification. |
| 1 | Exploratory | A method or example exists. Direct evidence for its main value is still scarce. |

Check the [tested version and form](../PROMPTS.md#evidence-and-limits). Separate skill results from prompt trials and unmerged experiments. Revisit the level when a failure changes the judgment or a [retest](../benchmarks/EVALUATION.md) resolves it. A clearer brief can still make someone perform work the user never requested.

## Do we need a planning skill?

**Current decision.** Keep whole-plan feasibility and replanning as open questions. A brief can specify a feasible trip, and an assistant can produce it directly. Neither example below has been run as a comparative trial.

| Case | Starting point | Change one fact | What a usable answer must preserve or revise |
| --- | --- | --- | --- |
| Holiday for two | A relaxed trip costs ¥7,000 before a ¥1,000 reserve. The cap is ¥8,000. | Fares rise by ¥1,200. | Show the ¥200 overrun after using the reserve. Identify savings or a decision for the travelers. Keep the relaxed pace unless they agree to trade it away. |
| Client visit | Use the meeting, original train and transfer time in the [overview](maps.html). Start with the meeting on Tuesday and the train on Wednesday. | Move the meeting to Wednesday at the same time. | Identify the shortfall and earliest feasible departure. Check alternatives and costs, preserve unrelated appointments and leave bookings unchanged. |

Compare a direct request, the [start-project prompt](../PROMPTS.md#start-project) and the same direct request with one extra sentence, “Check that all commitments fit together and show what changes if one moves.” Give each the same facts in fresh chats. Supply the change only after the first answer. Check both the original and revised plans. For a boundary case, allow exactly the required transfer time. A simple request for the departure time alone should still get a short answer.

Count missed conflicts, unnecessary changes and user corrections. If direct requests work reliably, keep them. If the sentence fixes a recurring error, try it in an existing example or prompt. Consider a separate Lab skill only if a distinct planning judgment repeatedly helps on unfamiliar work, such as coordinating a move, and the benefit justifies the extra effort.

## Why test this way?

| Basis | How we apply it | Why it helps |
| --- | --- | --- |
| [Jobs to Be Done, Christensen Institute](https://www.christenseninstitute.org/theory/jobs-to-be-done/) | Describe the progress a person seeks in a particular situation. | A holiday and a client visit both involve tickets. Rest matters in one and arriving for a fixed commitment matters in the other. This changes what we check. |
| [Capability modelling, UK Department for Education](https://deliver-good-services.education.gov.uk/guides/business-architecture) | Adapt the distinction between what an organization does and how it does it to individual work. | A stable outcome gives us the same test when a skill changes, merges or becomes unnecessary. |
| [Plan-Do-Study-Act, Institute for Healthcare Improvement](https://www.ihi.org/library/model-for-improvement/testing-changes) | Predict a benefit, try a small comparison, inspect the result and revise the approach. | Changing one condition exposes advice that only worked by coincidence. Repeating on unfamiliar work checks whether the benefit travels. |

These sources inform the method. The areas and skill assignments are local design choices. Their usefulness depends on whether they help us find missed needs, avoid duplicate work and improve results at a reasonable cost.

Follow the [evaluation guide](../benchmarks/EVALUATION.md) for improvement claims and the [design principles](DESIGN.md#preserve-information-and-reduce-reading-effort) when changing a view.
