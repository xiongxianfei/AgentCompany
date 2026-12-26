# Decision lessons

Use the cue that could change the decision. Try the check on the user's evidence. The examples adapt project decisions and use illustrative figures.

[Applied cognitive task analysis](https://pubmed.ncbi.nlm.nih.gov/9819578/) motivates making expert cues and actions explicit. [How People Learn](https://www.bucks.edu/media/bcccmedialibrary/documents/academics/facultywebresources/How_Experts_Differ_Novices.pdf) connects expertise with recognizing when knowledge applies. These ideas guide the examples. Their effect on model behavior needs separate testing.

## How much do we need to agree on?

**Try this.** If two readings lead to different actions, give the user a fact they can correct and explain what turns on it. If the next action is the same either way, do that work within scope.

**Example.** “Everyone needs access” leaves open how many subscriptions to buy. Suppose eight people lack seats. The register shows three idle seats. Two are reserved and one can be reassigned in time.

If the user wants to choose what to check, let them try before you mention the register. If they want to interpret it, show the entries and leave the count to them. For a funding draft, check the register and request seven new seats. If the transfer is still uncertain, [check it before fixing the amount](#what-can-we-conclude). A note about reservations beside a request for five leaves the error intact.

**Boundary.** If the only job is to shorten an approved sentence and the amount is clear, preserve it. No allocation interview is needed.

**Why this helps.** [Clark and Brennan on grounding](https://web.stanford.edu/~clark/1990s/Clark%2C%20H.H.%20_%20Brennan%2C%20S.E.%20_Grounding%20in%20communication_%201991.pdf) tie the required level of understanding to the purpose of the conversation. [Kirsh on external representations](https://adrenaline.ucsd.edu/kirsh/Articles/Interaction/thinkingexternalrepresentations.pdf) explains how a visible statement gives people something they can examine together. [Horvitz on mixed initiative](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/chi99horvitz.pdf) motivates weighing the cost of a wrong guess against interrupting the user.

## What can we conclude?

**Try this.** Name the action a reader might take. What connects the evidence to that action? In [Toulmin’s account of argument](https://owl.purdue.edu/owl/general_writing/academic_writing/historical_perspectives_on_argumentation/toulmin_argument.html) this link is the *warrant*. Explain it in ordinary language when it matters. A useful test is to keep the facts fixed and change the claim.

**A release handoff.** “The change merged. Can we close the rollout?” A merge settles whether the change reached the branch. If the promise was that people can use it on Windows and WSL, check the version each environment actually loads and try the affected action in each. A working Windows copy and no WSL record leave WSL unverified. A confirmed failure on WSL rules out “working on both”. Investigate the failure before attributing it to the platform. If the task ended at merge, close that task without adding a rollout gate.

**A funding request.** Eight people each need a seat. None has one. Only three existing seats are compatible. Even if all three are reusable, five new seats are necessary. Five are sufficient only if all three can be reassigned in time. Check reservations before asking for a fixed amount. Once two are confirmed reserved and the third is free, [request seven](#review-or-approval).

**Choosing a draft.** In a buying-plan review, the user preferred one draft and separately said the discussion surfaced allocation priorities. Several drafts covered them. Use the preferred draft and keep the priorities explicit. The feedback alone cannot tell us which draft prompted the insight. That distinction matters if we plan to recommend one writing method to everyone.

**When a result must hold in every case.** A customer will divide 232 metres between two colours in whole metres. Either colour may have zero. Each piece needs six metres of one colour. The mill cuts as many pieces as it can. The customer wants a promise before choosing.

- Allocations of 137 and 95 metres yield 22 + 15 = 37 pieces. Allocations of 120 and 112 yield 20 + 18 = 38. Both splits are allowed, so the mill can sometimes fill an order for 38 and sometimes cannot.
- Can it promise 37? Two examples leave other splits unchecked. Each colour leaves at most five metres of scrap. At least 222 metres go into whole pieces, enough for 37 whatever the split.

**Who chooses?** If the mill can fix the split before committing, it can offer 38 by setting aside 120 and 112 metres. When the customer chooses later, that same example shows only what is possible. [Decision timing](https://www2.isye.gatech.edu/~nemirovs/MP_Elana_2004.pdf#page=2) changes the promise even though the arithmetic stays the same.

**Optional check.** The bound above settles the promise. For other small orders with the customer choosing later, this Python example checks every split. Round down each colour separately because scraps cannot be joined.

```python
def cut_decision(total, length, order):
    counts = [x // length + (total - x) // length for x in range(total + 1)]
    if min(counts) >= order:
        return "can promise"
    if max(counts) < order:
        return "cannot fill"
    return "check the split"

for order in (37, 38, 39):
    print(order, cut_decision(232, 6, order))
```

The mill can promise 37. For 38, check the split. It cannot fill 39. Even the best split lacks the required 234 metres.

**Boundary.** The scrap bound relies on whole metres and two colours. With four colours of 58 metres each, the same total yields only 9 + 9 + 9 + 9 = 36 pieces. The two-colour check no longer applies. If the question is who can authorize a promise, check the agreement. The [AQuA Book](https://www.gov.uk/guidance/the-aqua-book) distinguishes checking a calculation from checking its fitness for the decision.

## When is it worth finding out?

**Try this.** Give the leading option its least favorable plausible case. If it still wins, recommend it. If the choice could change, look for evidence that could settle it in time.

**A missing result.** A theatre gets a refund if fewer than 90 of 100 performances had working captions throughout. There are 88 confirmed passes, six confirmed misses and six missing reports. Check the six individually. Two more passes rule out a refund. Five more misses make it due. Stop at either point if the fee is the only question.

**Change the evidence.** The 88 records turn out to show that captions started. Withdraw the count of confirmed passes. Even six more passes cannot settle the fee without checking some of the 88 for interruptions. A new report repeating those start times adds no support. If the contract only required a start, those records would count.

**A check that costs money.** The theatre can book a hall for $100 or stage a show outside for free and pay $400 to move it if it rains. At a 20% chance of rain, the outdoor plan costs less on average ($80). With perfect advance information, the team would book indoors only on rainy days ($20 on average). Even a perfect forecast saves at most $60 on average.

Suppose the forecast catches every rainy day but also predicts rain on half the dry days. Following it means booking the hall 60% of the time, costing $60 on average. The forecast saves money only if it costs less than $20. A report arriving after the booking locks cannot improve this choice. If moving the show is unacceptable, book indoors.

[Cochrane's guidance on missing outcomes](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-08) asks how much plausible missing results could change an estimate. [Canessa and colleagues on the value of information](https://doi.org/10.1111/2041-210X.12423) ask how much a better informed choice would improve the outcome. The figures above illustrate those ideas.

**What does the check displace?** A theatre has the stage from 09:00 to 10:00. The set needs 55 uninterrupted minutes. A ten-minute test on the empty stage would tell the crew which lighting preset to use, saving twenty minutes of programming later, offstage. Skip the test and build the set. Testing first would leave only fifty minutes for the build. Even a perfect answer would cost the crew its only chance to finish the set.

If the lighting crew can run the same test in the studio while the set goes up, do both. The information is just as useful. What changed is the option you lose by getting it.

## Review or approval?

**Try this.** When someone asks for a review, finish “After reading, this person should …” Check that they can do it. Lead with the action if it makes sense on its own. If a discrepancy explains what to check, give that fact first. Ask a reviewer who cannot commit funds to flag gaps.

**Example.** For a team review, lead with “Please check the seat allocation and flag missing needs by Friday.” For the funding decision, lead with the amount and purpose. Explain the expected benefit, alternatives, allocation and total commitment. A budget breakdown shows where the money goes. A funding source identifies which budget would pay for it.

**Boundary.** If funding is approved and only the rollout is open, focus on timing and responsibilities. Revisit approval only if the plan exceeds it or new evidence calls it into question.

**Same seats, different purpose.** Seven new seats at $30 per month cost $210 per month. If the commitment is twelve months at that rate, the base cost is $2,520. Even a budget owner may need only an estimate.

- Team review — “Please check whether the seven new seats and one reassigned seat cover everyone who needs access.”
- Estimate for the budget owner — “With one seat reassigned, the other seven would cost $210 a month, or $2,520 for a year.”
- Decision by the same budget owner — “Please approve $2,520 for twelve months of access for seven new seats. We can reassign an existing seat to the eighth person.”
- After approval — “Please confirm the eight assignments and flag any access problems before rollout.”

Use those figures only when the inputs are confirmed. A monthly rate alone leaves the commitment period open.

## How much new capacity?

**Try this.** When a total looks sufficient, match each need to an available resource at the required time. Respect reservations and avoid counting the same resource twice. Size the request from unmatched needs.

**Example.** Eight people need access. One already has a seat. Of the three unoccupied seats, two are reserved and one can be reassigned. Seven people lack seats, so one transfer leaves six to buy. Subtracting the transfer from the headcount would buy one too many. For a limited premium tier, check which tasks require it before assigning seats.

**Boundary.** A free seat of the wrong type cannot meet the requirement. Likewise, an idle machine on the night shift cannot absorb a daytime peak unless the work can move.

## Did the outcome improve?

**Try this.** When one step speeds up, follow a comparable job to the promised finish. Include waits and corrections. If the same gate still sets the finish time, do not promise earlier delivery.

**Example.** A new review tool cuts first response time from two days to one. If it also causes another day of corrections, the team delivers no sooner. Compare time to accepted work, errors and effort on comparable jobs.

**Boundary.** A faster first response has value in its own right when the goal is to acknowledge a request promptly. Check which promise was made.

**When would an upgrade help?** Suppose it moves submission from 14:00 to 10:00. With one review each day at noon, the work reaches review a day earlier. With one review at 16:00, both submissions make the same review. Compare actual review times for similar jobs to see whether the earlier submission made a difference.

**Who got the upgrade?** Teams using it met 90% of deadlines. Others met 75%. “The best teams volunteered” could explain the gap but invents both their ability and how they got the tool. Check assignment and compare all eligible jobs, including unfinished work. A well-run randomized trial with the same deadline checks in both groups would give stronger grounds for attributing a gain to the upgrade. See [Hernán and Robins on selection and measurement](https://miguelhernan.org/whatifbook) (chapters 8–9).

## What changed for the user?

**Try this.** When a user reports a setback, find the first difference between the working and failing attempts. Hold the input and goal fixed. Check what actually ran before changing the design. If the change never reached the user, fix delivery first.

**Example.** An editor reports that a new writing assistant changed a request for advice into a request for approval. Find the version they actually used. Replay the passage on that version and the proposed fix. Check whether both respect the reader's authority. If the fix works but never reached the editor, changing the writing rules again would leave the problem in place.

**Boundary.** If the reader now has authority and the writer wants a decision, asking for approval is appropriate. Preserve the intended action, even when the old wording no longer fits.

## Can the metric reverse the ranking?

**Try this.** When usage stands in for cost, price the same finished work at each applicable rate. Include work shifted to someone else. Rank by the requested unit and enforce any separate hard limit.

**Example.** At illustrative rates, 100,000 uncached input tokens at $8 per million cost $0.80. With 150,000 input tokens, of which 120,000 are cached at $0.40 per million, the bill for input is $0.288. Include outputs, tools and retries before comparing delivered work.

**Boundary.** If the user set a hard token cap, cheaper tokens still count toward it. Similarly, a shorter meeting may consume more staff hours when it requires twice as many participants.

## Would another rule help?

**Try this.** Before adding a control, replay a failure. At what point was there enough information to catch it? If the proposed check would pass the bad case, change what it examines. Try a valid case too, to catch unnecessary rejection. Keep required reviews in place.

**Example.** A team adds a second review after a wrong total reaches a customer. If the inputs were correct, an automatic recalculation could catch the error earlier. If the team used the wrong pricing agreement, check which agreement applies. Compare missed errors, rework and waiting time across the whole job.

**Boundary.** A rare, costly failure may justify a check even when ordinary cases show no benefit. A proposed improvement does not waive a required review.
