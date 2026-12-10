# Execution state

Read the selected [provider adapter](../../../providers/README.md) when using host-specific chat retrieval, native execution, worktree, scheduling, or process tools. Current tool schemas and host instructions are authoritative. Missing optional tools do not block independent work.

## Plans and checkpoints

For a working checklist, follow [Progress display](#progress-display). For long or resumable work, save a durable Markdown checkpoint within the task workspace. Reuse an existing task-state location. Keep new private Nanide workspace state under `.nanide-skills/` in a dedicated task folder. Before writing in a Git repository, check the intended path with `git check-ignore -- <path>`. If needed, create a fresh task folder with a local `.gitignore` containing `*`, then verify the path is ignored. Leave existing ignore files and unrelated work intact. A temporary directory is only suitable for disposable notes. Report the chosen path.

Keep one current assessment in the checkpoint (`plan.md` by default). Record the effective objective, authorized scope, completion check, binding constraints and approvals, branch and worktree, current step, blockers, and next action. Include open assignments, live processes, and deferred checks. For completed milestones, keep the result, verified revision, and evidence link where available.

When requirements, evidence, blockers, ownership or lifecycle change, update the affected row and the assessment together. Record the current status and next action in that update. Keep one short result and receipt link on the row. Keep detailed observations in the receipt and consequential choices in the decision trail. An unchanged poll needs only any host-required bookkeeping, such as a consecutive blocked-turn count. At handoff or compaction, check that the assessment is current. When trimming an existing plan, preserve approvals, open obligations and binding decisions. Before removing decision rationale or supporting evidence, link its existing record or save it in the [decision trail](../../show-me-your-work/SKILL.md) or a sibling `history.md` and link the entry.

On pickup, including after compaction, start with the current assessment and checklist. Reconcile newer instructions, available native status, and live work. Read the section or finding cited by the first actionable row, using a heading or range read for long files. When several findings share a heading, select the cited finding numbers. Open other sections, history, or past receipts only to answer a specific dependency, conflict, or verification question. For an older checkpoint without section links, locate the relevant headings or findings and add the reference to the row when saving the assessment. Keep missing required proof open and continue authorized work after compaction.

## Progress display

Keep progress updates about the work. Do not announce checklist tool discovery, use, availability or fallback in updates or the final reply. Explain the display choice only when asked.

For multi-step work, the coordinator maintains one checklist. Check the active [provider adapter](../../../providers/README.md) and mode. Use a private transient plan automatically. Do the same when the adapter confirms that a retained list belongs only to this session, including after compaction or resume. Shared or cross-session writes require explicit authorization for that list, even for a Goal. If scope is unclear, permission is missing or no safe tool is available, show the checklist in chat.

A checklist, display request or plan approval alone grants no authority to implement, start a Goal or schedule work.

For resumable work, save each material change before displaying it. On pickup, reconcile newer instructions, user edits, live work and lifecycle status with the checkpoint first. Show verified rows as complete and the first actionable open row as current. If none is actionable, show the blocker or final result.

Read the list before editing when the tool supports it. Match by host row ID saved with its list ID or by a unique row key in a verified checkpoint-specific namespace. A title alone cannot establish ownership. Create only confirmed missing rows. Keep returned IDs in session context and with any resumable checkpoint. Update only changed owned rows. Preserve user edits, dependencies and unrelated entries.

Replace a whole plan only when it is private and you can preserve its complete current contents. A fresh plan owned by this turn needs no separate read. If a read fails or ownership or preservation is uncertain, leave the affected rows untouched and show their status in chat.

If a write fails, keep the saved result, report progress in chat and reconcile again at the next milestone before retrying. Never start another execution loop to refresh a display.

## Sources and review evidence

Link an existing durable proposal, plan or report in place. For chat-only material, use a supported reader for the identified message. Keep its exact reference if you can retrieve the complete accepted text and evidence links through that reference on pickup. Otherwise save the full selected text once and verify the saved copy. A listing, summary or truncated preview leaves the source check open. If retrieval fails, recover the missing material from another authorized record or ask for it. Link later amendments separately.

For review of committed work, record the base and reviewed commit IDs and verify both Git objects are accessible. Compare the reviewed revision with the next one to identify changes that need review. If revisions may expire or the only reproducible record is uncommitted, preserve the necessary snapshot, including relevant new files, and link it from the receipt. Verify the saved inputs reproduce the reviewed change.

## Managed execution

Create a persistent execution task or Goal only when explicitly requested and supported. Inspect existing state before creating another. Reconcile its objective, status, and limits with the durable checkpoint. Do not infer budgets, invent lifecycle APIs, replace unfinished work, or create a new task to evade limits. Follow the selected adapter's lifecycle rules.

Completion means the predicate is satisfied and no required work remains. After the host returns a completed status, record it in the checkpoint, clear any stale next action, and link the verified result. For local tracking, label completion local. On pickup of completed work, return the verified result unless a newer instruction changes the task. Pausing requires an explicit pause request. Record blockers and continue independent authorized work. If the host has no persistent execution facility, use the checkpoint and explain that continuation needs an active session. Do not claim a native task exists.

Future runs, reminders, and recurring monitoring require an explicit scheduling request and an available scheduler. A plan, running shell, or autonomy grant does not create a schedule. Keep unchanged monitoring quiet and preserve the requested notification behavior.

## Worktrees

Inspect existing worktrees and host-managed attachments before creating another. Reuse a suitable checkout when safe. When isolation is needed, select an explicit base revision and record ownership. Verify the returned path and repository state. Worktree creation does not implicitly copy uncommitted changes.

Use the host's lifecycle tools for host-managed worktrees. Otherwise use Git according to repository rules. Preserve needed files before cleanup. Never remove another worker's checkout. Unknown ownership remains unresolved.

## Processes and PRs

Record each job's owner, command or target, working directory, owning tool, scoped handle, log location, and stop condition. Keep worker, command, and watcher handles distinct. Use the owning tool for bounded waits and recheck the handle against its job before sending input or requesting a stop. If the handle is stale or the match is uncertain, leave the stop unconfirmed and reconcile against current tool state.

Stop only the matched owned job. Preserve sibling jobs and shared services. A notification, stop acknowledgment, or worker exit can prompt a check of the command. Record the command's actual exit status or signal from its owning tool. Keep the exit unverified if the tool cannot establish it. Confirm the old watcher exited before replacing it or handing its target to a replacement owner.

For merge readiness, follow the forge evidence rules in [Babysit](../playbooks/babysit.md). Link requested PRs and saved artifacts in the response. Treat a host display as a view of the saved result.
