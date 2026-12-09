# Codex adapter

After [installing the plugin in Codex](../../docs/plugins.md#install-in-codex), start a fresh chat and select `$nanide:mode`. To request a helper, enter `$nanide:mode use how to trace a retry`.

Provider-specific UI and invocation metadata lives under `skills/` in this folder. Conventional `agents/openai.yaml` entries in the shared skills link to it. Preserve these policies when editing instructions.

## Tools

For a decision that allows a typed answer, prefer `request_user_input_async` when exposed. Include suggestions only when useful. Use `request_user_input` only in Plan mode when its choices fit. If neither fits, ask in chat. Reserve `send_message_to_user_async` for important updates.

To show a saved plan, link the verified file and use the desktop panel when available. Follow [Plans and checkpoints](execution-state.md#plans-and-checkpoints) for display status. Follow [Review findings](execution-state.md#review-findings) to verify locations and display findings in chat. Neither opening a panel nor suggesting the user's `/review` command proves independent review.

Use the exposed collaboration tools for spawning, messaging, inspection, and waiting. Check the current schema for model overrides and inheritance restrictions. Omit model and effort overrides for inherited roles. Shared agent prompt files are brief templates, not registered agent types.

For a fresh delegate, set `fork_turns="none"` on `spawn_agent` when available. In schemas that default to `"all"`, omission copies the parent conversation. Use `followup_task` for another turn with the same agent and `list_agents` for a status check. If the schema lacks history controls, report its documented behavior or mark inheritance unknown.

Read [execution state](execution-state.md) when native Goals, scheduling, managed worktrees, command sessions, or artifact attachments are involved. These tools vary across hosts. Their absence does not prevent ordinary local work or durable checkpoints.

Use scoped conversation tools only when available and authorized. A summary is not a complete transcript. Do not scan unrelated private history to compensate for a missing tool.

Follow [Verify in a browser](../../skills/mode/SKILL.md#verify-in-a-browser). When the task leaves the browser choice open, use an available Codex browser or managed Chrome DevTools session that can reach the target. Check which browser the tool controls before using it for a required profile or signed-in session.

## Configuration

Save personal choices in `providers/codex/config.local.json` inside the installed plugin. [Configuration precedence](../README.md#configuration)
