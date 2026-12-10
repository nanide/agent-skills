# Cursor adapter

## Tools

Use the ask question tool when the current client offers it and supports the answer format. Check whether the user can type an alternative. If a needed option or free text is unavailable, ask in chat.

To locate unfamiliar code, use semantic search when the workspace index is available. Verify the file and symbol in source. For known paths, read the file directly. If the index is unavailable, search the checkout by text.

Follow [Verify in a browser](../../skills/mode/SKILL.md#verify-in-a-browser). When the task leaves the browser choice open, use Cursor's browser if it is available and can reach the target, or another available permitted browser. Check which session the tool controls before using it for a required profile or account.

Use the current subagent tool when exposed. Inspect its schema before choosing a model, background mode, or agent type. Do not assume upstream pstack's model names or registered agent types exist. Shared agent prompt files are brief templates. Follow the [shared delegation policy](../../skills/mode/references/delegation.md).

A new [Cursor subagent](https://cursor.com/docs/subagents) starts with the context supplied in its prompt. Use a resume ID only for a continuation when the active tool supports it. If another execution mode leaves inheritance unspecified, report it as unknown.

Use the current chat's private Agent To-dos under [Progress display](../../skills/mode/references/execution-state.md#progress-display). Look for `TodoWrite` or `todo_write` in this client and mode, including dynamically available tools. Creating a Goal does not populate Agent To-dos. Keep the editable Plan Mode proposal separate. Reconcile user edits before refreshing that proposal. Never use Project Tasks or launch a subagent to display progress.

Read Agent To-dos with `todo_read` when available. Without a reader, use a complete current snapshot supplied by the client. On resume, a previous write result alone cannot rule out later edits.

Check the writer's schema. With `merge: true`, send only changed rows you own by ID. Never pad a merge with unchanged rows.

If merging is unavailable or too few rows changed to meet the minimum, use `merge: false` for a full replacement when supported and safe. Require a complete, current private snapshot and preserve user edits, dependencies and unrelated rows. A full result from the immediately preceding write can qualify if nothing could have changed since. Otherwise use chat.

Without verified lifecycle controls, track locally in the active session. Use background or cloud execution only when requested and available. Scheduling needs an explicit request and a real scheduler.

For worktree isolation, inspect current checkouts and use available managed tools or Git with an explicit base. Preserve ownership and dirty work during cleanup. Use only conversation history exposed to this session or supplied by the user.
