# Codex adapter

For plugin installation, follow the [plugin guide](../../docs/plugins.md). Select `$nanide:mode` when the plugin selector is available.

For a source checkout, install with `python3 scripts/skills.py install --provider codex`. Personal discovery uses `~/.agents/skills`. Use `--target-dir /path/to/project/.agents/skills` for a project. Refresh discovery in a new session. Select `$mode` or another installed entry point. Ask for helpers by name, for example `$mode use how to trace a retry`. See the official [skills documentation](https://developers.openai.com/codex/skills/).

Provider-specific UI and invocation metadata lives under `skills/` in this folder. Conventional `agents/openai.yaml` entries in the shared skills link to it. Preserve these policies when editing instructions.

See [autocomplete entry points](../README.md#autocomplete-entry-points) for the installed list and helper access.

## Tools

For a decision that allows a typed answer, prefer `request_user_input_async` when exposed. Include suggestions only when useful. Use `request_user_input` only in Plan mode when its choices fit. If neither fits, ask in chat. Reserve `send_message_to_user_async` for important updates.

To show a saved plan, link the verified file and use the desktop panel when available. Follow [Plans and checkpoints](execution-state.md#plans-and-checkpoints) for display status. Follow [Review findings](execution-state.md#review-findings) to verify locations and display findings in chat. Neither opening a panel nor suggesting the user's `/review` command proves independent review.

Use the exposed collaboration tools for spawning, messaging, inspection, and waiting. Check the current schema for model overrides and inheritance restrictions. Omit model and effort overrides for inherited roles. Shared agent prompt files are brief templates, not registered agent types.

For a fresh delegate, set `fork_turns="none"` on `spawn_agent` when available. In schemas that default to `"all"`, omission copies the parent conversation. Use `followup_task` for another turn with the same agent and `list_agents` for a status check. If the schema lacks history controls, report its documented behavior or mark inheritance unknown.

Read [execution state](execution-state.md) when native Goals, scheduling, managed worktrees, command sessions, or artifact attachments are involved. These tools vary across hosts. Their absence does not prevent ordinary local work or durable checkpoints.

Use scoped conversation tools only when available and authorized. A summary is not a complete transcript. Do not scan unrelated private history to compensate for a missing tool.

Follow [Verify in a browser](../../skills/mode/SKILL.md#verify-in-a-browser). When the task leaves the browser choice open, use an available Codex browser or managed Chrome DevTools session that can reach the target. Check which browser the tool controls before using it for a required profile or signed-in session.

## Configuration and migration

Follow the [shared configuration precedence](../README.md#configuration). Personal choices belong in `providers/codex/config.local.json`. Run `python3 scripts/skills.py migrate-config --dry-run`, then omit `--dry-run`, to move an existing root `codex-config.local.json` there. The command preserves bytes, refuses a conflicting destination, and removes the old file only after a successful copy. Legacy import receipts remain provenance, not active instructions.
