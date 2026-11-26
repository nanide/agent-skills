# Execution state

Read the selected [provider adapter](../../../providers/README.md) only when native execution, worktree, scheduling, or process tools are needed. Current tool schemas and host instructions are authoritative. Missing optional tools do not block independent work.

## Plans and checkpoints

Use a plan tool for a working checklist when available. For long or resumable work, save a durable Markdown checkpoint within the task workspace. Reuse an existing task-state location. Keep new private Nanide workspace state under `.nanide-skills/` in a dedicated task folder. Before writing in a Git repository, check the intended path with `git check-ignore -- <path>`. If needed, create a fresh task folder with a local `.gitignore` containing `*`, then verify the path is ignored. Leave existing ignore files and unrelated work intact. A temporary directory is only suitable for disposable notes. Report the chosen path.

Keep one current assessment in the checkpoint (`plan.md` by default). Record the effective objective, authorized scope, completion check, binding constraints and approvals, branch and worktree, current step, blockers, and next action. Include open assignments, live processes, and deferred checks. For completed milestones, keep the result, verified revision, and evidence link where available.

Update the assessment in place at milestones and before compaction or handoff. When trimming an existing plan, preserve open obligations and binding decisions. Before removing decision rationale or supporting evidence, link its existing record or save it in the [decision trail](../../show-me-your-work/SKILL.md) or a sibling `history.md` and link the entry.

On pickup, reconcile the checkpoint with newer instructions, available native status, and live work. Consult only the history entry needed to resolve a specific question. Keep missing required proof open and continue authorized work after compaction.

### Where to save a plan

Honor a chat-only request. For a shared plan, follow the requested destination or the project’s documentation convention. Revise an established plan in place unless the user changes its destination.

For a new uncommitted product plan, use `.nanide-skills/initiative/<task>/`. For an existing initiative, reuse its original folder on revision and keep child plans and private research beside it. If the proposed folder already contains tracked or unrelated work, choose a fresh task folder. Verify that the private files are absent from `git status --short --untracked-files=all`. If a tracked product plan needs a private planning draft, save it separately and link its source. For a Goal handoff, use the [Goal startup rules](../../goal/SKILL.md#start).

## Managed execution

Create a native persistent task or Goal only when explicitly requested and supported. Inspect existing state before creating another. Reconcile its objective, status, and limits with the durable checkpoint. Do not infer budgets, invent lifecycle APIs, replace unfinished work, or create a new task to evade limits. Follow the selected adapter's lifecycle rules.

Completion means the predicate is satisfied and no required work remains. Pausing requires an explicit pause request. Record blockers and continue independent authorized work. If the host has no persistent execution facility, use the checkpoint and explain that continuation needs an active session. Do not claim a native task exists.

Future runs, reminders, and recurring monitoring require an explicit scheduling request and an available scheduler. A plan, running shell, or autonomy grant does not create a schedule. Keep unchanged monitoring quiet and preserve the requested notification behavior.

## Worktrees

Inspect existing worktrees and host-managed attachments before creating another. Reuse a suitable checkout when safe. When isolation is needed, select an explicit base revision and record ownership. Verify the returned path and repository state. Worktree creation does not implicitly copy uncommitted changes.

Use the host's lifecycle tools for host-managed worktrees. Otherwise use Git according to repository rules. Preserve needed files before cleanup. Never remove another worker's checkout. Unknown ownership remains unresolved.

## Processes and PRs

Record each long-running command's working directory, owner, process or session identifier, logs, and stop condition. Use the tool that owns that identifier to poll with bounded waits. Check actual exit before replacing a watcher or transferring ownership. Interrupting an agent does not prove its child processes stopped.

Stop only owned processes and preserve required shared services. Use the bundled forge watcher for merge-readiness evidence. A running shell does not establish PR readiness. Link requested PRs and saved artifacts in the response. Use native attachment or review tools when available, without treating a displayed panel as durable storage.
