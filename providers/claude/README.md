# Claude Code adapter

## Tools

In interactive sessions, use `AskUserQuestion` for choices it can express. Finish independent reads before a blocking call. If a timeout submits a selection while the user is away, keep the decision open. Use chat for open narratives or when the tool is unavailable.

To trace a symbol, use code navigation when a language server is available. Read the returned definition to verify the match. If navigation is unavailable or finds no definition, search the checkout and inspect the source.

Follow [Verify in a browser](../../skills/mode/SKILL.md#verify-in-a-browser). When the task leaves the browser choice open, use Claude in Chrome if its extension is connected and authorized, or another available permitted browser. Check which Chrome profile the extension controls before using it for a required session.

Use the available subagent tool and its current schema. Shared prompt templates do not register custom agents. Pass the selected skill's real path and required context explicitly. Use only supported model and effort settings. See the official [subagent documentation](https://code.claude.com/docs/en/sub-agents) and the [shared delegation policy](../../skills/mode/references/delegation.md).

For a fresh assignment, select a non-fork subagent. A fork inherits the parent conversation. For a continuation, use the existing agent ID when the active tool supports it. Report any inherited history or uncertainty about what the agent received.

For a background command, save the returned task ID with the command and owner. Use `Monitor` when exposed for wakeups and `TaskStop` when exposed to stop the matched task ID. Use the active schema to read the command's final status. A monitor event prompts a status check. If these tools are missing, use the available command session tools and record any exit you cannot verify. Follow [Processes and PRs](../../skills/mode/references/execution-state.md#processes-and-prs).

Follow [Progress display](../../skills/mode/references/execution-state.md#progress-display). Use the [default session list](https://code.claude.com/docs/en/interactive-mode#task-list) without asking when the host or launch context confirms a solo session with no `CLAUDE_CODE_TASK_LIST_ID` override. A named list or an [agent team’s list](https://code.claude.com/docs/en/agent-teams) requires explicit authorization for that list. An unset override alone cannot rule out a team. Check scope before reading the list, including after compaction or resume. If scope is unclear or authorization is missing, use chat without reading or writing that list. Leave settings unchanged.

For a confirmed private or explicitly authorized list, call `TaskList` when available before starting work. Use `TaskGet` for details as needed. Match saved IDs against the same list before making changes. Never infer ownership from titles. Use `TaskCreate` for missing rows. New rows start as `pending`, so use `TaskUpdate` on the returned ID to mark the current step `in_progress` before doing it and `completed` after verification.

Use `TodoWrite` instead only for a private checklist whose full contents you can preserve. If neither tool family is safe and available, use chat. Avoid `EnterPlanMode` and `ExitPlanMode` solely to display progress.

The user's `/goal` command starts session-scoped evaluation. If already active, provide completion evidence in chat for the evaluator. Without verified lifecycle controls or an active evaluator, explain the command and track locally in the current session. Future runs require an explicit request and an available scheduler.

Use native worktree isolation when exposed, otherwise Git with an explicit base and ownership record. Preserve dirty work and required processes before cleanup. Read only history supplied by the user or exposed through authorized tools. Do not infer complete transcripts from summaries.
