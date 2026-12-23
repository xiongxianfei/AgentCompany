# AgentCompany

**Better results today. Better judgment tomorrow. A better life along the way.**

AgentCompany is a collection of short prompts and optional Codex skills. We draw on expert practice, research and real work to help you solve the right problem and learn from the choices that matter.

Three principles guide what we build.

- **Better results.** Start with what the recipient needs to do. Check whether the work lets them do it.
- **Personal growth.** When a choice is worth learning, show what tipped the decision and when another option would work better.
- **Better life.** Protect your time and attention. You decide when to practice, when to ask for just the result and what to do with the time you save.

Start with ordinary chat for routine work. For a recurring need, [choose a prompt](PROMPTS.md) or use its linked skill. To try a new idea, visit the [experimental Lab](#experimental-lab).

## Recommended skills

| Skill | What you get now | What you can practice |
|---|---|---|
| [think](skills/think/SKILL.md) | A clearer goal, a way to tell competing explanations apart or a recommendation you can act on | See why a fact supports one decision and what it leaves open |
| [terminology](skills/terminology/SKILL.md) | A clearer request with useful terms explained | Notice when two meanings lead to different work |
| [task-writer](skills/task-writer/SKILL.md) | A brief someone else can carry out, with acceptance criteria you can check | Spot a result that could pass the checks and still fail the user |
| [teach-me](skills/teach-me/SKILL.md) | Understand why you're stuck, see a worked example or try first | Recognize which clues change the decision and test your reasoning on unfamiliar work |
| [express](skills/express/SKILL.md) | A proofread draft, substantial rewrite, translation or feedback on your writing or speech | See how an edit changes what a reader understands and when to use it again |
| [wrap-up](skills/wrap-up/SKILL.md) | A read-only account of what was accepted, what happened and where to resume | Spot when the evidence supports only part of a completion claim |

All ten [recommended prompts](PROMPTS.md) work without installation. Four are prompt only — `clarify`, `step-back`, `handoff` and `unslop`. See [evidence and limits](PROMPTS.md#evidence-and-limits) for what has been tested.

Try `$think Help me clarify what this budget email should achieve.` Or copy **clarify** from the [catalog](PROMPTS.md#think-through-a-decision). If the reader’s role is unclear, you can see and correct the assistant’s assumption about who can approve spending. See [how a conversation changes the plan](skills/think/references/methods.md#when-the-goal-changes). A clear request goes straight to the work.

Try `$think Eight people need access. Should we buy eight subscriptions?` If three existing seats can be reassigned, request five new ones. If two of those three are reserved, request seven. After allocation, check that everyone has access and the reservations still hold. Ask for just the result to skip coaching.

Try `$think We need to match supplier records offline. What can we reuse?` If the project already settles the question, it answers directly. Otherwise it looks for suitable methods, checks their limits and suggests a small test for any new idea.

Try `$think Customers keep calling us about late orders. Should we add staff?` Check when the orders first appeared on the call list. A missing order and an order waiting for a caller need [different fixes](skills/think/references/methods.md#when-two-causes-fit-the-same-symptom).

Try “The change merged and works on Windows. Can we close the rollout?” If WSL was also promised, [check what the evidence covers](skills/think/references/knowledge.md#what-can-we-conclude) before declaring success.

Use [decision lessons](skills/think/references/knowledge.md), [research choices](skills/think/references/research.md) and [worked methods](skills/think/references/methods.md) when a decision turns on a hidden constraint, an uncertain precedent or competing causes. A useful check changes the plan or explains why it holds. For a [research handoff](skills/think/references/research.md#research-handoff), ask which records support a recommendation and what could change it. Existing notes can be enough.

Add “Let me reason first” or simply “Challenge me” to practice. If a distinction is missing, `think` shows how the same facts could lead to different actions, then asks what you observed. When the evidence is already available, you can practice interpreting it. Ask for a critique or recommendation to get it directly. When a blind spot changes the decision, look for the change in the plan, figures or wording.

Try `$express Rewrite this email for a busy colleague. Explain one change. The estimate is ready. Could you review it before Friday?` If the edit opens with “Could you review the estimate before Friday?”, the note can explain why naming the estimate lets the request stand alone. When “it” would be unclear, name the item or give the context first. Ask for proofreading to keep the structure.

If a decision depends on what caused a result, [compare two rewrites](skills/express/references/examples.md#when-a-decision-depends-on-the-cause). The reader should see any important limitation even if they never read the learning note. Use the [language guide](skills/express/references/knowledge.md) for subtle wording choices. Routine proofreading skips both. Copy the entire `express` folder when installing.

By default you get a polished original, a translation and brief learning notes drawn from your words. Each substantive note names a [field and concept](skills/express/references/knowledge.md#choose-a-field-and-a-concept) when one fits. For example, **Semantics · Scope** explains how moving *only* can change who may approve a refund. The note shows when to apply the same idea again.

An English draft with English instructions gives you English and Chinese. Ask for “just the revised English text” for a single copyable version without notes.

English edits can teach a pattern you can look up. For example, `enjoy to read` → `enjoy reading` illustrates a **verb pattern**. When a verb follows *enjoy*, use its *-ing* form.

Try `$task-writer Turn our discussion into a task for review.` A [dinner plan](skills/task-writer/references/everyday-example.md) can fit in a paragraph. For a [monthly export](skills/task-writer/references/feature-example.md), a file can have the right row count and still omit a transaction. Check each expected entry exactly once.

Task approval saves the brief when writing is permitted. Execution needs authorization, which you can give in the same message. The [task file](skills/task-writer/assets/task-brief.md) keeps the approved description intact. Append evidence and corrections under Results. For changed scope or acceptance criteria, approve a new task referencing the original.

Try `$teach-me I added the hours for every task. Can you check my estimate?` The sum may be right for total labor while overstating elapsed time. Ask for a walkthrough to see why, or say “Let me try first” to practice. Try [changing just the start time](skills/teach-me/references/teaching-methods.md#when-to-step-back) to see when a shorter task delays the finish. See [how the same answer can call for different help](skills/teach-me/references/teaching-methods.md).

Try `$wrap-up What can the next shift rely on?` A signed receipt may close a delivery milestone while a playback check still shows missing audio. The next person needs to know which issue to pursue and what evidence would settle it. Use the [handoff prompt](PROMPTS.md#continue-work) when you want a starting message for another chat.

## Experimental Lab

The Lab preserves ideas you can try, the reasoning behind them and what happened when we tested them. Try a prompt directly or install its skill separately. The recommended skills work without the Lab.

**[Capture](lab/capture/README.md)** · [Short prompt](lab/capture/README.md#try-it) · [Installable skill](lab/capture/SKILL.md)

Turn a success, mistake or correction into a judgment you can reuse. Try `$capture What could we have noticed at the time, and when would a different choice make sense?` Review the lesson in chat before saving it or asking for a sanitized issue draft. Study 112 tested an earlier skill. The revision, short prompt and later reuse remain untested.

**[Expand My Horizons](lab/expand-my-horizons/README.md)** · [Short prompt](lab/expand-my-horizons/README.md#try-it) · [Installable skill](lab/expand-my-horizons/SKILL.md)

Explore one unfamiliar concept in a short article connected to your interests. You can try applying it in another setting or just read. The skill adapts to feedback you provide. Daily delivery needs a separate schedule. Learning gains are unverified.

## Optional Codex setup

1. Check both `.agents/skills` and `.codex/skills` under your home directory first. Keep customized versions and avoid duplicates. Copy a complete folder from [skills](skills/) or a single experimental folder from [lab](lab/) into `%USERPROFILE%\.agents\skills` on Windows or `~/.agents/skills` in WSL.
2. Start a fresh session and select the skill by name, for example `$think` or `$expand-my-horizons`. Installed skills can also be selected automatically.
3. For continuing projects, merge [the portable instructions](native/AGENTS.md) into your project rules without weakening local restrictions. They request outcome checks and preserve decisions and review boundaries. Instructions guide behavior and cannot guarantee compliance.

**Upgrading** — Replace saved calls to `editor` with `$express`. `think` now includes Search and Innovation. Replace calls to `search-and-innovation`, `thought-partner`, `think-with-me` and `challenge-me` with `$think`. Move unmodified copies you intend to replace or retire to a backup outside both skill directories. Record their original locations. Keep personal variants in place. Check that a fresh session lists each selected skill once. To roll back, set the new copies aside, restore the originals and check again.

## Maintenance and reporting

The maintainer, [xiongxianfei](https://github.com/xiongxianfei), reviews changes, checks compatibility and licensing, and publishes updates. Use GitHub issues for ordinary feedback. Follow [private reporting instructions](SECURITY.md) for sensitive concerns.

## Contributing

Start with a problem you encountered, an expert practice or a result worth repeating. The [contribution guide](CONTRIBUTING.md) shows how to turn it into a small, safe example. The [evaluation guide](benchmarks/EVALUATION.md) explains how to check delivery, independent learning and the effort a user spends.

## Licensing

All recommended skills, Lab skills and short prompts are licensed under [Apache-2.0](LICENSE). When redistributing a single skill, include the root license and mark any files you modified.

This edition includes work by xiongxianfei originally published in [Skillsmith](https://github.com/xiongxianfei/skillsmith/tree/ae71fc8cbb0680db3289d2341b7b8ebf05803971).
