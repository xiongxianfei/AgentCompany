# Let one assistant finish the delivery

When you find yourself relaying messages between assistants, give one of them the outcome and a place to start. Say where its authority ends. If the agreement is already in the folder, a link can replace a recap.

> Take over the work in the workshop folder. Get the trainers ready to run the exercise offline. You may edit `out/` and include the public practice files. Leave sending to me.

If the pieces still come back separately, try [take-over](../PROMPTS.md#take-over). For a summary alone, use [wrap-up](../PROMPTS.md#wrap-up).

## What can proceed?

Open only the folder the trainer receives. A link to `../practice/` may work for the author and fail offline. Include the permitted sample, fix the link and retry from the delivered folder.

If a booklet lacks clearance, leave it out when the agreement allows that. If the booklet is required, hold release and finish the independent checks. Give the owner the remaining choice and your recommendation.

## How AgentCompany checked two fixes

Two [Capture preview](../skills/agent-company/references/capture/README.md#preview-a-cue-index) changes came with passing tests. Which fixes did a person running the command need?

- [#49](https://github.com/xiongxianfei/AgentCompany/pull/49) addressed an unreadable file that stopped the command before a later match. The fix returned the match and warned that the preview was incomplete.
- [#50](https://github.com/xiongxianfei/AgentCompany/pull/50) addressed Windows line endings. The parser could miss the cue when given raw text. The command already converted the line endings while reading the file. The same lookup worked before and after the change.

One assistant could [replay both reports](../benchmarks/EVALUATION.md#reproduce-a-reported-defect), prepare a copy with the first fix alone and test that copy. You would have one decision about the working delivery. A new promise to support direct calls to the parser would change the second decision.

For work already on GitHub, try “Take over the review of this PR. Tell me what still needs my decision. Read only.” See [how a follow-up can hide part of a change](../CONTRIBUTING.md#take-over-a-pull-request). A review leaves the PR untouched.
