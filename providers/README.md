# Provider adapters

The Nanide plugin bundles shared workflows in `skills/` and role defaults in [agent-config.json](../agent-config.json). Use the adapter for the application you are running. The application determines which tools the agent can use.

| Application | Adapter | Personal skill directory |
|---|---|---|
| Codex | [Codex](codex/README.md) | `~/.agents/skills` |
| Cursor | [Cursor](cursor/README.md) | `~/.cursor/skills` |
| Claude Code | [Claude Code](claude/README.md) | `~/.claude/skills` |

Use the personal skill directory when creating a standalone skill for your account. For Nanide itself, see [plugin installation](../docs/plugins.md) and the [selector guide](../README.md#use-the-skills).

## Configuration

Resolve paths from the root of the installed Nanide plugin. Read the first existing file in this order.

1. `providers/<provider>/config.local.json`
2. `providers/<provider>/config.json`
3. [agent-config.json](../agent-config.json)

The first file supplies the complete configuration. Reject a malformed file. The bundled defaults inherit the parent model and use two reviewers per panel. See the [delegation policy](../skills/mode/references/delegation.md) for role resolution and fallback.

Use Nanide [Setup](../skills/setup/SKILL.md) to save model choices in `providers/<provider>/config.local.json`. Back up that file outside the plugin before updating or uninstalling. Restore it only after checking that the new installation supports those choices.

## Capability contract

Every adapter uses the same skill sources, role configuration, durable checkpoints, verification requirements, and authorization boundaries. Native delegation, persistent tasks, history, scheduling, and managed worktrees depend on the current host. Check how the active host handles discovery and invocation. If a required capability is absent, report the missing proof and continue independent work. Independent review requires a separate reviewer.

When a step needs a native feature, check the current agent's tools and mode. Inspect the relevant schema for supported inputs, permissions, and results. A user command requires the user to invoke it. Use an optional integration only when connected and authorized. If no tool fits, follow the adapter's fallback. Report only what the result confirms.

For a working checklist, follow [Progress display](../skills/mode/references/execution-state.md#progress-display). Use the active adapter to determine who can access the list and whether edits merge or replace rows.

Provider-specific tool names and review integrations belong under the provider's folder. Keep discovery metadata where the host expects it. Shared skills define the workflow and link here when they need host tools. Add new providers through adapters and plugin metadata.

Each provider has a native plugin manifest and a marketplace catalog. Codex and Claude Code list the five canonical commands. Cursor registers the five prefixed aliases under `skills/aliases/` as skills. Its picker can omit plugin commands even when the plugin loader reports them. Mode reads helpers by relative path.

Claude Code uses the marketplace skill list for marketplace installations. Direct loads also scan `skills/`, so each canonical helper needs `user-invocable: false`.

Public listings require publication through the provider. Test skill discovery in a fresh session and run a representative workflow before claiming live support for an application version.
