# When the order of the checks matters

## When two choices look identical

“After reopening, my locked quote moved.” Keep one quote locked at $20 and another tracking a $15 rate. Raise the rate to $20. Save and reopen **while they match**. Raise it to $25. Only the second quote should change. Reopening later could miss a system that infers the choice from equal prices.

## Delayed approval

**Request** — “The print clerk can queue a poster once the customer approves the current proof. Editing the design creates a new proof that needs fresh approval. Approval emails sometimes arrive twice. Draft a short rehearsal for the clerk. Use the training queue only.”

**Brief for review**

> Start with an empty training queue open for jobs. Record a test approval for proof A. Before queuing it, replace it with proof B. Replay A's approval. The clerk should still see B awaiting approval. Try to queue B and check that no job appears. Record a test approval for B and try again. The queue should now contain one job for B with the revised design. Leave the live queue untouched.

**Why this order?** Sending both copies before the edit would miss a system that applies late approvals to whatever is current. An empty queue after the first attempt could also mislead. A closed queue might reject every submission. Let the clerk try again after changing just the approval and check which design actually reached the queue.

**What stays open?** The clerk can check the proof and the queue from the stated rule. The wording of the status label can vary. If the shop also requires the old receipt layout, give the clerk a safe original receipt to compare or leave that comparison open. If a new receipt must show only the job number and price, an old receipt with more fields should never veto a correct one. A layout preview alone needs no queue rehearsal.

For another incident, compare expected and reported behavior as in [Google’s guide to troubleshooting](https://sre.google/sre-book/effective-troubleshooting/). Preserve the order of events in the test even when the cause is unknown.

This example borrows [state transition testing](https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf#page=41) and the practice of [chaining actions in Hypothesis](https://hypothesis.readthedocs.io/en/latest/stateful.html). [Amazon's discussion of late requests](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) illustrates why an old message can matter after the original work has changed. The example leaves the implementation to the shop.
