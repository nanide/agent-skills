# Verify the result and open a PR

"It compiles" is not evidence. The [Prove It Works principle](../../skills/principle-prove-it-works/SKILL.md) makes the agent check the real artifact before it reports success, and your job is to make "the real artifact" checkable. This page covers stating a finish condition, vetting a measured number, generating a verification skill for your app, formally verifying a property tests rarely reach, opening the PR, and driving it to merged.

Verification is the slowest step in most agent work, because it's the step that usually waits on a human. Make the agent able to do it, and you stop being the bottleneck. Skip it, and running more agents only gets you more unchecked work to review.

![A prototype plane flies a real test course while she times it with a stopwatch and robots film and checklist the run; the terminal reads verify: pass, evidence: captured.](./images/verification.jpg)

## State the finish condition up front

Put what done means in the first prompt, in whatever words fit:

```text
$nanide:mode add json output to this command. text output stays byte-identical, the json parses, both run against the sample project. show me the evidence.
```

Now the agent has three checks it can run, not a mood to satisfy. When the reply comes back, it should carry the exact commands and outputs. If a check couldn't run, a good reply says "inconclusive". A confident reply without evidence is a warning sign.

Match the check to the change:

- A CLI change runs the real command.
- A UI change walks the changed flow in the running app. When it must match a reference pixel for pixel, the [Visual parity playbook](../../skills/mode/playbooks/visual-parity.md) diffs screenshots against a frozen baseline instead of judging by eye.
- A parser or migration replays a saved input.
- A perf change compares before and after profiles.
- A storage change reads back the written value.

Ask for the proof as an artifact you can inspect yourself: the failing test and then the passing one, a before-and-after video, the trace, the screenshot. If the fix already merged, ask for the same check again on the verified default branch. An artifact beats a plausible explanation, because you can challenge it without replaying the whole run.

For a small diff you don't fully trust, [`blast-radius`](../../skills/blast-radius/SKILL.md) finds what it could break elsewhere. It finds the one fact that makes the change safe and proves that fact by running code, not by arguing for it.

## Vet a measured number with `benchmark-checklist`

A before-and-after number is the easiest evidence to get wrong by accident. A warm cache, a debug build on one side, or work that never ran inside the timed region can each produce a convincing speedup. Before you report or act on a number, type:

```text
$nanide:mode use benchmark-checklist to vet the export speedup before it goes in the pr
```

[`benchmark-checklist`](../../skills/benchmark-checklist/SKILL.md) asks seven questions and wants evidence from a run for each:

1. What limits the number, and why isn't it double?
2. Did every side run tuned the way production runs?
3. Does the result break a physical limit, like disk bandwidth or core count?
4. Did anything error or return wrong output?
5. Does it reproduce over alternating runs, with a median and a range?
6. Does it matter end to end, on the path a user waits on?
7. Did the work actually happen inside the timed region?

The verdict comes back as faster, slower, no measurable difference, or inconclusive, with the run count, range, and limiter. It says inconclusive when it can't name the limiter or a side ran untuned. `$nanide:mode` already runs the checklist inside the Perf issue and Hillclimb playbooks, so request it separately when you measured something outside them, or when someone else's number looks too good. It's the working form of the [Explain the Number principle](../../skills/principle-explain-the-number/SKILL.md).

## Create a project verification skill

The UI bullet above hides a real requirement. The agent needs a scripted way to drive your app. If your project has one, great. If not, run:

```text
$nanide:mode use create-verification-skill.
```

[`create-verification-skill`](../../skills/create-verification-skill/SKILL.md) interviews the repository, not you. It works out what a user touches, how the app launches locally, what can drive it (an existing harness first, otherwise browser and CDP, a PTY, or plain HTTP), what evidence proves behavior, and whether two instances can run side by side. It asks you only what the code can't answer.

It writes `verify-<app>/` under the repository's established skill directory, agent-facing instructions with exact Launch, Doctor, Drive, Evidence, and Cleanup sections, a Helpers section for any script it ships, plus a feature map under `features/` that indexes what the app does and what result proves each feature works. The skill ships a [worked feature-map example](../../skills/create-verification-skill/references/feature-map-example/) with a README index and one file per feature using the four required H2s. Before handing it over, the generator proves the skill once end to end: launch, doctor check, drive one feature, capture evidence, clean up, then confirm the evidence survived the cleanup. If that proof fails, don't use the output.

From then on, "verify it in the app" is a step any agent can execute, in this repo, with no setup conversation. Name it in the prompt when you want the proof in a specific form:

```text
$nanide:mode build the bulk-archive action. use the repository testing tools and runbooks to verify your changes and show me a video and screenshots as proof.
```

```text
$nanide:mode repro this with the repository testing tools and runbooks. if it repros on the default branch, fix it and show me a video as proof.
```

Once the verify skill works, a [`swarm`](../../skills/swarm/SKILL.md) can split a full pass by feature-map entry and aggregate the results. A swarm of verifiers also confirms a perf win over a big enough sample, or fuzzes the app for regressions before a PR ships.

Treat the verification skill as infrastructure, not a one-off. Commit it, so every person and every agent on the team drives the app the same way. Then [build the lever](../../skills/principle-build-the-lever/SKILL.md). When agents keep writing throwaway scripts to click through the app, ask for a small control CLI that the skill calls instead. Agents spend fewer tokens, and every run becomes repeatable. A CLI that agents use well has these traits:

- A few composable commands, each doing real work, rather than many thin ones.
- A `--dry-run` option on anything destructive.
- Subcommands that reveal features gradually instead of all at once.
- Error messages that say what to do instead.
- Rich `--help` text.
- Machine-readable output, such as JSON.

While you're there, make the dev setup repeatable too: seeded data, test users, and one command that brings the environment up the same way every time.

## Keep the verification skill honest

Apps change, and feature maps go out of date. Run this when the app changes or on a schedule you explicitly request:

```text
$nanide:mode use maintain-verification-skill.
```

[`maintain-verification-skill`](../../skills/maintain-verification-skill/SKILL.md) audits the generated skill: one read-only source reader per feature in parallel, then one live pass that drives every mapped feature. It ends in exactly one of three outcomes. `clean` means full coverage and nothing to ship. `changed` means verified local corrections to the skill's own directory. An authorized publication collects them in one PR. `blocked` names the blocker. It never edits product code. If the live pass catches a product regression, it reports the regression instead of hiding it with a doc edit.

## Prove a property with a formal verification skill

A verification skill proves the paths you drive. Some bugs live on paths nobody drives: two retries that overlap, a lock that expires mid-write, a state change that arrives out of order. Tests rarely reach those cases. For code where such a bug is costly, run:

```text
$nanide:mode use create-formal-verification-skill.
```

[`create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md) picks the target from the code: a promise the code makes, where a break harms users and tests rarely reach the case that breaks it. It picks the strongest target, not the easiest to verify. Name an area or a bug to start there instead:

```text
$nanide:mode use create-formal-verification-skill on the job lease and retry logic. a job must never run twice at once.
```

The question picks the tool. Whether events can happen in a bad order suits a model checker over a small model of the design, and TLA+ is the default for that in any language. Whether the code behaves for every input suits a verifier that runs on the code. If no verifier runs on your language, the agent says so and tests the real code with generated inputs, not a hand-written model of the function. A property that must hold at every size can need a proof. The agent tells you which tool it chose and why.

It verifies one property and shows that property failing on a broken variant of the code, because a check you've never seen fail proves nothing. When the current code already breaks the property, you get the counterexample as a short sequence of steps in your code's terms. The property stays as stated, so the finding stays a finding. Product code doesn't change unless you ask.

It writes a project-local skill that tells the next agent whether a change touches the verified code, how to run the check with one command, and how to tell a real bug from a modeling error. Before handing it over, the generator follows that skill once on a scratch change that breaks the property, and the check must catch it. The handoff says what was verified, with which tool and bounds, what the check found, and what it doesn't cover. A pass covers the model or the bound, not the whole system.

The skill also records which code each check covers and the commit where the check last matched it. Merges and refactors that skip the skill can leave the check passing on a description of code that's gone. After them, ask mode to use [`maintain-formal-verification-skill`](../../skills/maintain-formal-verification-skill/SKILL.md). It updates the verification from the code, reruns it, shows that each updated check can still fail, and tells you whether each failure is drift in the verification or a bug in the code.

## Show the behavior as a statechart

A counterexample in model terms convinces you. The PM or designer who owns the behavior needs to see it in their terms. Run:

```text
$nanide:mode use statechart to show what the user sees when they edit a note offline
```

[`statechart`](../../skills/statechart/SKILL.md) checks a TLA+ model and draws a Mermaid chart in the reader's words. A view module supplies state and step labels. It can show flat states, nested states, or parallel regions. The report lists the shortest paths to broken rules and any rules that could not be checked. A chart marks states as `breaks` or `mayBreak` when all or only some of their underlying model states break a rule.

Run the launcher from a scratch directory with an explicit output directory. Replace `/path/to/nanide-plugin` with the root of your installed Nanide plugin.

```sh
/path/to/nanide-plugin/skills/statechart/scripts/statechart Model.tla --config Model.cfg --view view.mjs --out output
```

The command writes `report.md`, `chart.mmd` when the chart budget permits, and TLC output. The output directory must be new or empty. Set `TLA2TOOLS` to a TLC 1.7.4 JAR and use Java 11 or later, or let mise install the pinned tools. Follow the [rendering reference](../../skills/statechart/references/render.md) to produce an SVG with Pele.

To inspect a Lean 4 theorem, run the launcher with its file and declaration name in a scratch copy of the project.

```sh
/path/to/nanide-plugin/skills/statechart/scripts/statechart Example.lean Example.myTheorem --out proof-output
```

Use Lean v4.34.1. Open `lemmas.mmd` for dependencies. When a theorem has tactic steps, open `proof.mmd` for the proof tree. The report identifies gaps, native code, and custom axioms. Exit 0 indicates a closed proof using the supported standard axioms. Exit 1 reports a finding. Exit 2 reports an input, toolchain, or compiler error.

This replaces the former `statechart.mjs from-spec` and `from-chart` commands. Chart-to-spec generation, `--fixed`, `--against`, mapping modules, and integrated PNG rendering are no longer supported. Replace mapping modules with view exports named `state`, `step`, `group`, `colors`, and `title`. Read `report.md` instead of `stories.md` and `summary.json`.

Before handing off a model of code, replay each bug path against the real code. Treat a path that does not reproduce as a possible modeling error. A model-checking pass covers only the stated model and bounds.

## Open the PR

Use [`$nanide:mode`](../../skills/mode/SKILL.md#work-on-a-pr) for PR work. It routes body and title edits to shared writing instructions, creation to Opening a PR, code review to Interrogate, status and repair to Babysit, and landing to Shipping. Requesting one action does not authorize the others.

```text
$nanide:mode open the pr. small ordered commits, evidence in the description.
```

The [Opening a PR playbook](../../skills/mode/playbooks/opening-a-pr.md) uses an appropriate worktree, preserves completed phase commits, cleans the diff, follows the repository PR runbook, attaches the created PR when the host supports it, and returns its link. It does not squash or amend completed phases without a request. Five narrow PRs beat one fat one, and stacked follow-ups beat a growing branch.

## Drive the PR to merge-ready with Babysit

An open PR starts collecting blockers immediately. Checks fail, reviewers comment, trunk moves. Hand that churn to the [Babysit playbook](../../skills/mode/playbooks/babysit.md):

```text
$nanide:mode babysit this pr. get it green.
```

Babysit watches the PR, with a bundled watcher on GitHub or the Origin CLI when it's available, and takes blockers in order: conflicts, then review threads, then CI. Every known fix batches into one push, so the checks restart once instead of after every fix. The comment triage is skeptical, because humans and bots file real catches and noise in the same list. A real finding gets a fix, and noise gets a concrete disproof in the report. Posting replies requires authorization under the active instructions. When all you want is status, ask smaller and Babysit answers without starting the loop:

```text
$nanide:mode check on pr 123. anything outstanding?
```

Active PR repair stops at merge-ready. It never merges, even with everything green, because merging is a different decision.

## Land the stack with Shipping

Green is not the same as safe. When you're ready to land, say so:

```text
$nanide:mode land the stack.
```

The [Shipping playbook](../../skills/mode/playbooks/shipping.md) verifies each PR independently before it arms anything. Shipping reuses an independent verdict that still covers the required behavior, head and parent. Otherwise a verifier who did not write the change exercises it. Then Shipping lands only the contiguous verified run from the bottom, one PR at a time through GitHub by default or Origin when its CLI is available, and reports the first PR that breaks the chain. A verified PR sitting above an unverified one waits, because merging it would pull the gap in underneath.

Next: [Run work while you sleep](./07-overnight.md).
