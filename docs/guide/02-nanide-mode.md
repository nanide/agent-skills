# Route work through `$mode`

`$mode` is the front door. You give it a goal, it selects a playbook and tracks its applicable gates in a concise checklist, and calls the other skills as the steps need them. In this page you learn what a good prompt looks like, and how little of one you actually need.

![A dispatcher pulls a switch lever to route robots on rail handcars toward lit gates, under a $mode departure board listing BUG FIX, FEATURE, and INVESTIGATION.](./images/router.jpg)

## What happens to your prompt

```mermaid
flowchart TD
    A[Your prompt] --> B[mode]
    B --> C[Read the Principles section]
    C --> D{Match the task}
    D -->|Read-only question| E[Investigation]
    D -->|Defect| F[Bug fix]
    D -->|New behavior| G[Feature]
    D -->|Structure only| H[Refactoring]
    D -->|Measured slowness| I[Perf issue]
    D -->|Uncovered workflow decision| J[figure-it-out]
    E --> K[Verify and report]
    F --> K
    G --> K
    H --> K
    I --> K
    J --> K
```

The diagram shows the common routes. There are also playbooks for hillclimbing a metric, diagnosing runtime symptoms and captured traces, prototypes, visual parity, authoring and evaluating skills, autonomous runs, opening a PR, babysitting a PR or stack to merge-ready, shipping a verified stack, running a PR queue or a stack on autopilot, orchestrating project-scale programs, session pickup, pausing safely, multi-phase plans, and worktree cleanup. The [playbook directory](../../skills/mode/playbooks/) has the full set.

## Say the goal, not the ceremony

You don't write a spec. You say what's wrong or what you want, plus anything you already know that saves the agent time:

```text
$mode users get two notifications after a retry. repro first, then fix and verify.
```

That's a Bug fix prompt. "repro first" is a real constraint, not politeness, and the playbook honors it. Watch the todo list fill with the Bug fix steps. A skipped step stays visible with `skip: <reason>`.

## What goes in a prompt

A useful prompt carries up to five things, and each one fits in a sentence:

- **The goal.** Say what's wrong, or what you want.
- **The done check.** It must be able to pass or fail. "Make it better" and "work on it for an hour" aren't checks.
- **The proof you want to see.** Ask for the real command output, a video of the flow, the stored value, or a before-and-after number.
- **What you already know.** A symptom, a repro step, a log line, or a link saves the agent a search.
- **The real constraints.** "repro first", "don't change any code yet", "zero behavior change", and "let me review before proceeding" each change what the agent does.

Here's one prompt with all five:

```text
$mode the csv export drops its last row since yesterday's deploy. failing job id is 4812. repro first, then fix. done means the 60k-row fixture exports every row. show me the row counts before and after.
```

Two things are worth leaving out:

- **The how.** Say what to achieve, and leave the agent room to find a better path than the one you'd pick. The same goes for a list of skills, covered in the pitfall below.
- **Your theory of the cause, at first.** A stated guess narrows the search to wherever you pointed. Let the agent restate the problem before you share your hunch.

For a noisy report, such as a long thread or a vague bug, make the restatement the first step:

```text
$mode read this thread. restate the underlying issue in your own words, in plain english. don't change any code yet.
```

A misreading shows up in the restatement, before any code exists. Correct it there, and it costs you one message instead of one wrong fix. To request just the restatement, ask mode to use [`in-your-own-words`](../../skills/in-your-own-words/SKILL.md). It restates what the agent thinks your goals are and what problem you're trying to solve.

When you're unsure whether a prompt is aimed right, ask mode to use [`sharpen`](../../skills/sharpen/SKILL.md) on it before you send it:

```text
$mode use sharpen to improve my prompt, "write a migration guide for the v2 config format."
```

The rewrite asks for the expert approach, primary material, methods, and an outside check on the result. When an experiment could settle a choice, the prompt asks its executor to run it and recommend an option from the evidence. You keep the product decisions. Sharpen returns the prompt without running it. Read the rewrite, then send it, for example with `$mode`.

## Follow up short

When the conversation already carries the context, the prompt shrinks to almost nothing. All of these are enough:

```text
$mode do it
```

```text
continue
```

```text
keep going until done
```

Short follow-ups work because the current chat already carries the goal and constraints. If a fresh chat lacks that context, provide a handoff and invoke `$mode` again. [Set up Nanide skills](./01-setup.md#run-your-first-task) describes invocation.

## Steer the current task

The selectors here use Codex source-install names. [Provider adapters](../../providers/README.md#autocomplete-entry-points) and the [plugin guide](../plugins.md) give the corresponding selectors for other installations.

| Say this | What happens |
|---|---|
| “Use `how` to trace cancellation.” | Mode opens the named helper. |
| “Make this a Goal. Finish when both retry cases pass.” | Goal saves the accepted checks and starts tracking the current task. |
| “Include cancellation during backoff.” | The scope changes. An active Goal updates the affected checks. |
| “What has passed so far? Keep going.” | You get progress and work continues. |
| “Pause and save a handoff.” Then “Resume from the checkpoint.” | The agent stops safely and later picks up the next unfinished check. |
| “Check PR 42.” / “Watch until CI finishes.” | The first gets a single snapshot. The second observes the named condition in the active session. |
| “Get PR 42 merge-ready.” / “Ship PR 42 when verified.” | The first requests repairs. The second authorizes landing after Shipping's checks pass. |

Choose `$help` for guidance, `$audit` to check a completed change, or `$setup` to change model roles.

## Switch tasks with "new task"

A long chat accumulates context from the last task. When you change subjects, say so:

```text
$mode new task. figure out why the cache entry survives logout. don't change any code yet.
```

"new task" tells `$mode` to re-match rather than continue the prior playbook. "don't change any code yet" pins this one to Investigation. Without those two phrases, a mode mid-Feature tends to treat your question as the next feature step.

## Isolate parallel edits

Subagents share the checkout unless given separate worktrees. Assign non-overlapping files for independent edits. Use separate worktrees for competing implementations, and name the base revision in each brief. Do not create user-visible chats as substitutes for subagents.

```text
$mode new task. branch off <base> in a fresh worktree, then port the parser change there.
```

Inspect attached worktrees before creating another. Preserve dirty work and respect ownership. For cleanup, the [Worktree cleanup playbook](../../skills/mode/playbooks/worktree-cleanup.md) inspects Git state and available host attachments. Managed worktrees use the host lifecycle tool. Uncertain ownership remains unresolved rather than inferred from missing history.


## Leave it running

When you step away, say what done means and go:

```text
$mode im stepping away. keep going until the migration check reports zero old callers. log your decisions.
```

When you step away, the agent keeps the selected playbook, saves a checkpoint, and records decisions with [`show-me-your-work`](../../skills/show-me-your-work/SKILL.md). [Run work while you sleep](./07-overnight.md) covers the full overnight contract.

**Pitfall:** don't enumerate skills in your prompt ("use how, then architect, then arena..."). The playbook already sequences them, and a hand-written sequence usually reorders or drops steps the playbook would have kept. Name a skill only when you want to override a specific choice.

Read [`mode`](../../skills/mode/SKILL.md) itself for the full routing rules.

Next: [Understand the code](./03-understand.md).
