# Claude Code adapter

For plugin installation, follow the [plugin guide](../../docs/plugins.md).

For a source checkout, install with `python3 scripts/skills.py install --provider claude`. Personal discovery uses `~/.claude/skills`. Use `--target-dir /path/to/project/.claude/skills` for a project. Start a fresh session and invoke `/nanide-mode` or another installed entry point. See the official [skills documentation](https://code.claude.com/docs/en/skills). Source installs use `/nanide-mode`. Plugin installs use `/nanide:mode`. Other Claude products are not covered by this adapter.

See [autocomplete entry points](../README.md#autocomplete-entry-points) for the installed list and helper access.

## Tools

In interactive sessions, use `AskUserQuestion` for choices it can express. Finish independent reads before a blocking call. If a timeout submits a selection while the user is away, keep the decision open. Use chat for open narratives or when the tool is unavailable.

To trace a symbol, use code navigation when a language server is available. Read the returned definition to verify the match. If navigation is unavailable or finds no definition, search the checkout and inspect the source.

Follow [Verify in a browser](../../skills/mode/SKILL.md#verify-in-a-browser). When the task leaves the browser choice open, use Claude in Chrome if its extension is connected and authorized, or another available permitted browser. Check which Chrome profile the extension controls before using it for a required session.

Use the available subagent tool and its current schema. Shared prompt templates do not register custom agents. Pass the selected skill's real path and required context explicitly. Use only supported model and effort settings. See the official [subagent documentation](https://code.claude.com/docs/en/sub-agents) and the [shared delegation policy](../../skills/mode/references/delegation.md).

For a fresh assignment, select a non-fork subagent. A fork inherits the parent conversation. For a continuation, use the existing agent ID when the active tool supports it. Report any inherited history or uncertainty about what the agent received.

For a background command, save the returned task ID with the command and owner. Use `Monitor` when exposed for wakeups and `TaskStop` when exposed to stop the matched task ID. Use the active schema to read the command's final status. A monitor event prompts a status check. If these tools are missing, use the available command session tools and record any exit you cannot verify. Follow [Processes and PRs](../../skills/mode/references/execution-state.md#processes-and-prs).

Follow [Progress display](../../skills/mode/references/execution-state.md#progress-display) using one checklist family. When authorized, inspect tasks with `TaskList` and `TaskGet` before using `TaskCreate` or `TaskUpdate`. Use `TodoWrite` as an alternative when available and safe. Avoid `EnterPlanMode` and `ExitPlanMode` solely to display progress.

The user's `/goal` command starts session-scoped evaluation. If already active, provide completion evidence in chat for the evaluator. Without verified lifecycle controls or an active evaluator, explain the command and track locally in the current session. Future runs require an explicit request and an available scheduler.

Use native worktree isolation when exposed, otherwise Git with an explicit base and ownership record. Preserve dirty work and required processes before cleanup. Read only history supplied by the user or exposed through authorized tools. Do not infer complete transcripts from summaries.

## Configuration

Follow the [shared configuration precedence](../README.md#configuration). Save personal choices in `providers/claude/config.local.json`. Unsupported overrides follow the shared fallback policy. Independent review requires a separate reviewer, even when its model matches the parent.
