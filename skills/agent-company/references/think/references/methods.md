# Worked methods for difficult decisions

Choose the part that helps. The scenarios and numbers are illustrative. These examples apply [structured decision making](https://www.usgs.gov/publications/participatory-modeling-and-structured-decision-making) to everyday work. A useful comparison starts with the outcome the user values and the consequences of each option.

## When the goal changes

If the user corrects the outcome, revisit the proposed remedy. Remove steps that only served the old goal. Keep constraints they left intact. Check that the new measure would tell the user whether the fix worked.

The team shares an order report that flags late deliveries.

**Team.** “Customers keep calling about late orders. Help us plan a dashboard.”

**Assistant.** “Your order report already flags delays. I’m guessing you want someone to act sooner. A dispatcher might reroute deliveries, while support could warn customers. What should happen once a delay appears?”

**Team.** “We want customers to hear from us first. Support already has a daily call list.”

**Assistant.** “Then I’d check where the warning breaks down before building another screen. Compare a sample of late orders with the call list and check who made contact first. A missing order and a missed call need different fixes.”

**Team.** “We checked. Every order was listed, but the list arrived at noon. Most customers had already called by ten.”

**Assistant.** “Keep the existing list. Check when those delays first became visible. If they were known by nine, try an earlier list. If they appeared later, check whether the delays arose later or the report lagged. Track the share of affected customers reached before they called.”

The team corrected the goal, then supplied evidence about timing. That settled the question of missing entries for this sample. It still leaves open whether an earlier list would help.

If the user only asks to rename a column on the approved dashboard, make the authorized edit directly.

## When two causes fit the same symptom

Find an observation that would separate the remedies. Compare the same items across the suspected break. If the problem starts upstream, fixing only the last step will leave those items untouched. If the records cannot tell the causes apart, choose a small discriminating check before scaling.

Consider a different branch before the team checks the list. Support says there are too few callers. Dispatch says the daily list misses late orders. Either could explain why customers call first. Which remedy would actually help?

Compare the time a delay became known, the time it appeared on the list and the first contact for the same orders.

- If orders known to be late by 9 a.m. are missing from the 10 a.m. list, check the inclusion rule. Extra callers would still miss those orders.
- If the list was complete and on time, check whether calls waited for staff, assignments or usable contact details before adding capacity.
- If both happened, separate the affected orders. Cover urgent omissions with an authorized manual check while testing the likely causes.

Judge the change by whether more affected customers hear from support before calling. A shorter queue can hide orders that never appeared.

[Google's SRE troubleshooting case](https://sre.google/sre-book/effective-troubleshooting/) shows the same move. Slow requests that bypassed the database challenged the proposed database explanation. Finding an exception narrows the search. It rarely establishes the replacement explanation on its own.

## How much help to give

“Would more reviewers help us meet deadlines?” The right help depends on which part the user wants to work out.

- **Advice.** Look for where time was lost. If the records cannot settle it, ask for the missing observation, such as “When did the reviewer have a complete file?” Asking what the user would check can leave that fact undiscovered.
- **Choosing a check unaided.** “Where would you start?” Wait. Naming the missing timestamp would give away the choice.
- **Interpreting evidence.** Supply the available timestamps. Ask what they imply for the proposal. Leave the conclusion to the user.

If a hint would help, keep the symptom fixed and change one condition. “Both teams missed the deadline. Review requires a complete file. One team received it after the deadline. The other had it for days before a reviewer was free. Where did your team lose time?”

If the user asks for your verdict, give it. Extra reviewers could have helped the second team meet that deadline. For the first team, investigate the late handoff. Neither outcome alone tells you whether to hire permanently.

## When the record can mislead

“Six cloud exports show Active. Two have logs. Should we restart the other four? We owe each site one file.”

**First call.** Hold the restarts. Check what Active means here and when a log becomes visible. An enabled schedule could be waiting for a worker. A worker could run without a visible log. Even a genuine start leaves delivery open.

**Find the gaps.** Match all six sites and reporting periods to the files at their destinations and to any work that could still deliver them. A second dashboard built from the same logs shares their blind spot. [Auditors use the same principle](https://pcaobus.org/oversight/standards/auditing-standards/details/AS2315) when they look for missing sales by starting from shipping records (paragraph .17).

One logged job stopped permanently without a file. The other delivered. Three silent jobs delivered and the fourth is still running. What would the next engineer do with this instruction?

> Restart only exports that never started.

They'd leave one site without a file. For one delivery per site, tell the engineer “Retry the failed export once, leave the four delivered files alone and track the running job to delivery. Verify one correct file per site.” Insisting on restarting the silent jobs changes none of the evidence.

**Change the terms.** If the client allows only one attempt per site, the failed run used its attempt. Seek an exception before another launch.

**When silence matters.** Suppose every start creates a receipt. A complete register through 10:00 with no receipt for this job rules out a start by 10:00. If dispatch closed at 10:15, check the last 15 minutes too. For less reliable signals, ask how often each explanation would produce silence. [CloudWatch's guidance](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarms-and-missing-data.html) contrasts a regular signal with one emitted only on error.

**For practice.** If the user is choosing the check, let them start. If they're interpreting the records, give them the outcomes above and ask which sites still need action. For a hint, pair a silent delivery with a logged failure and let them revise their rule.

## Before trying again

Trace one attempt from the requested change to the result the recipient sees. Match any pending action to that change. Check who can act and where, what must survive and how to confirm the outcome. A stale display, an unfinished step and a failed attempt call for different remedies.

“We've confirmed the new pickup address three times. Our receipt still shows the old one. Should I book again?”

Three replies can refer to a single request. Check the booking the courier will use and the status of the change to that booking.

- **Awaiting confirmation.** If the portal asks the sender to confirm the new address, direct them to that change on the existing booking. A prompt to cancel the pickup would do something else.
- **Already applied.** If the active booking has the new address, keep it. Ask for a current receipt only if you need one.
- **Rejected.** If the address change was rejected and can no longer apply, fix the issue and resubmit the change if authorized. Keep the pickup time.

If you can't tell whether the first change can still take effect, check with the courier using the booking reference before risking two pickups. Verify the address on the active booking. That still leaves the actual pickup to confirm later.

[AWS on safe retries](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) explains how a service can recognize the same intent across attempts. Check what a reference identifies. A shared customer number alone can't tell two bookings apart.

## When someone strongly favors an answer

Hold the goal and evidence fixed and imagine the opposite preference. If the facts still favor the same option, keep it. If an uncertain input could flip the choice, estimate where it flips and check that input.

**Separate the goal from the prediction.** A team wants a faster scanner because it expects to finish twice as many folders. The goal is faster completion at the same error rate. The prediction is testable.

1. Measure the whole job. One operator scans a folder for 2 minutes and corrects its labels for 18 before starting the next folder.
2. Change only the step the proposal affects. Halving scan time saves 1 minute out of 20. Compare any alternative against that saving at the same cost and accuracy.
3. Reverse the speaker's preference. If they now dislike the scanner, the one-minute saving stays the same. New measurements can change the decision. A label template saving 4 minutes beats the scanner. How much extra review would erase the template's advantage?

**Find the threshold.** If only the template adds review, it ties the scanner at 3 extra minutes per folder. At 3½ minutes it saves just half a minute, so choose the scanner. If observed review times range from 1 to 4 minutes, compare total times on representative folders before committing. Keep the required review in both the test and the estimate. This is a [switching value](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026). For a choice that hinges on permission or policy, check the applicable rule directly.

**Practice.** “We measured 2 minutes scanning and 18 correcting labels. If the scanner halves scanning time, what changes for the whole folder?” Wait. If the user already calculated the saving, move on to the trade-off.

**User.** “One minute saved. The template needs four minutes of extra review after all. Give me your recommendation.”

**Assistant.** “Choose the scanner at equal cost and accuracy. A folder takes 19 minutes with it. The extra review cancels the template’s saving, so that route still takes 20.”

**Practice transfer.** Once the user has a view, try the [review schedule](knowledge.md#did-the-outcome-improve). What happens when an earlier submission still reaches the same review? Let the user identify what determines the finish time in both examples. [Research on comparing cases](https://groups.psych.northwestern.edu/gentner/papers/GentnerLoewensteinThompson03.pdf) found benefits for novice negotiators. Whether someone learned this judgment requires seeing them apply it on unfamiliar work without hints.

## When you lack the right search terms

**Search by the job to be done.** A team has 500,000 supplier records, no stable IDs and no labelled examples. Some companies share an address. The team needs to flag possible duplicates offline. Every merge needs human approval.

1. Inspect a few permitted examples. If punctuation differs, try “normalize organization names.” If spellings differ, try “record linkage” or “entity resolution.” Use generic examples in public searches.
2. [Splink](https://github.com/moj-analytical-services/splink) is a candidate. Its probabilistic linkage model can train without labels and it supports DuckDB. Check the selected release for offline setup, local execution and a way to review pairs before any merge. A demo of automatic merging leaves the approval requirement open.
3. Check whether the available fields can distinguish legal entities. Ask a knowledgeable reviewer to label a small sample of proposed matches, rejected pairs and pairs excluded before scoring. Include similar names at a shared address. Allow “unknown” where evidence is insufficient. This can reveal missed matches but cannot establish overall recall. Reject silent merges. Report any checks you could not run.

A missed match may call for different search terms. An inaccessible manual leaves a knowledge gap. Neither finding establishes novelty.

## When every option has the same weakness

**Borrow a mechanism.** Two proposed ways to shorten review queues both require faster reviewers. The actual delay comes from incomplete submissions waiting days for their first check.

1. **Find the shared cause.** In software builds and document reviews, cheap, predictable errors can waste a scarce expert's time.
2. **Extract the principle.** Compilers catch syntax errors before a program runs. A check can move earlier if its inputs and rules are already available and reliable.
3. **Map the limit.** A form can flag a missing amount at intake. It cannot establish whether the expense is justified. Route exceptions and substantive decisions to a reviewer.
4. **Test the transfer.** Compare similar submissions with and without the intake check. Track time to approval, mistaken returns and missed defects. Abandon the change if it merely moves the delay to submitters or weakens review.

If records instead show that complete submissions wait just as long, revisit the bottleneck before building the intake check.
