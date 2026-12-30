# AgentCompany

**We want everyone to have the power to build a better world with AI.**

AgentCompany offers examples, prompts and Codex skills. Try [a decision](#try-it-on-a-decision) or copy a prompt into any chat without installing anything.

- **Results.** Do better work and take on projects you couldn't manage alone.
- **Growth.** Explore unfamiliar ideas and develop your own judgment.
- **Creation.** Work with AI to discover and make things neither of you imagined at the start.

[Getting started](handbook/getting-started.md) · [Start a project](handbook/starting-a-project.md) · [Best practices](handbook/best-practices.md) · [Prompts](PROMPTS.md) · [Codex skills](#recommended-skills) · [Setup](#optional-codex-setup) · [Paper guide](handbook/daily-work.md)

![Four scenes. A person's orange circle meets AI's blue circle. The person's abilities grow beyond the original dotted line. Together they reach past both boundaries, where a golden whale takes shape.](docs/vision.png)

## Try it on a decision

Try this on paper or in your usual chat. To practice, write your sentence before looking at the answer.

```text
Eight hires lack software seats. We have three empty seats. Two are reserved for another team. We can use the third. New seats cost $30 each per month.

Check my $150 monthly estimate. Give my manager a one-sentence forecast of the extra cost.
```

<details>
<summary>Check your decision</summary>

“We can reassign one seat, so seven new seats will cost an extra $210 a month.”

The manager needs a forecast, so leave approval out. How much spare capacity can we actually use? If the other team releases one more seat to us, the sentence should say six new seats at $180 a month.

**When can you stop checking?** Suppose one seat is available and two are uncertain. At $30 per seat, sold individually, the extra cost is $150 to $210 a month. “Will $210 cover it?” Yes. “Exactly how much will we pay?” Check the reservations first.

**Fixing this every month?** “Correct today’s forecast and update a copy of my usual sheet for next month. Count only seats we can reassign. Show me what happens when one more seat is released. Leave ordering to me.” Keep the pricing rule with the calculation. If seats come only in packs of ten at $300, both six and seven new seats cost $300.

</details>

## Use it on your work

Start with something you're curious about, a draft you can share or a past attempt. Switch from practice to advice at any time.

- **I wonder what this could become.** “We found an old recording of our choir. What could we try with it at rehearsal?” [Explore an unfamiliar idea](lab/expand-my-horizons/README.md#try-it) (experimental) or [try a first version](handbook/starting-a-project.md).
- **I need an answer.** Say who needs to do what. Ask [think](PROMPTS.md#think) for advice. For routine work, ask directly. “Just the result” skips coaching.
- **I’m still piecing everyone’s work together.** “Turn these files into a kit the trainer can use offline. Try it with just the kit. Leave sending to me.” Try [take-over](PROMPTS.md#take-over) or [check what still needs you](handbook/finishing-work.md#what-if-i-might-join-in).
- **Something feels wrong.** Describe what happened. [Trace a failed attempt](PROMPTS.md#step-back) or [find what a report leaves out](handbook/best-practices.md#did-we-cancel-fewer-lessons).
- **I need a better idea.** Start with the last attempt. [What could a choir try tonight](handbook/starting-a-project.md#would-a-perfect-solution-help) before building an app?
- **I want to try first.** “Let me decide what to check. Wait for my answer.” Try [teach-me](PROMPTS.md#teach-me) for practice in another setting.
- **Could I do it tomorrow?** [Turn a finished conversation into a practice question](handbook/independent-practice.md), or download [practice.html (Chinese)](docs/practice.html) and open it locally. Decide twice before seeing the explanation. Save a fresh case for later, or check your next real decision against the original records.

If your usual tools work, keep the check and stop there. You can [work on paper](handbook/daily-work.md) without sharing your notes.

## Recommended skills

Open the [interactive maps (Chinese)](docs/maps.html) locally to find help, compare skills and explore what to improve next. To combine work from several people or assistants, choose **合稿交付** on the first screen and copy the request. See [how to maintain the maps](docs/CAPABILITIES.md).

Open a question for an example. Copy the prompt's text block and add your request. In Codex, [install the skills](#optional-codex-setup) you use often. The [project instructions](native/AGENTS.md#adapt-to-the-work) help Codex choose how to respond even when you omit the skill name. Automatic selection can miss.

For help with wording, [start with what the reader should understand or do](handbook/getting-started.md#help-with-wording). Otherwise choose by [what you need right now](handbook/getting-started.md#choose-by-what-you-need) or [see the judgment behind a clearer request](handbook/best-practices.md).

- **[What am I missing?](#think-through-a-decision)** Clarify your goal, test a cause or get a recommendation. See what evidence could change it. [Prompt](PROMPTS.md#think) · [`$think`](skills/think/SKILL.md)
- **[How do I ask for what I mean?](#find-the-right-term)** See a concise rewrite and why it works, or check a term in context. [Prompt](PROMPTS.md#terminology) · [`$terminology`](skills/terminology/SKILL.md)
- **[What would count as done?](#agree-on-a-task)** Draft a task someone else can verify. Spot a shortcut that would pass the checks but fail the user. [Prompt](PROMPTS.md#task-writer) · [`$task-writer`](skills/task-writer/SKILL.md)
- **[How can I do this myself next time?](#learn-a-method)** Find where you're stuck. Get a walkthrough or try first. Practice spotting the decisive clue in an unfamiliar case. [Prompt](PROMPTS.md#teach-me) · [`$teach-me`](skills/teach-me/SKILL.md)
- **[How will the reader take this?](#edit-for-the-reader)** Get an edit, translation or feedback on writing or speech. Learn how one choice changes the meaning. [Prompt](PROMPTS.md#express) · [`$express`](skills/express/SKILL.md)
- **[What can we rely on?](#hand-over-a-project)** Get a read-only handover. Check what was accepted, what works and where to resume. [Prompt](PROMPTS.md#wrap-up) · [`$wrap-up`](skills/wrap-up/SKILL.md)
- **[What should I remember from this?](#learn-from-a-decision)** Turn a success, mistake or correction into a lesson with limits. Check whether reuse helped. [Prompt](PROMPTS.md#capture) · [`$capture`](skills/capture/SKILL.md)

All [prompts](PROMPTS.md) work without installation. Six are prompt only — [clarify](PROMPTS.md#clarify), [step-back](PROMPTS.md#step-back), [start-project](PROMPTS.md#start-project), [take-over](PROMPTS.md#take-over), [handoff](PROMPTS.md#handoff) and [unslop](PROMPTS.md#unslop). See [evidence and limits](PROMPTS.md#evidence-and-limits) for what has been tested. Try new ideas in the [experimental Lab](#experimental-lab).

## Optional Codex setup

**Install all seven in a fresh user directory.** From a clean AgentCompany checkout beside `PROMPTS.md`, run this in a Linux shell (including WSL or a Codex Cloud task). Check that the checkout contains the revision you want.

```sh
mkdir -p "$HOME/.agents/skills" && cp -Rn skills/. "$HOME/.agents/skills/"
```

This copies the seven complete folders in [skills/](skills/). It skips existing files, so use a fresh destination for a consistent version. The [Lab](lab/) stays separate. This repository tracks its own [verify](.agents/skills/verify/SKILL.md) skill and ignores other local installs under `.agents/skills/` and settings under `.codex/`.

**Codex Cloud.** Each task has its own [workspace](https://learn.chatgpt.com/docs/environments/cloud-environments). A successful copy does not guarantee that the skill picker will list the skills. If a name is missing, ask directly, for example, “Read `~/.agents/skills/think/SKILL.md` and use it to evaluate my plan.” With a current checkout, you can also use `skills/think/SKILL.md` directly without installing anything.

**Install one skill or check an existing copy**

1. **Look first.** In your usual project, type `$` or run `/skills` in Codex CLI. Even a new project can see your personal skills. If the version you want is there, skip to step 4.
2. **Choose one location.** For one project, use its `.agents/skills/` directory. For personal use, choose `%USERPROFILE%\.agents\skills` on Windows or `~/.agents/skills/` in WSL. Each environment has its own home.
3. **Copy one complete folder.** On GitHub, choose [Code → Download ZIP](https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives) and extract it. Beside `PROMPTS.md`, open [skills](skills/) or the [Lab](lab/). Copy one folder, such as [think](skills/think/), to your chosen location. Keep customized copies intact.
4. **Check the copy you will use.** Open a fresh session in the project. If the update is missing, [restart Codex](https://learn.chatgpt.com/docs/build-skills#create-a-skill) before copying again. Check the location and files. For example, `think` can appear with just `SKILL.md` even if the [worked examples](skills/think/references/methods.md) in `think/references/` are missing. Try a familiar [example](#examples).

**Seeing the same name twice?** [Check both locations](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills). Look in `.agents/skills` and `.codex/skills` in your home directory and in `.agents/skills` from the current directory up to the repository root. To [disable just one copy](https://learn.chatgpt.com/docs/build-skills#enable-or-disable-local-codex-skills), use its absolute `SKILL.md` path. A rule using the name affects both.

**Using the [Codex skill installer](https://learn.chatgpt.com/docs/build-skills) instead?** Give it the GitHub URL for one skill folder at the revision you want. Check where it installed the skill before retrying. A batch can stop at a duplicate after installing earlier entries.

**When the choice matters, name the skill.** For example, type `$express` before your editing request. Codex can select a skill automatically. Starting with [CLI 0.176.0](https://learn.chatgpt.com/docs/build-skills), the model’s initial list shows names and locations by default. A description visible in the picker may be absent from that list.

For continuing projects, merge missing instructions from [`native/AGENTS.md`](native/AGENTS.md) into your [active project instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md) without weakening local restrictions. The [root `AGENTS.md`](AGENTS.md) is for maintaining AgentCompany. Check for `AGENTS.override.md` first. Even an empty one can hide `AGENTS.md` in the same project directory.

If your CLI supports `codex debug prompt-input`, run it from your usual working directory. Keep the output private. Check that your own rules and the added guidance appear. Visibility alone cannot guarantee compliance.

**Moving from Project Kickoff?** Use the [start-project prompt](PROMPTS.md#start-project) without installing anything. Try the [pickup example](handbook/starting-a-project.md#what-happened-last-time). Before updating a checkout linked to your skill directory, back up the actual `project-kickoff` folder outside that checkout and all skill directories. Keep a custom copy or point its link at the backup. To retire it, move the copy or remove just the link. To roll back, restore the folder or relink to the backup and check in a new session.

**Upgrading** — Replace saved calls to `editor` with `$express`. `think` now includes Search and Innovation. Replace calls to `search-and-innovation`, `thought-partner`, `think-with-me` and `challenge-me` with `$think`. Move unmodified copies you intend to replace or retire to a backup outside all skill directories. Record their original locations. Keep personal variants in place. Check that a fresh session lists each selected skill once. To roll back, set the new copies aside, restore the originals and check again.

## Examples

Use the named skill if installed. Otherwise copy its prompt from the [catalog](PROMPTS.md) and add the request without the skill name.

### Think through a decision

Try `$think Help me clarify what this budget email should achieve.` Or copy the [clarify prompt](PROMPTS.md#clarify). Even if the reader can approve spending, you might want only a cost estimate. Check what the email should ask them to do. See [how a conversation changes the plan](skills/think/references/methods.md#when-the-goal-changes). A clear request goes straight to the work.

Try `$think We agreed twice to change our pickup address, but the courier still shows the old one. Should I submit it again?` Find out [what happened to the original request](skills/think/references/methods.md#before-trying-again) before risking a duplicate.

Try `$think We need to match supplier records offline. What can we reuse?` If the project already settles the question, it answers directly. Otherwise it looks for suitable methods, checks their limits and suggests a small test for any new idea.

Try `$think Customers keep calling us about late orders. Should we add staff?` Check when the orders first appeared on the call list. A missing order and an order waiting for a caller need [different fixes](skills/think/references/methods.md#when-two-causes-fit-the-same-symptom).

Try “The change merged and works on Windows. Can we close the rollout?” If WSL was also promised, [check what the evidence covers](skills/think/references/knowledge.md#what-can-we-conclude) before declaring success.

Use [decision lessons](skills/think/references/knowledge.md), [research choices](skills/think/references/research.md) and [worked methods](skills/think/references/methods.md) when a decision turns on a hidden constraint, an uncertain precedent or competing causes. A useful check changes the plan or explains why it holds. For a [research handoff](skills/think/references/research.md#research-handoff), ask which records support a recommendation and what could change it. Existing notes can be enough.

If you start weighing the options yourself, `think` leaves room for your call. Compare [choosing a check with interpreting the evidence](skills/think/references/methods.md#how-much-help-to-give). Ask for a critique or recommendation to get it directly. Check that new information changes the plan, figures or wording when it should.

### Find the right term

Try `$terminology Refine “Are we done?” Only the Windows and WSL release checks remain.`

> **Original** — Are we done?
>
> **Rewrite** — Has the release passed both the Windows and WSL checks?
>
> **Learning note** — A teammate might say yes after checking only their own platform. When several checks must pass, name the ones a single answer could hide.

Ask for “just the rewrite” to skip the comparison and note. Clear wording can stand unchanged. A term question gets a direct answer. If “remember my work” could mean resuming a task or reusing a lesson, expect a brief question first.

See [how to choose a better question](skills/terminology/references/questioning.md) when a proposed fix hides the goal or a check covers only part of the claim. The short prompt works on its own.

### Agree on a task

[Delegating an investigation?](skills/task-writer/references/delegation.md) For substantial work, [separate the decision, evidence, deliverables, checks and authority](skills/task-writer/assets/task-brief.md) so the owner can review the terms and the worker can choose how to proceed. “Maybe we need a planning tool” leaves room to discover that a change to an existing calendar is enough.

Try `$task-writer Turn our discussion into a task for review.` A [dinner plan](skills/task-writer/references/everyday-example.md) can fit in a paragraph. For a [monthly export](skills/task-writer/references/feature-example.md), a file can have the right row count and still omit a transaction. Check each expected entry exactly once.

Try “The customer approved the poster. We changed the design and the same approval email arrived again. Draft a check for the print clerk.” If approval covers only the design the customer saw, [when the second copy arrives](skills/task-writer/references/sequence-example.md) matters. A check that simulates both emails before the edit could miss a late approval applied to the wrong design.

You can supply and approve a task in one message. Give the description its own paragraph. When writing is permitted, approval should save that exact text in the [task file](skills/task-writer/assets/task-brief.md), even if the work must wait. To start work too, say so outside the description in the same message or later. Check the file you named for the original text and, after an attempt, the outcome or blocker under Results. Append corrections. For changed scope or acceptance criteria, approve a new task referencing the original.

For feedback alone, quote the whole message you plan to send. If you want a saved revision, name the draft file. Check that only the draft changed. Read the message without the draft label. Can the recipient tell what to save, where to save it and when to start? For sensitive work, [limit tool access](SECURITY.md#what-we-protect) to the intended folder. Use read-only access for feedback alone.

### Learn a method

Try `$teach-me I added the hours for every task. Can you check my estimate?` The sum may be right for total labor while overstating elapsed time. Ask for a walkthrough to see why, or say “Let me try first” to practice. Try [changing just the start time](skills/teach-me/references/teaching-methods.md#when-to-step-back) to see when a shorter task delays the finish.

Try `$teach-me I checked the page count before sending a guide. Let me test my own check.` Can you think of a printout that would fool it? [Compare your idea with a worked example](skills/teach-me/references/teaching-methods.md#how-far-does-the-check-reach).

Try `$teach-me We saved money by picking the lowest hourly rate. I think the lowest rate always wins. Give me one buying decision in another field. No hints.` After you decide, [see how the size of an order can change the answer](skills/teach-me/references/teaching-methods.md#when-the-shortcut-picked-the-winner). For more examples, [choose a case by the learner’s reasoning](skills/teach-me/references/practice.md).

### Edit for the reader

Try `$express Rewrite this email for a busy colleague. Explain one change. The estimate is ready. Could you review it before Friday?` If the edit opens with “Could you review the estimate before Friday?”, the note can explain why naming the estimate lets the request stand alone. When “it” would be unclear, name the item or give the context first. Ask for proofreading to keep the structure.

If a decision depends on what caused a result, [compare two rewrites](skills/express/references/examples.md#when-a-decision-depends-on-the-cause). The reader should see any important limitation even if they never read the learning note. Use the [language guide](skills/express/references/knowledge.md) for subtle wording choices. Routine proofreading skips both. Copy the entire `express` folder when installing.

By default you get a polished original and a translation. If an edit can help you make a similar choice again, you also get a short note. It names a [field and concept](skills/express/references/knowledge.md#choose-a-field-and-a-concept) when that helps you recognize or look up the pattern. For example, **Semantics · Scope** explains how moving *only* can change who may approve a refund.

An English draft with English instructions gives you English and Chinese. Ask for “just the revised English text” for a single copyable version without notes. See [how language requests interact](skills/express/references/examples.md#when-language-requests-overlap) when the draft, instructions and translation use different languages.

English edits can teach a pattern you can look up. For example, `enjoy to read` → `enjoy reading` illustrates a **verb pattern**. When a verb follows *enjoy*, use its *-ing* form.

### Hand over a project

Try `$wrap-up Review my day` to see what changed and what you can learn from it.

Try `$wrap-up What can the next shift rely on?` A signed receipt may close a delivery milestone while a playback check still shows missing audio. The next person needs to know which issue to pursue and what evidence would settle it. If a risk matters only on the next shift, check whether the usual instructions would catch it in time. Use the [handoff prompt](PROMPTS.md#handoff) when you want a starting message for another chat.

### Learn from a decision

Use the [standalone prompt](PROMPTS.md#capture) to extract a lesson in chat. For private records, install the full skill with its guide and helpers. Try `$capture What could our usual check miss, what should change and how would we know it helped?` To try [proactive capture](skills/capture/README.md#optional-proactive-capture), install the skill, include the optional [project instruction](native/AGENTS.md#optional-proactive-capture) and opt in. Suggestions stay in chat unless you authorize saving [structured Markdown notes](skills/capture/README.md#saved-note). Corrections link to earlier judgments without changing them.

Separately authorize [lookup across fields](skills/capture/README.md#reuse-a-lesson) with an optional [temporary cue index](skills/capture/README.md#preview-a-cue-index) or [append-only evidence of verified improvements or harm](skills/capture/README.md#record-reuse). A [weekly review](skills/capture/README.md#weekly-review) checks for missed lessons and actual effects. It only reports unless you opt into saving one [judgment from reflection](skills/capture/README.md#saving-a-judgment-from-reflection). Study 112 tested an earlier skill. The long-term effect on decisions is still unknown.

## Experimental Lab

The Lab preserves ideas you can try, the reasoning behind them and what happened when we tested them. Try a prompt directly or install its skill separately. The recommended skills work without the Lab.

**[Expand My Horizons](lab/expand-my-horizons/README.md)** · [Short prompt](lab/expand-my-horizons/README.md#try-it) · [Installable skill](lab/expand-my-horizons/SKILL.md)

Explore one unfamiliar concept in a short article connected to your interests. You can try applying it in another setting or just read. The skill adapts to feedback you provide. Daily delivery needs a separate schedule. Learning gains are unverified.

## Maintenance and reporting

The maintainer, [xiongxianfei](https://github.com/xiongxianfei), reviews changes, checks compatibility and licensing, and publishes updates. Use GitHub issues for ordinary feedback. Follow [private reporting instructions](SECURITY.md) for sensitive concerns.

## Contributing

Start with a problem, a possibility or a result worth repeating. See [what we want people to gain](docs/PRODUCT.md) and [how we design for it](docs/DESIGN.md). The [contribution guide](CONTRIBUTING.md) shows how to make a small, safe example. The [evaluation guide](benchmarks/EVALUATION.md) covers delivery, learning and effort.

## Licensing

The handbook, recommended skills, Lab skills and short prompts are licensed under [Apache-2.0](LICENSE). When redistributing a single skill, include the root license and mark any files you modified.

This edition includes work by xiongxianfei originally published in [Skillsmith](https://github.com/xiongxianfei/skillsmith/tree/ae71fc8cbb0680db3289d2341b7b8ebf05803971).
