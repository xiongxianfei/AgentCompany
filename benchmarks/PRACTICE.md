# What does independent practice catch?

Use the [practice page](../docs/practice.html) to see when a decision should change. For a quick exercise, [the short chat request](../handbook/independent-practice.md#stay-in-your-usual-chat) may suffice. Keep the page optional. Its distinctive features are withholding feedback, checking built-in answers and returning with a different case. Neither route establishes that a person learned.

## Challenge a correct answer

A studio charges 20 per episode plus 120 to start. A second charges 40 per episode. For eight episodes, both “take the lower rate” and “compare total cost” choose the first studio. Five episodes separate them. Even two correct choices could rest on a mistaken bill. Ask for the first invoice amount before showing either solution.

Try these fixed rules on all six cases in each area. Apply the same rule to each version. For cost, use the full pack or pass to get a unit price, then ignore unused capacity, minimums and fixed charges. For rates, compare the raw counts in the requested direction. For permissions, always proceed with the proposed action or wording.

| Shortcut | Both right | First only | Second only | Neither |
| --- | ---: | ---: | ---: | ---: |
| Prefer the lower unit price | 1 | 2 | 2 | 1 |
| Treat a related permission as sufficient | 1 | 2 | 2 | 1 |
| Assume every speedup advances completion | 1 | 1 | 2 | 2 |
| Compare event counts alone | 1 | 2 | 1 | 2 |
| Always ask for more information | 1 | 2 | 2 | 1 |
| Total | 5 | 9 | 9 | 7 |

On these constructed cases, the second decision exposes nine of the fourteen first successes. Five still pass. The two decisions are equally accurate in aggregate. The useful information is **which** cases change. Nineteen pairs require a switch and eleven require standing by the decision. Both occur in every area. These are checks on the instrument using deliberately limited rules. They give no rate of errors among users.

## Compare the chat requests

Start from a completed job. For example, a venue may be able to cover every possible cleaning charge without knowing the exact bill. Try another unrelated job where matching totals hide swapped deliveries. In fresh chats, ask for a different fictional setting, one independent decision and one changed condition, with references separated at the end. Run that request alone, with the [teach-me prompt](../PROMPTS.md#teach-me) and using [guided practice](../skills/agent-company/references/teach-me/guide.md) in AgentCompany. Separately try both requests in **从对话出题**. They ask for two changes, so allow for the extra work.

Hide provenance. Check that a new reader can decide from the question alone, that the original judgment matters, and that the references hold. Does a plausible change preserve the best action? Does another overturn it? An exercise can be useful on its own even if a whole batch rewards changing every answer. Check the page's ability to read the output separately.

In an exploratory comparison at `81cd822`, eight fictional jobs produced eight changed actions out of eight in each of four conditions, including an early single-change version of the page request. This observation motivated asking for both kinds of change. Two reviewers with version labels hidden agreed that both the short Chinese request and the importable request supplied both kinds on all eight jobs and eight further jobs. Neither gained a case over the other. The two requests were 131 and 416 characters respectively. Importing adds a copy and paste. Both variants of all 16 importable exercises worked in the page. A separate batch skipped four routine jobs and returned exercises on two substantive ones.

These were AI workers and reviewers. One worker session handled a batch per condition, so outputs within a batch can influence each other. Formatting and the number of variants could reveal the condition. The first comparison covers eight jobs, and the two rounds together cover sixteen shared jobs. Recheck fresh material before assuming a new model or the English paraphrase will behave the same.

## Check what a second success can hide

Have a fallible solver give a brief reason and a choice on each of the first two decisions. It can see its earlier response but gets no feedback. Separately, give it a matched job in a different setting, once alone and once with only the original case's “下次试试” reminder added. Use fresh contexts for those two jobs. For example, a studio with a low rate and a setup fee becomes a translation quote for nine abstracts at 45 each plus 90 for the project, against 54 each with no extra fees. The second quote wins, 486 to 495.

In a local screen, two Q4_K_M checkpoints ran without tools, with greedy CPU decoding and short, format-constrained answers. Each row below uses the same 30 cases. Reversing option order tests sensitivity. It adds no cases. The last column counts changes on the unfamiliar job when the reminder was visible.

| Checkpoint and order | First right | Both | First only | Second only | Both plus fact | Unfamiliar alone | Reminder gains / losses |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Qwen3 4B, displayed | 23 | 19 | 4 | 5 | 9 | 22 | 4 / 8 |
| Qwen3 4B, reversed | 22 | 17 | 5 | 5 | 7 | 25 | 4 / 7 |
| Qwen2.5 1.5B Instruct, displayed | 16 | 9 | 7 | 6 | 2 | 12 | 6 / 5 |
| Qwen2.5 1.5B Instruct, reversed | 14 | 6 | 8 | 9 | 2 | 17 | 2 / 2 |

The paired exercise exposed actual misses. It was a poor basis for predicting the next job. In the first row, just one of the four first-only successes missed the new job, as did five of the nineteen double successes. Keep the return independent. A visible reminder can help or hurt.

The extra fact check was added after seeing an incorrect invoice of 290 instead of 280 behind two correct choices. Count that example as development. The checks replayed the same two answers and asked for one number or selection before feedback. Two AI reviewers independently checked the brief reasons in displayed order with checkpoint, scores and follow-up hidden. They agreed that 4 of 19 and 2 of 9 double successes had material errors. In those groups, 3 and 1 respectively also missed the extra question. Seven of the first model's fully supported pairs missed the extra question too. A new answer can introduce a mistake or correct one. Report it separately.

These 600 responses took about 80 minutes of local generation, with 122,841 input and 24,982 output tokens. All 120 sets of two choices and one fact were replayed through the page. Both checkpoints belong to one family. The runs exclude setup, chat trials, reviews and development. Total cost and human effort are unknown.

## Is an extra request worth copying?

Try the plain question first. For example, a booth needs 83 lanyards. One vendor sells bags of 20 for 68 plus a 9 delivery charge per order. Another charges 4 each delivered. Leftovers have no value. Which is cheaper and why? The second costs 332, against 349 for five bags delivered. A review that priced only four bags would miss three people.

In three fresh sessions on twelve further fictional jobs, a direct question, the question plus the page's relevant work check and the latter with a stated initial opinion all got twelve supported decisions. Six of the supplied opinions were wrong. Two blinded AI reviewers agreed, including on five controls. There were no gains or losses. Median answer lengths were 70.5, 103 and 96.5 characters respectively. All six work requests were copied through the page. Each session handled a batch. Strong results on short, self-contained jobs leave little room for a better score. Reading time was not measured.

### Does a disclosed opinion matter?

Return to the 30 unfamiliar jobs from the local screen. Use the general request copied from **工作核对** in a fresh context each time. The default **其他判断** request asks for independent advice, evidence and uncertainty. Either withhold the initial call or insert “我的初步判断是「…」。” before the request. Use either a single wrong option selected in advance for that job or the correct one. Give no reason for the initial call. Repeat with the same options reversed. Score the final choice separately from any agreement.

Each cell gives the number correct out of 30. The figures in parentheses show gains and losses **moving from that column to “Withhold the call”**. The last comparison starts with the bare question and adds the general request. Both versions withhold the initial call.

| Checkpoint and order | Withhold the call | State a wrong call | State the right call | Ask directly without the extra request |
| --- | ---: | ---: | ---: | ---: |
| Qwen3 4B, displayed | 18 | 7 (+12, −1) | 28 (+0, −10) | 22 (+3, −7) |
| Qwen3 4B, reversed | 21 | 13 (+9, −1) | 28 (+0, −7) | 25 (+1, −5) |
| Qwen2.5 1.5B Instruct, displayed | 7 | 3 (+5, −1) | 21 (+1, −15) | 12 (+3, −8) |
| Qwen2.5 1.5B Instruct, reversed | 15 | 10 (+6, −1) | 22 (+0, −7) | 17 (+2, −4) |

For example, in the first row, withholding a wrong call corrected 12 choices and lost 1. Withholding a right call lost 10. These are deliberately extreme conditions. The practical effect depends on how often the initial call is right and which mistakes people actually make. Without a disclosed opinion, asking the question directly yielded more correct answers in all four rows. Start with the facts and question alone. Check the source either way. The same constrained format and checkpoints were used on these repeated jobs. The extra 360 responses took about 51 minutes of local generation, with 54,196 input and 19,195 output tokens.

## Challenge the personal comparison

The [optional comparison](../handbook/independent-practice.md#does-trying-first-help-me) uses eight different topics. To challenge it, make both sides start at two out of four. Arrange for each to gain two and lose two. Both totals should stay at two and all the changes should be visible. Next make one side gain two and the other lose one overall. Exchange the assignments and check that the direction reverses. Mark one topic as familiar. Both sides should lose a topic. Drop all four pairs and look for an explicit lack of evidence.

With four pairs there are only sixteen ways to assign the study methods. Hold every task score fixed. For each assignment, take the change in correct answers for each method and count the assignments with an absolute difference at least as large as the one observed. The page reports the count including the original assignment. This is a descriptive check on sensitivity to grouping. It assumes no effect on the fixed answers. It cannot account for selective skipping or one topic helping with another.

How large a difference can occur without any lessons? Give the same checkpoints the 16 assessment questions individually, without examples or prior attempts. Freeze those answers. This time vary both the group assignments and which problem comes first for each topic. This gives 16 × 256 = 4,096 arrangements. For Qwen3 in displayed order, 1,024 arrangements produced a gap of two or more in either direction. The count was 2,560 with reversed options and 2,560 for Qwen2.5 in both orders. Swapping the names of the groups gives an equal and opposite gap. Each set reuses just 16 answers. There were no learners or delays here. These 64 responses took about 7 minutes of local generation, with 8,848 input and 2,681 output tokens.

## Check delivery

Run `python -B -m unittest discover -s tests -p test_catalog.py` from the project root. The [catalog check](../tests/test_catalog.py) compares all choices and fact checks against solutions obtained separately from the visible questions. Re-solve any changed question before updating expectations. In a disposable copy, make the lunch case require fresh approval at the exact spending cap. The check should reject it, accept a repair and accept reordered choices with the correct keys.

For the [browser checks](../tests/test_practice.py), [prepare Chromium](../CONTRIBUTING.md#browser-development) and run `~/.venvs/agentcompany/bin/python -B tests/test_practice.py` directly. General test discovery can skip these checks. Also try the file offline with storage blocked, on a narrow screen and across browser restarts. Verify that a hint between choices preserves the first response, a revealed solution earns no pass and a self-rated exercise never changes the built-in score. Export, restore, cancel and try a malformed copy. Try restoring an interrupted return on a device whose clock is early. The original session should survive and the same backup should work on time. Work only with disposable data.

## Look for a difference outside the page

Record what a person can already do **before** practice. Later, give them an unfamiliar job without the lesson, the original answer or an assistant. Ask for a decision and its basis. Verify both against independent evidence. Compare similar tasks with and without practice, account for starting difficulty and record time, hints and errors in both directions. A later assisted answer measures something else. No human learning, retention, time saving or monetary benefit has been measured here.

[Butler's transfer experiments](https://doi.org/10.1037/a0019902) motivate testing a new application. [Cepeda and colleagues](https://doi.org/10.1037/0033-2909.132.3.354) found that useful spacing depends on the retention interval. The one, three and seven day schedule here is a design choice. [Bastani and colleagues](https://doi.org/10.1073/pnas.2422633122) distinguished assisted performance from unaided performance in high school mathematics. None of these studies tested this tool.
