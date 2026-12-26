# Let one assistant finish the delivery

When you find yourself relaying messages between assistants, give one of them the outcome and a place to start. Say where its authority ends. If the agreement is already in the folder, a link can replace a recap.

> Take over the work in the workshop folder. Get the trainers ready to run the exercise offline. You may edit `out/` and include the public practice files. Leave sending to me.

Try that directly. If you're still getting separate status reports, add the [take-over prompt](../PROMPTS.md#take-over). An assistant can use only the work it can access. Share a permitted source or excerpt if a missing decision matters.

For recurring work, you can add the first paragraph of [Continuing work](../native/AGENTS.md#continuing-work) to your [project instructions](../README.md#optional-codex-setup) once. Then name the outcome and limits in your own words. If you already know who will finish the job, give them the delivery from the start.

## What would you still have to do?

Imagine two assistants prepared an AgentCompany workshop. One checked seven skill folders. The other tested a download. You're about to send the folder to a trainer.

**Try taking your own computer out of the picture.** Copy only what the trainer will get. Open the instructions there, follow the download link and run the exercise. The author's computer can find a sample at `../practice/` that nobody else will receive.

With permission, the assistant can put the public sample inside the delivery, fix the instructions and check both the download and the USB copy. If the sample is private, it stays out. The assistant can still check the software and finish independent materials. If the exercise allows a fictional sample, try that. If it must use the real one, report the missing access.

## Which decision is actually yours?

A separate booklet needs clearance. If it's optional, the assistant can finish the kit without it. If you require one complete packet, the same missing clearance holds the release. It needn't hold up testing.

An update you can answer in one line might read like this.

> The ZIP and USB copies both found lesson 13 on page two. The booklet is cleared only for last season. I recommend using the kit alone for tomorrow. Can I leave the booklet out?

“Yes, leave it out” is enough to continue. If the agreement already says to omit uncleared inserts, the assistant can leave it out and tell you the kit is ready.

## How AgentCompany checked two fixes

Two [Capture preview](../skills/capture/README.md#preview-a-cue-index) changes came with passing tests. Which fixes did a person running the command need?

- [#49](https://github.com/xiongxianfei/AgentCompany/pull/49) addressed an unreadable file that stopped the command before a later match. The fix returned the match and warned that the preview was incomplete.
- [#50](https://github.com/xiongxianfei/AgentCompany/pull/50) addressed Windows line endings. The parser could miss the cue when given raw text. The command already converted the line endings while reading the file. The same lookup worked before and after the change.

One assistant could [replay both reports](../benchmarks/EVALUATION.md#reproduce-a-reported-defect), prepare a copy with the first fix alone and test that copy. You would have one decision about the working delivery. A new promise to support direct calls to the parser would change the second decision.

For work already on GitHub, try “Take over the review of this PR. Tell me what still needs my decision. Read only.” See [how a follow-up can hide part of a change](../CONTRIBUTING.md#take-over-a-pull-request). A review leaves the PR untouched.
