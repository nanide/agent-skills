# Execution state in Codex

Use the current tool schemas as the authority. Discover available tools before calling them. If a capability is unavailable, preserve a recoverable local checkpoint. Report limitations that affect the requested work. Handle optional checklist tools silently. Read the shared [execution state](../../skills/mode/references/execution-state.md) for provider-neutral checkpoints. This adapter describes optional tools when exposed by the active host.

## Plans and checkpoints

The shared execution-state reference owns checkpoint contents and storage. A native Goal tracks execution status and budget. It does not replace that checkpoint or the orchestration ledger.

For the [working checklist](../../skills/mode/references/execution-state.md#progress-display), use `update_plan` when the active mode permits it. A fresh private plan owned by this turn needs no separate read. Send the full `plan` array of `step` and `status` pairs at each milestone, including unchanged steps. Mark verified steps `completed`, at most one actionable step `in_progress` and the rest `pending`. Leave blocked steps pending and name the blocker in `explanation` or chat.

In Plan mode, or if the tool is unavailable or plan ownership is unclear, show the checklist in chat. Keep the current mode. Running summaries provide headings and file panels show documents. Check Goal availability independently.

Verify the saved file and include its link in chat even when a panel is available. To display it, use `open_in_codex` if exposed. Report `queued` as pending. Claim the file opened only after confirmation. If the request fails or panels are unavailable, use the link alone.

For a chat-only source, use the exposed read-chat tool on the identified chat and turn. Follow item cursors or retrieve the full message when needed. Check that the returned text is complete before relying on the reference or saving a copy.

## Goals

Only call `create_goal` when the user or system/developer instructions explicitly request creating or starting a Goal. A long task, nanide invocation, autonomy grant, or request to keep going is not enough. Do not activate a Goal while merely researching or preparing a handoff.

On an explicit Goal request, inspect `get_goal` first. Reconcile an unfinished Goal with the requested objective rather than replacing it. Ask for direction if the objectives conflict. Create only when no unfinished Goal prevents it. Set `token_budget` only when explicitly requested; never infer it from a timebox or estimate. Use the actual completion predicate in the objective.

Read `get_goal` when picking up Goal work and at meaningful checkpoints. Reconcile its status and remaining budget with the plan. Honor runtime limits. Do not create another Goal to evade them. `update_goal` cannot resume a Goal, edit its objective, adjust its budget, or set usage-limit states; those changes belong to the user or system.

- Set `complete` only when the objective is achieved and no required work remains. Budget exhaustion or ending a turn is not completion. For a budgeted completed Goal, report the final token usage returned by the tool.
- Set `paused` only on the user's explicit request to pause the Goal. Report the returned status and stop Goal work. Budget limits take precedence. A later user resume revokes that pause request, but does not authorize a fabricated resume API call.
- Set `blocked` only after the same blocking condition has recurred for at least three consecutive Goal turns, including the original turn and automatic continuations, and no meaningful independent progress remains without user input or external change. Difficulty, uncertainty, or a useful clarification is insufficient. Track the condition and consecutive turns in the checkpoint. Once the threshold is met, mark blocked instead of repeating an active blocked report. Resumption after blocked starts a fresh three-turn audit.

Goals do not authorize schedules. Use a Codex automation only for an explicit future continuation, reminder, or recurring monitoring request. Prefer a thread heartbeat for follow-ups, preserve notification intent, and stay quiet on unchanged, non-actionable state. Do not promise execution while the required host is unavailable.

## Worktrees

Compare `git worktree list --porcelain` with `list_attachments` when available. The latter lists chat attachments and may cover only PRs. Reuse a suitable checkout after checking ownership, path, and Git state.

When isolation is required, resolve the intended base commit and record the owner. Follow the active host's creation rules.

- If the host requires Git and registration, use `git worktree add` at the prescribed path, such as `~/.codex/worktrees/<name>/<repo>`, with the explicit base.
- If the host provides managed creation instead, supply the verified base and wait for the returned checkout path. Poll asynchronous operations with bounded waits using the exposed status tool.
- Without managed tools, use Git only where allowed. Report the local path and any unmet registration requirement.

Verify the new checkout's absolute path and initial HEAD against the intended path and base. Uncommitted edits stay in the original checkout. For registration, call `create_attachment` with `attachment_type` set to `worktree` and the verified absolute `path` when supported. Confirm the same path in the result or attachment list. If registration fails, preserve the checkout and retry only the missing attachment after checking for an existing match.

Use the host's lifecycle controls for managed cleanup and restoration. Inspect restored Git state before resuming. Removing an attachment alone does not prove checkout removal. Preserve required files, including ignored files, and never remove another worker's checkout.

## Processes and PRs

For a long-running shell command, record command, cwd, owner, `session_id`, log paths, and stop condition. Poll a running `exec_command` session with `write_stdin` using bounded waits and progress updates. A running functions execution cell instead returns a cell ID and is resumed with `functions.wait`; these IDs are not interchangeable.

Link each PR created for this chat and each existing PR the user asks to review, update, or continue. Exclude background examples, dependencies, and comparisons. If available, use `create_attachment` with `attachment_type` set to `pull_request` and the PR `url`. Verify the URL in the result or attachment list before reporting attachment. If unavailable, keep the PR link in chat.

## Review findings

Follow [Interrogate's location checks](../../skills/interrogate/SKILL.md#output). For a Codex desktop chat that supports `desktop-review`, use one local `::code-comment` per actionable issue whose absolute path is in the workspace and whose reviewed line range and context match the current file. Use workspace annotations only for the current side. For an original-side finding, use a revision link. If both the index and working tree changed the path, independently identify which version the current file represents before annotating it.

When annotations are unavailable, put the finding in chat with a verified file link. If the current line has shifted or the destination shows a different source, link the reviewed revision or the retained snapshot at its verified line. Use a live PR diff link only after checking the current base and head, path, side, and line against the reviewed diff. Keep non-actionable context in the summary and emit no annotations for a clean review. Chat annotations and links are local feedback. Keep the review evidence and do not assume access to the review pane or post PR comments.
