# Design principles

Start with a real decision the current approach gets wrong or handles especially well. Identify what an experienced practitioner notices, what they do with that clue and when a different choice would be right.

## Preserve the judgment

An editing workflow can still produce polished prose after losing the ability to spot a misleading comparison. For example, attendance rose from 20 of 50 to 40 of 100. The count doubled, but the rate stayed at 40%. If registrations stayed at 50, both doubled.

Preserve the ability to tell those cases apart when simplifying the workflow. A useful instruction says which quantities to compare. A required heading called “Analysis” gives no such guidance.

## Choose the smallest intervention

- **Guide consequential choices.** Give a concrete step where leaving it implicit causes mistakes. Leave room for other sound methods and for users who only need a quick answer.
- **Make the reasoning useful.** A note should explain one real change and give the user a way to make a similar call. If shortening a rewrite, keep the reason outside the copyable sentence. A label alone teaches little.
- **Put detail where it helps.** Keep essential behavior in the standalone prompt and the skill. Put deeper methods, theory and contrasting examples in the skill's own references. Tell the reader when to consult them. A copied skill must work without this repository.
- **Avoid a second workflow.** Use an existing skill when the intended result and the judgment match. Split only when the difference changes what the user needs to ask for or receive.

## Design for model evolution

Before adding a workflow, abstraction or coordination step, name the failure it prevents. Check whether the current model and native tools can already deliver the intended result with a clear goal, relevant context and a way to verify the work. A popular project may solve a constraint that has since disappeared.

When capabilities change, replay the same case with and without the extra mechanism. Compare the result, the effort it takes and what happens when a key assumption changes. For example, a new model might preserve both ideas in a [journal entry](../handbook/starting-a-project.md#check-the-result) without a detailed transcription script. Check that it also leaves an undecided idea open. Retire the script if the simpler approach holds up. Keep the product principles, permission boundaries and checks that protect users.

## Check the boundary

Replay the same work with the version people relied on and the proposed change. Keep a former failure as a check. Vary one fact that should reverse the choice, then try a simple case where the new intervention should disappear. Test unfamiliar work before claiming a general improvement. See the [evaluation guide](../benchmarks/EVALUATION.md).
