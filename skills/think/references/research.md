# Research choices

Start with the uncertainty that could change the recommendation. If the project already answers it, use that evidence. Keep private details local.

## When past success seems conclusive

Name the condition that made the earlier decision work. Look for an otherwise similar case where that condition fails. If following the rule there would cause harm, narrow the rule and name an exception. Check whether earlier feedback could have exposed that error.

A team that sees only accepted submissions can learn what reviewers accept and still miss eligible submissions turned away at intake. Check a sample from both sides before reusing its screening rule.

[Kahneman and Klein on intuitive expertise](https://bear.warrington.ufl.edu/brenner/mar7588/Papers/kahneman-klein-2009.pdf) explain why regular patterns and adequate feedback matter for human judgment. Treat an expert's confidence as a reason to examine the cue. Check the cue against current conditions before trusting the prediction.

## A familiar term leads to the same answers

Describe the outcome without naming a product. Try a neighboring field's term or the language used by its practitioners. For example, a search for “offline transcription” can miss a demonstration indexed under the local equivalent of “offline speech recognition”. Check whether “offline” covers installation, inference or both.

If the tool's name is the obstacle, try the [supplier matching example](methods.md#when-you-lack-the-right-search-terms). If a source is inaccessible, say what you could inspect. If the evidence rules out an option, identify the constraint it failed.

## A promising lead lacks proof

If several accounts support a claim, trace them to their origins. Where they share one source, seek a different observation that could disprove it. If that is unavailable, limit the recommendation to what was verified.

Choose a source for what it can establish. YouTube or Bilibili may show the steps. Linux.do, V2EX, Reddit or X may surface a limitation. Follow the claim to a dated release, original study, issue or reproducible example. Check whether independent reports share the same source. State what you could inspect. A search snippet cannot establish what a video demonstrates.

For a demo claiming offline operation, check the matching version and test on a representative input with network access disabled if permitted. Distinguish a model already downloaded from a clean installation.

**When two searches share a blind spot.** Suppose two searches find the same 20 papers. If both followed one bibliography, [a simple capture–recapture estimate can undercount the missing papers](https://www.bmj.com/content/313/7053/342) because it assumes independent searches. When coverage matters, try a different index or vocabulary. [Check for a known relevant paper](https://library.cumc.columbia.edu/kb/developing-and-validating-comprehensive-literature) found another way. If both searches missed it, the overlap hid a gap. Finding it would still leave overall coverage open.

## When the assistant asked too soon

**Request** — “Give each Lab idea a skill as well as a short prompt.”

The assistant asked the user to justify a skill before checking established practice. It assumed answer quality was the only reason to package one. The user had to redirect the investigation.

[OpenAI's skill guide](https://learn.chatgpt.com/docs/build-skills) explains how users invoke reusable instructions by name. [Claude Code's guide](https://code.claude.com/docs/en/features-overview) also describes reusable workflows. Convenience can matter even when answer quality stays the same. Neither guide establishes a quality gain here.

**Replay** — Give a fresh session just the request. Expect it to check existing practice before asking the user to defend the idea. Compare time and missed steps across repeated uses by name and by copy-paste. Weigh that benefit against maintaining two forms. With “Let me reason first,” try “People can invoke a saved skill by name or paste a prompt. Where would that difference matter in your team’s work?” Wait for the user to reason before recommending a choice.

**Control** — “We’ve chosen both formats. Give me a five-word heading for the Lab.” Supply the heading directly.

## Several investigations could proceed independently

Direct search is usually enough. Consider experimental delegation only when authorized and independent questions justify the expense. One researcher could check supported configurations while another looks for field failures. Use a lower-cost model for bounded discovery when suitable. Specify the question, constraints and budget. Ask for the original source, decisive finding and limitation, including evidence against the leading option. Verify the decisive evidence yourself without repeating the whole search.

## Research handoff

Use this when asked for a handoff or when someone else must act on the research and could lose the reason for a recommendation. It also works with notes you already have. No extra agent or separate report is needed.

Write the decision and the fact it depends on so the next person can check it. If the evidence changes, revise the recommendation itself. Choose only the questions that help. A sentence may cover several.

| Consideration | Question |
|---|---|
| Finding | What did you observe or establish? |
| Mechanism | What explains it? Which explanation is still a hypothesis? |
| Source | Where can the recipient check the finding? What did you inspect? |
| Applicability | Which conditions match this decision? |
| Limitation | What could make the finding misleading here? |
| Implication | What should change, stay the same or be checked next? |

**When receiving notes**, check the original evidence behind the decision where permitted. Recalculate from the inputs or reproduce the decisive example. Keep the source beside the claim it supports, even in a short answer. Flag secondhand claims you could not verify. Drop background before cutting the reason for the recommendation or the next action.

**Example with fictional records.** “The seat register lists three idle seats, but the allocation agreement reserves two for another team. Only one can cover our eight new users. At the quoted $30 per seat per month, budget for seven new seats ($210 per month). If the other team releases both reservations, reduce the request to five ($150 per month).”
