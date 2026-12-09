# The Nanide skills guide

The Nanide skills collection works best when you stop micromanaging the agent. You describe what you want and how you'll know it's done. `$nanide:mode` picks the playbook, runs the other skills as the steps need them, and shows you the evidence. This guide teaches that habit with realistic prompts.

The prompts use Codex plugin selectors. In Cursor, type `/` and choose the named skill from Nanide in the picker. In Claude Code, use `/nanide:` in place of `$nanide:`. See the [selector table](../../README.md#use-the-skills) for examples across clients.

Here's what you'll learn:

1. [Set up Nanide skills](./01-setup.md). Install the collection and pick your models.
2. [Route work through `$nanide:mode`](./02-nanide-mode.md). Give it a goal and watch it pick a playbook.
3. [Understand the code](./03-understand.md). A read-only investigation, then `how`, `why`, `teach`, and `recall` before you edit anything.
4. [Design the change](./04-design.md). `architect`, `arena`, `swarm`, `interrogate`, prototypes, and plans before code locks in a shape.
5. [Build and clean the change](./05-build-and-clean.md). The build playbooks, `tdd`, `unslop`, and `no-comments`.
6. [Verify and ship](./06-verify-and-ship.md). Prove behavior on the real app, formally verify what tests rarely reach, vet numbers with `benchmark-checklist`, then open a focused PR and drive it to merged.
7. [Run work while you sleep](./07-overnight.md). Trust before loops, an overnight contract, a decision log you can audit, and Projects and automations that scale past one agent.
8. [Steer with principle names](./08-principles.md). The 24 names that redirect an agent mid-task.
9. [Make it yours](./09-make-it-yours.md). Your own mode, `correct` for repeated mistakes, and how to test a skill change.
10. [Recipes and pitfalls](./10-recipes-and-pitfalls.md). Prompts to copy and mistakes to skip.

Read the pages in order the first time. After that, each page stands alone.

When you're stuck, or can't tell which skill fits, type [`$nanide:help`](../../skills/help/SKILL.md) with your question:

```text
$nanide:help which skill should i use to review this branch?
```

For a question like this, Help explains the workflow and suggests a prompt. If you ask Help to review the branch, it reads the appropriate skill and starts the review.

## If you only remember one thing

Give the agent a goal and a way to check it, in your own words:

```text
$nanide:mode the export writes duplicate rows when a retry lands mid-run. repro first, then fix and verify.
```

You don't need to name a playbook or list skills. "repro first" and a checkable outcome are all the routing signal `$nanide:mode` needs. It matches the Bug fix playbook, tracks the applicable gates in a concise checklist, and calls the right skills as each step fires.

Next: [Set up Nanide skills](./01-setup.md).
