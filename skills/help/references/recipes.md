# Prompts worth copying

Swap in the real paths, skills, and done checks. Informal wording works.

## Understand

- `mode read <thread>. restate the underlying issue in your own words, in plain english.`
- `in-your-own-words <long or messy ask>`
- `reframe "two workers sometimes do the same job." what technical terms describe this?`
- `mode use no-prose to audit AGENTS.md. Which rules could a check enforce?`
- `sharpen <the prompt you're about to send>`
- `mode investigate why <symptom>. give me what we know, what data you used, and your best hypotheses. don't change any code yet.`
- `use how to understand <subsystem>. then use why to find out why it broke recently.`
- `recall my work on <topic> from last week, then read <issue>.`
- `mode investigate repeated checkpoint steps in my recent <project> chats. Show which steps added evidence and which guidance has already changed.` See [Investigate workflow overhead](../../mode/playbooks/investigation.md#investigate-workflow-overhead).
- `teach me why you implemented it this way and not <other way>. what did you trade off?`
- `mode take over this branch. read the decision log, find what's done, and continue. don't redo finished work.`

## Build

- Bug: `mode <symptom>. repro first, then fix and verify.`
- Bug in an app: `mode repro this with /verify-<app>. if it repros on main, fix it and show me a video as proof.`
- Bug with a cheap test: `mode repro <bug> first. if there's a cheap test path, tdd it. then fix and rerun.`
- Feature: `mode add <behavior>. <current output> stays byte-identical. verify both.`
- Refactor: `mode move <code> into one module, zero behavior change. record the current output first and prove it's unchanged after.`
- Perf: `mode <operation> takes <time> on <fixture>. trace it, fix the measured cause, show me before and after.`

## Design and plan

- `mode prototype a few options for <feature>. take screenshots or videos for me to compare.`
- `mode we need <feature>. architect it first, and answer open questions with prototypes. let me review before proceeding.`
- `mode write a tutorial for how i would use <new package> first. then teach me why it beats the current one.`
- `ask arena for a second opinion on this thread and our approach.`
- `mode turn this design into a plan. small verifiable PRs, each with its own verification steps.`
- `mode plan the migration of <library> to <target>. small verifiable PRs. the result must match the original exactly, bugs included.`

## Review and ship

- `interrogate the whole branch, but skeptically. don't change anything yet. no nitpicks unless it's a real bug or regression.` Read the dismissals too.
- `create-formal-verification-skill prove <property> holds in <module>, even when <steps> interleave or retry.` After merges or refactors in that code: `maintain-formal-verification-skill`.
- `swarm check every package under <dir> against its check script. one worker per package. one report.`
- `mode open the pr. small ordered commits, evidence in the description.`
- `mode babysit this pr. get it green.` For status only: `mode check on pr <number>. anything outstanding?`
- `mode land the stack.`

## Away and back

- `mode im going to bed. <goal> in a fresh worktree off <base>. done means <checks>. keep a decision log. don't ask me before committing. continue until done. if you're truly stuck after a few hours, stop and write up why.`
- `show-me-your-work catch me up on what you did last night.` Read its Attention section first.
- `ketchup` catches you up on this chat since your last message and lists every call that waits on you.
- `mode full autopilot on this queue. each item is independent.`
- `mode autopilot these changes but stack them, don't ship. i'll land the stack.`
- `reflect capture what we learned so the next run doesn't repeat it.` Approve only edits that change a future decision.
- `bro` restates the last reply in plain words.
