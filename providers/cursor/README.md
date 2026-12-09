# Cursor adapter

For plugin installation, follow the [plugin guide](../../docs/plugins.md).

For a source checkout, install with `python3 scripts/skills.py install --provider cursor`. Personal discovery uses `~/.cursor/skills`. Use `--target-dir /path/to/project/.cursor/skills` for a project. Start a fresh session and invoke `/nanide-mode` or another installed entry point. See the official [skills documentation](https://cursor.com/docs/skills).

See [autocomplete entry points](../README.md#autocomplete-entry-points) for the installed list and helper access.

## Tools

Use the ask question tool when the current client offers it and supports the answer format. Check whether the user can type an alternative. If a needed option or free text is unavailable, ask in chat.

To locate unfamiliar code, use semantic search when the workspace index is available. Verify the file and symbol in source. For known paths, read the file directly. If the index is unavailable, search the checkout by text.

Follow [Verify in a browser](../../skills/mode/SKILL.md#verify-in-a-browser). When the task leaves the browser choice open, use Cursor's browser if it is available and can reach the target, or another available permitted browser. Check which session the tool controls before using it for a required profile or account.

Use the current subagent tool when exposed. Inspect its schema before choosing a model, background mode, or agent type. Do not assume upstream pstack's model names or registered agent types exist. Shared agent prompt files are brief templates. Follow the [shared delegation policy](../../skills/mode/references/delegation.md).

A new [Cursor subagent](https://cursor.com/docs/subagents) starts with the context supplied in its prompt. Use a resume ID only for a continuation when the active tool supports it. If another execution mode leaves inheritance unspecified, report it as unknown.

Use Agent To-dos when available under [Progress display](../../skills/mode/references/execution-state.md#progress-display). Treat Plan Mode as an editable proposal. Reconcile user edits before refreshing it. Without verified lifecycle controls, track locally in the active session. Use background or cloud execution only when requested and available. Scheduling needs an explicit request and a real scheduler.

For worktree isolation, inspect current checkouts and use available managed tools or Git with an explicit base. Preserve ownership and dirty work during cleanup. Use only conversation history exposed to this session or supplied by the user.

## Configuration

Follow the [shared configuration precedence](../README.md#configuration). Save personal choices in `providers/cursor/config.local.json`. Keep model identifiers out of shared workflows. Missing native features use the same documented fallbacks as other adapters.
