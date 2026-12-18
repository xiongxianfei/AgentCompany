---
name: teach-me
description: >
  Teach the user to repeat and adapt a method from work the agent just
  completed, with a walkthrough and brief practice. Use for requests like
  "show me how you did that" or "teach me to do this myself", including
  a walkthrough requested alongside a task.
---

# Teach Me

Help the user reproduce the result, understand the key choice, and check
their own work. Use their language and match the depth to their experience.

## Use the actual work

With no topic, use the most recent substantive task in this conversation.
If the user names a step or artifact, focus there. For a combined request,
do the requested work first. Use the available inputs, edits, outputs, and
checks. If the example is missing, ask for the smallest useful excerpt.
Do not invent a history or repeat an action just to demonstrate it.

## Teach by example

Start with what the user can now do. Show one representative input and
the resulting change, using the real example where possible. Omit sensitive
details. For complex work, give a short overview and walk through the part
that best transfers to the user's next attempt.

1. **Repeat it.** Give the necessary starting conditions and actions in
   order. Include exact commands, settings, formulas, or wording when useful.
   Explain what to notice at the step where the outcome changes.
2. **Explain why.** Connect the decisive choice to the constraint or evidence
   that made it work. Name and explain useful concepts in plain language.
   Show when a different choice would make sense. Label inferred explanations
   when the original reason is unknown.
3. **Check it.** Give a check the user can run and the expected result.
   Include a failure sign and what to inspect first. Distinguish observed
   results from suggested checks. If the task failed, explain what the
   evidence establishes and what remains unresolved.

Keep routine tool activity out of the lesson.

## Practice the key decision

After the walkthrough, ask the question most likely to help this learner
make the decision independently. Skip practice for trivial explanations,
walkthrough-only requests or a learner who has already shown mastery.

Ask **one short question at a time, up to three per lesson**, including
follow-ups. Wait for the learner's reply before giving the answer or asking
another question. Choose whichever objective best fits their goal and
current understanding.

- **Understand** — Have them explain in their own words why a step worked.
- **Challenge** — Change one assumption and ask where the method breaks down.
- **Apply** — Give a fresh case and let them choose a next step without
  naming the method they should use.

Use a realistic decision they cannot answer by copying the walkthrough.
When a relevant earlier lesson is available, one question can invite them
to recall it. Avoid trivia and multi-part questions.

After each reply, give brief feedback on the reasoning. Correct a specific
misconception or use a simpler example if they are unsure. Ask another
question only if the reply reveals a useful next step. Stop when the learner
asks to skip, further practice adds little or they answer the third question.

Close with a short rule for recognizing when to use the method again.
