# Start a project

You have a new folder and a rough idea. What could someone use today, and what mistake would make that first result look better than it is?

Copy the [start-project prompt](../PROMPTS.md#start-project). Add your goal, a real example you can share and how far you want the assistant to go. A sentence can be enough. If you already have something that works, point to it.

## Start with a decision

In `20261225-notes`, a sheet of paper divided into **Target**, **Inbox** and **Resume** already worked well for the writer. The open question was what to carry into a searchable monthly file. A shorter draft had dropped a useful idea. Copying every line would make the evening review harder to sustain.

Here is a reconstructed starting request. The example is self-contained.

> Help me start 20261225-notes. I want to find useful ideas later without copying my whole paper page. Today I wondered whether AI could spot repeated problems without counting weekly recaps twice, and whether Notes could show how to start another project. I haven’t committed to either. At my next daily review I want to check what I remember before looking at the paper. Show me a first entry in plain Markdown here. Use only these details.

If you are working with files, open the target folder first. Preserve its conventions. In Codex, [check which skills and instructions are active](../README.md#optional-codex-setup) before copying anything. AgentCompany’s root instructions are for maintaining AgentCompany. The [portable guidance](../native/AGENTS.md) is optional.

## Try a first entry

Here is one possible entry, showing only the relevant headings.

```markdown
## 2026-12-25 Fri

### Ideas

- Could AI detect recurring problems without counting the same incident again in a weekly recap?
- Could Notes show how to start another project with AgentCompany?

### Next

- At the next daily review, recall the day before looking at the paper.
```

The useful distinction is between **something worth saving** and **something I intend to do**. A reader can recover both ideas and tell which action is due. The example needs no private journal, new application or installation.

## Check the result

Copy just the Markdown entry. Close the chat. Can a reader recover both ideas, tell that neither was chosen and know when to try the recall check? A deadline in the assistant’s commentary disappears when you copy the entry. Try three changes.

- **Lose one idea.** Replace the second idea with a paraphrase of the first. Two bullets still look complete. Can the reader still find the idea about starting a project?
- **Move the action.** Change “at the next daily review” to “next week.” If the writer reviews tonight, the new date can cause a missed check. A weekly review can ask what happened to the original check.
- **Change one fact.** Suppose the writer now agrees to prepare the project example on Monday. Preserve the other idea as an option and make Monday’s commitment visible.

A draft passing these checks establishes what the text preserves. To find out whether a heading helps in practice, recall the day unaided, scan the headings, then check the paper. Note which step brought a useful detail back. At the weekly review, see whether you wanted that detail again. On a quiet day, check that you can stop after a single line.

## Keep the decisions another person would need

For a small project, a worked example and a few lines in the README may be enough. Split out guidance when it helps someone make a recurring choice. Reuse an existing home for each answer.

| Question | The Notes decision | Where it can live |
| --- | --- | --- |
| Who should benefit, and what trade-off matters? | The writer should recover useful ideas without turning a quiet day into paperwork. | README or `docs/PRODUCT.md` |
| What design follows from that? | Use portable Markdown. Let headings prompt recall and allow blanks. | `docs/DESIGN.md` |
| What could go wrong, and what protects against it? | A shared example could expose a personal entry. Reconstruct it from approved details and keep the vault outside the project. | A boundary in the README or a threat model in `docs/SECURITY.md`. Reuse a root `SECURITY.md` if it covers this. |
| What information or tools are necessary? | The supplied paper example and a text editor are enough for the first comparison. | README or a short project `AGENTS.md` pointing to the relevant guidance |
| How can the next person check the result? | Replay the missing idea and changed date. Check recall separately in real use. | An example, a test or `docs/VALIDATION.md` |

In `20261225-notes`, three templates share one worked example in `examples/2026-12.md`. The weekly review omitted a moment that the month recovered directly from the day. The project keeps design choices in `docs/DESIGN.md`, product priorities in `docs/PRODUCT.md`, data boundaries in `docs/SECURITY.md` and open field checks in `docs/VALIDATION.md`.

For software, the best check may be an existing test or a way to run the product. If a model update makes an old workaround look unnecessary, try the same case with and without it. Keep the check that would catch the original mistake.

## Leave a way back in

When authorizing work, name the target and the permitted changes. For example, “In the Notes project, save the daily template and a matching example, link them from the README and check them. Leave personal files alone.” For a formal assignment, use the [task brief](../PROMPTS.md#task-writer).

Try a fresh chat in the project with only the saved material. Ask “What can I use now, which choice is still open and how would you check it?” If the answer invents a commitment, fix the missing clue at its source. If the answer is clear, stop there.

This approach draws on [Boris Cherny’s experiment with shared product, design and security guidance](https://x.com/bcherny/status/2135821797371326959) and [OpenAI’s experience with short instructions pointing to project knowledge](https://openai.com/index/harness-engineering/). As tools improve, [retest the steps they might replace](../docs/DESIGN.md#design-for-model-evolution).
