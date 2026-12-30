# Let one assistant finish the delivery

If the work comes back in pieces, tell one assistant who needs the result, what they need to do and where its authority ends.

> Turn the workshop files into a kit trainers can use offline. You may edit `out/` and include the public practice files. Try the exercise with just that folder. Fix gaps and try again. Leave sending to me.

If that gets you a working kit, stop here. If the pieces still come back separately, try [take-over](../PROMPTS.md#take-over). For a summary alone, use [wrap-up](../PROMPTS.md#wrap-up).

## What can proceed?

Open only the folder the trainer receives. A link to `../practice/` may work for the author and fail offline. Include the permitted sample, fix the link and retry from the delivered folder.

If a booklet lacks clearance, leave it out when the agreement allows that. If the booklet is required, hold release and finish the independent checks. Give the owner the remaining choice and your recommendation.

## Can I skip the handoff?

If the next assistant can read the decision and the evidence, point to the record and ask directly. If only the old chat explains why you ruled out an option, [carry that reason over](../PROMPTS.md#handoff).

Try this in a fresh chat with read access to AgentCompany.

> In `skills/task-writer/references/feature-example.md`, the page-two export returned only three rows. Should I ask for another fix? Can I tell Finance the live export works? Read only.

<details>
<summary>Check the two answers against the ticket</summary>

The [later local test](../skills/task-writer/references/feature-example.md#results) matched all 23 entries in order, field for field. Skip the repeat request. Deployment and live reconciliation are still unverified, so hold the promise to Finance.

A file with 23 rows could still repeat June 21 and omit June 22. That would need another fix. When authorized, put the retest on the original ticket so the next person can tell the difference.

</details>

## What if I might join in?

> I might try the exercise myself. A second reviewer must complete it offline before release. Wait for my approval to publish.

Imagine you never reply after giving the go-ahead. An authorized second reviewer can still finish. If none is available, the author can do the other checks and flag the missing review. Two runs by the author still leave that review open. Publication waits for you either way.

<details>
<summary>What if I want to write the opening?</summary>

“I might rewrite the welcome” still calls for a complete kit. Try replacing the whole opening with “Good morning.” Can the trainer still find the start time and the file to open? Keep those details with the exercise.

“Leave the welcome blank for me” reserves that part. Leave the space and finish the rest.

</details>

<details>
<summary>Try it on a poem</summary>

> Give me three lines to read on the train. Read down, someone moves in. Read up, someone moves out. I might write the middle line myself.

```text
One name on the brass plate.
A moving van under the cherry tree.
Two names on the brass plate.
```

Both stories work even if you never change a word. Now replace the last sentence with “Leave the middle line blank for me.” What should you get back?

</details>

## How AgentCompany checked two fixes

<details>
<summary>Why a passing test was only part of the answer</summary>

Two [Capture preview](../skills/capture/README.md#preview-a-cue-index) changes came with passing tests. Which fixes did a person running the command need?

- [#49](https://github.com/xiongxianfei/AgentCompany/pull/49) addressed an unreadable file that stopped the command before a later match. The fix returned the match and warned that the preview was incomplete.
- [#50](https://github.com/xiongxianfei/AgentCompany/pull/50) addressed Windows line endings. The parser could miss the cue when given raw text. The command already converted the line endings while reading the file. The same lookup worked before and after the change.

One assistant could [replay both reports](../benchmarks/EVALUATION.md#reproduce-a-reported-defect), prepare a copy with the first fix alone and test that copy. You would have one decision about the working delivery. A new promise to support direct calls to the parser would change the second decision.

For work already on GitHub, try “Take over the review of this PR. Tell me what still needs my decision. Read only.” See [how a follow-up can hide part of a change](../CONTRIBUTING.md#take-over-a-pull-request). A review leaves the PR untouched.

</details>
