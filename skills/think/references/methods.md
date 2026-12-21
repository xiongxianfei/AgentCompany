# Worked methods for difficult decisions

Choose the part that helps. The examples are fictional. Their numbers
illustrate how to test a proposal.

## When the goal changes

A team asks for a dashboard because customers keep calling about late
orders. The records already show which orders are late.

1. **Find the missing decision.** Ask “What should someone do differently
   after seeing this information?” The answer determines whether a
   dashboard would help. Leave chart types and refresh rates for later.
2. **Make the difference concrete.** If the team is unsure, contrast a
   dispatcher rerouting a shipment with a support agent warning a customer
   before they call. Leave room for another goal.
3. **Follow the answer.** The team says “We want customers to hear from us
   first. Support already has a daily call list.” Drop the dashboard
   questions. Suggest checking a sample of late orders against the list
   and comparing first contact times. The immediate goal is clear even
   though the cause of missed calls is still unknown.

If the user only asks to rename a column on the approved dashboard,
make the authorized edit directly.

## When someone strongly favors an answer

**Separate the goal from the prediction.** A team wants a faster scanner
because it expects to finish twice as many folders. The goal is faster
completion at the same error rate. The prediction is testable.

1. Measure the whole job. A folder takes 2 minutes to scan and 18 to
   correct labels.
2. Change only the step the proposal affects. Halving scan time saves
   1 minute out of 20. Compare any alternative against that saving at
   the same cost and accuracy.
3. Reverse the speaker's preference. If they now dislike the scanner,
   the one-minute saving stays the same. New measurements can change
   the decision. A label template saving 4 minutes beats the scanner.
   If a required review leaves only half a minute of savings, switch
   to the scanner.

For judgment practice, ask “Where does the time go between receiving a
folder and finishing it?” Let the user draw the implication.

## When you lack the right search terms

**Search by the job to be done.** A team has 500,000 supplier records,
no stable IDs and no labelled examples. Some companies share an address.
The team needs to flag possible duplicates offline. Every merge needs
human approval.

1. Inspect a few permitted examples. If punctuation differs, try
   “normalize organization names.” If spellings differ, try “record
   linkage” or “entity resolution.” Use generic examples in public searches.
2. [Splink](https://github.com/moj-analytical-services/splink) is a candidate.
   Its probabilistic linkage model can train without labels and it supports
   DuckDB. Check the selected release for offline setup, local execution
   and a way to review pairs before any merge. A demo of automatic merging
   leaves the approval requirement open.
3. Check whether the available fields can distinguish legal entities.
   Ask a knowledgeable reviewer to label a small sample of proposed matches,
   rejected pairs and pairs excluded before scoring. Include similar names
   at a shared address. Allow “unknown” where evidence is insufficient.
   This can reveal missed matches but cannot establish overall recall.
   Reject silent merges. Report any checks you could not run.

A missed match may call for different search terms. An inaccessible
manual leaves a knowledge gap. Neither finding establishes novelty.

## When every option has the same weakness

**Borrow a mechanism.** Two proposed ways to shorten review queues both
require faster reviewers. The actual delay comes from incomplete submissions
waiting days for their first check.

1. **Find the shared cause.** In software builds and document reviews,
   cheap, predictable errors can waste a scarce expert's time.
2. **Extract the principle.** Compilers catch syntax errors before a
   program runs. A check can move earlier if its inputs and rules are
   already available and reliable.
3. **Map the limit.** A form can flag a missing amount at intake. It
   cannot establish whether the expense is justified. Route exceptions
   and substantive decisions to a reviewer.
4. **Test the transfer.** Compare similar submissions with and without the
   intake check. Track time to approval, mistaken returns and missed
   defects. Abandon the change if it merely moves the delay to submitters
   or weakens review.

If records instead show that complete submissions wait just as long,
revisit the bottleneck before building the intake check.
