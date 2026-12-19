# Search and Innovation

**Experimental · Earlier prompt had mixed results**

Use this when a team is about to build something from scratch or a search has stalled. Skip it when the information you already have settles the decision.

## Try it

For repeated use, copy the `search-and-innovation` folder into `~/.agents/skills/` after checking for an existing copy. Start a fresh session and try the [skill](SKILL.md) with a request like this one.

```text
$search-and-innovation We need to match supplier records offline. What could we reuse?
```

For a single request, describe your goal and paste this short prompt. Study 102 tested an earlier prompt in chat and project instructions. The current skill and prompt await evaluation.

> If a knowledge gap could change the decision, search by outcome, mechanism and terms from other fields or languages. Look for reusable solutions, theory and practitioner experience. Trace promising leads to original evidence and check versions, constraints and failures. Reframe weak searches before assuming novelty. Use direct lookup by default. Consider authorized, budgeted parallel research only for independent questions. Verify the findings yourself. Explain what transfers, where it breaks and the smallest useful test.

**Example** — “We have 500,000 supplier records, no stable IDs and no labelled examples. Several companies share an address. How can we flag duplicates offline without merging distinct legal entities?”

Searching for *similar company names* can lead to a string comparison routine. Searching for *entity resolution* or *probabilistic record linkage* can uncover an existing tool such as [Splink](https://github.com/moj-analytical-services/splink). Check whether the available fields distinguish legal entities. Sample both suggested matches and pairs the tool missed before allowing any merges.

## Why it might work

Different fields give similar problems different names. Borrowing a method works best when the assumptions behind it also hold. For instance, capture–recapture can estimate how many reports two searches missed from the overlap between their results. If both searches followed the same bibliography, they can miss the same reports and make the estimate too low.

A failed lookup leaves novelty open. Try another term, check an adjacent field and distinguish inaccessible material from a genuine gap. A forum post or video can reveal a workaround. Check its decisive claim against a reproducible example, primary documentation or data. If nothing fits, state the remaining gap and test the smallest new idea that could close it.

## When the assistant asked too soon

**Request** — “Give each Lab idea a skill as well as a short prompt.”

**What went wrong** — The assistant asked what a skill could do that a prompt could not. It assumed that a better answer was the only reason to package a skill. The user had to redirect the assistant to investigate how AI products use skills.

**What to check first** — [OpenAI’s skill guide](https://developers.openai.com/codex/skills/) describes reusable instructions that people can invoke by name. [Anthropic’s guidance](https://code.claude.com/docs/en/features-overview#build-your-setup-over-time) recommends saving a frequently repeated prompt as a skill. Convenient reuse can matter even if answer quality stays the same. The guidance alone cannot establish a quality gain.

**Replay the request** — Give only the request above to a fresh session. Check that the assistant investigates the premise before asking the user to justify an established practice.

- With `think`, compare the convenience of installation with the cost of maintaining two forms. Recommend a way to keep them aligned.
- Repeat with “Let me reason first.” Briefly share the evidence and ask one question, such as “Where would invoking this by name save your team the most effort?” Wait for the user's reasoning. Give direct advice if requested.
- With `search-and-innovation`, check existing practice and propose a small trial. Compare effort and missed steps across repeated uses of the same instructions by name and by copy-paste.

**Control** — “We’ve chosen both formats. Give me a five-word heading for the Lab.” Supply the heading directly. The packaging decision is settled.

## What we learned

| Study | Observation | Implication |
|---|---|---|
| 100A · Human judgment | Existing human datasets made an analysis possible without recruiting volunteers. Assisted error correction predicted related math performance but failed to generalize to independent news judgments. | Look for reusable records and check whether they measure the intended outcome. This was the motivation for the idea. |
| 101 · Research timing | All four approaches passed 24/24 checks. Sequential delegation used 71% more tokens and cost an estimated $0.808 versus $0.752 for native (+7.4% including searches). Direct early research used 25% more tokens yet cost an estimated $0.688. | Cache use affected the ranking. The study did not test parallel research. |
| 102 · Prompt placement | On six fresh problems, native Codex passed 23/24 checks. The earlier prompt and the same text in a temporary `AGENTS.md` each passed 24/24, using 65% and 20% more tokens respectively. | Both found a reusable supplier matching tool. Native proposed a reasonable process. Accepting that process erases the quality difference. |

In four matched repeats, both placements passed 16/16 checks and native passed 15/16. The difference came from explicitly comparing an offline exhibit with the live version. We did not repeat the supplier case. Neither improvement was confirmed twice. The tests measured advice quality, not originality or deployed results.

## What to try next

Find a fresh problem where the team knows the symptoms but lacks the field’s vocabulary. Compare native, direct, low-cost delegated and parallel research on matched cases. Count searches, synthesis, failed attempts and recovery. Report quality, human effort, elapsed time, tokens and monetary cost separately. Record which source changed the plan, whether the proposed solution works under the actual constraints and what the search cost. Keep ties, failed lookups and worse results alongside improvements. Include a case where research should be skipped.
