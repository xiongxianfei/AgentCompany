# Project Kickoff

Experimental companion to AgentCompany’s `start-project` prompt. Try it when the first thing worth building is unclear. The [skill](SKILL.md) works independently after copying this folder to a skill directory.

## Try it

```text
Help me start this project. Walk through one real use with what I already have. Find the first place it breaks down and recommend the simplest way to test that choice. Respect the scope I give you. Check whether someone can use the result without our chat.
```

```text
$project-kickoff Help me start a lending library. Our spreadsheet already tracks tools and borrowers. People arrive to collect tools before the owner confirms. Jo requested the drill for Friday. Sam offered Saturday instead. Jo has yet to reply. Show me one usable pickup notice here. Leave the sheet alone.
```

A useful notice tells Jo to wait for confirmation. It preserves Friday as the request and Saturday as the offer. Now let Jo accept Saturday and have the owner confirm it. The notice should enable collection on Saturday. A new inventory system would leave the original communication failure untested.

## What would justify keeping it?

In the Notes project, a shorter journal draft lost one of two ideas. The existing prompt already asks for a standalone result and a realistic check. Extra instructions cost attention and may turn a simple request into a planning exercise. The added value of this skill remains unverified.

Compare the same request alone, with the existing prompt and with the skill in separate fresh sessions. Give another reader just the notice. Ask when they would travel and why. Compare errors, unnecessary questions and effort. Repeat with a different project where an existing tool already suffices and one where an actual build is requested. A request to correct a typo should still get just the correction. Keep the simpler approach if the skill adds no repeatable benefit.
