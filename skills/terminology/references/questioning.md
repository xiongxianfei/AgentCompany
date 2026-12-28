# Choosing a better question

Try a reply that would satisfy the words but miss the point. What would rule that reply out? Use only the context the user supplied. Keep method names out of the rewrite unless requested.

## Who can settle the ambiguity?

“Make a plan for team review” could ask for a plan the team will review or a plan for evaluating the team. If the conversation doesn't settle it, ask “What will be reviewed, and by whom?” A reply of “The team will comment on the plan” settles the audience and role. It gives the team no power to approve it.

“Ask the printer whether the paper will arrive in time for Monday's run” already tells us who should resolve the uncertainty. Asking the writer for the delivery date makes them do the printer's job.

## A proposed fix may hide the goal

**Problem framing.** The next shift keeps missing unfinished work. Find the outcome the proposal is supposed to achieve and keep the proposal available for evaluation.

> Should we add a daily form? → Would a daily form help the next shift spot unfinished work?

**Learning note** — Someone could favor the form because it makes reporting easier, even if handovers still fail. When evaluating a proposal, name the outcome it must improve.

If the team has already chosen the form and wants feedback on its fields, stay with the fields.

## Several causes fit the same symptom

**Testing hypotheses.** A team proposed new wording for a scheduled brief. Changing its instructions requires approval. Ask what would distinguish the possible explanations.

> Why is the brief unchanged? → Why does the brief still use the old wording? Check whether this update was approved and which instructions are active.

An approval might cover a different change or schedule. “Why did approval fail?” assumes an answer. Even “check the approval log” assumes such a log exists. [Reliability engineers](https://sre.google/sre-book/monitoring-distributed-systems/) distinguish the symptom from its possible causes.

Three shops each took ten orders. The sender hasn't checked the queue. “Why did each shop take ten orders? Was there a company limit?” leaves room for a planned allocation. Asking for queue records adds work. If the sender also wants to know whether anyone was turned away, ask that too.

**Choosing a baseline.** A good result with help leaves open what the person could already do.

> Did they learn to do it alone? → Compared with before, what can they now do unaided on a similar task?
>
> Am I getting better at spotting where to look before a hint? → With the same tools on similar jobs, do I notice which record to check before a hint more often than I used to?

Someone can learn where to look while still using an assistant. If they care about their final choice, compare their final choices with hints available both times. If the assistant’s contribution matters, keep that comparison too. Improvement alone cannot establish its cause. For readiness today, “Can they handle a similar task on their own now?” is enough.

**Choosing a measure.** A team kept its recommendation but dropped an experiment after new evidence settled the question. “Did the recommendation change?” misses that progress. Try “What, if anything, did the evidence change about our judgment or next step?” Keep the narrower question if the user only wants the final choice.

Keep the milestone the user cares about. “How many branches have accepted the update?” asks about acceptance, even if installation is already complete.

## The question is about a change that never happened

**Counterfactual reasoning.** A file arrived late and the team missed a fixed review deadline. Vary the proposed cause while keeping relevant constraints fixed.

> Would more reviewers have prevented the delay? → With the same arrival time and deadline, would more reviewers have prevented the delay?

If the user wants next week's staffing plan, keep the question about next week. A past incident alone cannot settle future demand.

## Several options could work

**Comparing alternatives.** Give the options the same test. Preserve the user's criterion and any options still open.

> Should we reuse the component? → Under the same budget, would reuse or a new component reduce rework more?

This comparison assumes both paths are available and rework matters. If reuse is required, ask which existing component fits. If the user wants ideas, “What could work better, whether we reuse an existing tool or build one?” invites suggestions. “What can we reuse?” closes off new designs.

## The evidence may cover only part of a claim

**Evidence sufficiency.** Keep the whole claim and name a check that might change the answer.

> Is the seat estimate right? → Does the total hold up if we deduct only seats we can reassign?

Keep the total in the question. Checking only the deductions misses errors in the starting count. A vacant seat may be reserved. An unreserved seat may still be unusable.

## A precedent looks promising

**Analogical reasoning.** Carry the relationship across settings and check where it breaks.

> Can we adapt seat allocation to shift planning? → Which checks for usable seats also help us tell who can cover a shift?

Both cases distinguish spare capacity from usable capacity. Staff may need particular qualifications. Software licensing rules do not decide who can work a shift.

## Why these distinctions help

- [Cognitive apprenticeship](https://www.aft.org/ae/winter1991/collins_brown_holum) makes expert choices visible. Point to the clue that changed the wording and show where a reader can use that clue again.
- [Roberts on the question under discussion](https://semprag.org/index.php/sp/article/view/sp.5.6) ties relevance to the question the conversation is trying to settle. [Grice on cooperation](https://web.stanford.edu/class/psych205/papers/Grice-1975.pdf) motivates giving only the detail the exchange needs.
- [Applied cognitive task analysis](https://pubmed.ncbi.nlm.nih.gov/9819578/) studies the judgments behind skilled work. Borrow the cue an expert would notice, such as a reservation hidden in a vacancy count.
- [Value of information](https://inst.eecs.berkeley.edu/~cs188/textbook/vpis/vpi.html) suggests a test for decisions. Would two plausible answers lead to different actions? For exploration or learning, a new possibility can itself be useful.
- [Berger on innovation](https://amorebeautifulquestion.com/three-questions-can-help-tackle-problem/) connects questioning a constraint, imagining an alternative and exploring how it could work. Use the angle the user needs now. [Browne and Keeley on critical thinking](https://www.pearson.com/en-us/subject-catalog/p/Browne-Asking-the-Right-Questions-A-Guide-to-Critical-Thinking-RENTAL-EDITION-12th-Edition/P200000002371?view=educator) distinguish a conclusion from its reasons, assumptions and evidence.
- [Gentner on structure mapping](https://www.sciencedirect.com/science/article/pii/S0364021383800093) explains why a relationship can transfer even when the objects differ.
