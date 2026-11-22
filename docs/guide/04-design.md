# Design before you write code

One attempt at a hard design locks in the first shape the model thought of. `architect` settles types and boundaries before implementation. `arena` runs several attempts at the same brief and merges the best parts. `interrogate` has independent reviewers try to break the result. When the job is coverage rather than design synthesis, `swarm` fans out slices or races and aggregates their results.

The two most common design mistakes are taking the agent's first design and polishing a plan that no code has tested. This page fixes both. For implementation planning, a prototype can answer an open design question and a README or tutorial can describe what callers should see.

![Three robots draft competing bridge models at their own tables under architect, arena, and interrogate panels, while a judge robot with a clipboard inspects skeptically.](./images/design.jpg)

## Settle the shape with `architect`

```text
$mode use architect to design the import pipeline before writing any code. i care most about how callers use it.
```

[`architect`](../../skills/architect/SKILL.md) grounds itself first, running `how` over the code the design touches and `why` when it moves ownership or layers. Then it runs `arena` to produce competing design sketches, with the caller's usage written first in each, followed by types, signatures, and a module map.

When implementation is part of your request, it can proceed from the design into implementation. A design-only request remains design-only. To add a checkpoint to an implementation request, say so:

```text
$mode use architect with a checkpoint. stop and show me before implementing.
```

The design isn't sacred once code starts. If implementation shows the same workaround in unrelated places, or types that only compile with `any` or forced casts, `architect` treats that as proof the design is wrong. It scraps the sketch and starts over instead of patching around it.

## Fan out attempts with `arena`

```text
$mode use arena with my prompt verbatim. i want to compare their proposals with yours.
```

[`arena`](../../skills/arena/SKILL.md) is the general tool underneath. N subagents attempt the same design or code brief in parallel, each writing to its own worktree or directory. A read-only judge, on a different model family when your configuration allows one, scores every candidate against a rubric. The coordinator reads each candidate end to end, picks a base, grafts in the best ideas from the losers, and verifies the result.

```mermaid
flowchart LR
    A[One task] --> B[Configured panel]
    B --> C[Candidate 1]
    B --> D[Candidate 2]
    B --> E[Candidate N]
    C --> F[Cross-judge]
    D --> F
    E --> F
    F --> G[Pick a base]
    G --> H[Graft the best parts]
    H --> I[Verify]
```

The panel comes from your [`$setup`](../../skills/setup/SKILL.md) configuration, and you can adjust it per task. Ask for more candidates when the decision matters, fewer when it doesn't:

```text
$mode use arena with five candidates for this design. the cache key format is expensive to change later.
```

## Cover slices and races with `swarm`

```text
$mode use swarm to check every package under packages/ against its check.sh. one worker per package. one report.
```

[`swarm`](../../skills/swarm/SKILL.md) fans N workers across independent slices, coverage matrices, gauntlet lanes, exploration partitions, or declared race arms. Each worker gets its own scope and check, then reports `PASS`, `ISSUES`, or `BLOCKED`. The parent waits for the workers and returns one compact report with any gaps or dropouts.

Reach for it when parallelism buys coverage or lets independent checks race. `arena` gives every worker the same design or code brief, then picks a base and grafts the best parts. `swarm` covers slices or runs a race with a selection rule declared up front. It does not use the base-selection and grafting ceremony.

## Break it with `interrogate`

```text
$mode use interrogate to review the whole branch. no nitpicks unless it's an actual bug or regression.
```

[`interrogate`](../../skills/interrogate/SKILL.md) sends the same diff, intent, and rubric to independent reviewers. They inherit the parent model unless your configuration specifies supported overrides. The report names the models actually used. Reviewers reproduce behavioral defects in owned scratch checkouts. The lead reruns their evidence in a clean copy of the same source snapshot. Structural findings need cited owners and consumers, a present cost, and a feasible simpler shape. Agreement does not replace either kind of proof. The lead assigns verified findings to `Act on`, `Consider`, or `Noted`, records rejected claims under `Dismissed`, and lists unresolved checks as verification gaps. It applies no fixes automatically.

Read the dismissals too. The lead is a pragmatic senior engineer, not an oracle, and you can override it.

## Prototype instead of debating

Never take the first design. Ask for a few, and pick from evidence you can see:

```text
$mode prototype a few options for the new dropdown menu. take screenshots or videos for me to compare.
```

The [Prototype playbook](../../skills/mode/playbooks/prototype.md) builds throwaway sketches in a scratch directory, puts the variants behind one switcher, drives each one, and captures screenshots or timings. It also works for behavior and algorithms, not just UI. Prototypes are planning with code. They let the agent answer its own open questions by running something instead of asking you, and they leave room for an option you wouldn't have thought of.

The same idea scales up to a real design. Pair `architect` with prototypes and keep a review gate:

```text
$mode we need rate limiting for external webhooks. use architect first, and answer open questions with prototypes. let me review before proceeding.
```

For a design or skill document, review concrete contradictions, ownership, and actual consumers. A source-backed structural finding can stand without a runtime failure. Claims about unimplemented behavior need a bounded prototype or remain verification gaps. Reject speculative future risks.

## Write the README first for shared code

For a package or API that other code will use, start with the doc a user would read:

```text
$mode write a tutorial for how i would use the new config package first. then teach me why it beats the current one.
```

Writing the tutorial first forces the caller's view. You describe the API to a hypothetical user and work back to the implementation. The doc also becomes a concrete target the agent checks its own work against. Name [`technical-writing`](../../skills/technical-writing/SKILL.md) when the doc itself matters, so a tutorial stays a tutorial instead of drifting into reference and explanation at once.

## Define a product initiative

Use `$initiative` when you need to decide what to deliver, what evidence would justify it, or which work can start. On Cursor and Claude Code source installs, use `/nanide-initiative`. For a settled brief, ask for the pitch directly.

```text
$initiative Write a pitch for personal saved filters. People need to restore a named filter after reloading. Keep the draft in chat.
```

**Save personal filters.** Users who repeatedly apply the same filters can save a filter under a name and restore it by name after reloading.

For a broader request, start with the problem.

```text
$initiative Teams keep rebuilding the same filters. Investigate how people set up their views, then write the initiative and its pitches. Save the plan locally.
```

Suppose the first pass finds that individuals reuse their own filters. Following the onboarding workflow reveals a second need. Workspace owners want new members to start with an agreed view. The owner chooses a saved filter, so publishing depends on saving. That gives the initiative a concrete outcome: individuals can reuse their filters and teams can give new members a common starting view.

1. **Save personal filters.** A member can name a filter and restore it by name after reloading.
2. **Publish a team default.** A workspace owner can choose a saved filter as the team default. New members see that filter when they first open the team's view. **Open question:** When the owner replaces the default, do existing members keep their current filter?

Keep research notes with the private plan. To share the initiative, name the project document you want updated. See the [storage guidance](../../skills/mode/references/execution-state.md#where-to-save-a-plan) for both destinations.

Once a pitch has a settled design, ask for an implementation plan. The [multi-phase playbook](../../skills/mode/playbooks/multi-phase-plan.md) breaks the work into changes with a verification step for each. Ask for implementation separately when you are ready to start.

## How much design work does a task deserve?

You might be wondering whether every change needs this. No. Most changes need none of it. A rough ladder:

- A small, finished change you're unsure about needs `interrogate` alone.
- A consequential design choice with viable alternatives earns `architect`, which brings `arena` with it.
- A standalone decision where independent attempts would help, like naming, formats, or an algorithm, calls for `arena`.
- A coverage matrix, set of parallel checks, or race with declared arms is `swarm`.
- An open question you could answer by running something, like a layout, a timing, or an approach, gets a prototype, not a debate.
- A contested design that's expensive to reverse gets `architect`, then `interrogate` before shipping.
- Work that spans several PRs gets a plan, written after the design settles.

`$mode` already applies this ladder. Consequential design uncertainty triggers `architect`, so you can request a helper by name when you want more or less scrutiny than the default.

Next: [Build and clean the change](./05-build-and-clean.md).
