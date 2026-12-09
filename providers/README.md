# Provider adapters

The Nanide plugin bundles shared workflows in `skills/` and role defaults in [agent-config.json](../agent-config.json). Use the adapter for the application you are running. The application determines which tools the agent can use.

| Application | Adapter | Personal skill directory |
|---|---|---|
| Codex | [Codex](codex/README.md) | `~/.agents/skills` |
| Cursor | [Cursor](cursor/README.md) | `~/.cursor/skills` |
| Claude Code | [Claude Code](claude/README.md) | `~/.claude/skills` |

Use the personal skill directory when creating a standalone skill for your account. Install Nanide through your application's plugin manager. [Plugin guide](../docs/plugins.md)

## Invoke skills

Use the installed selector for your application. Start with `mode` and name a helper such as `how` if you want a specific workflow. Mode reads its helpers from the installed plugin. [Selector table](../README.md#use-the-skills)

## Configuration

Resolve paths from the root of the installed Nanide plugin. Read `providers/<provider>/config.local.json` if present. Otherwise, read `providers/<provider>/config.json` if present or use the bundled [agent-config.json](../agent-config.json). The first file found supplies the complete configuration. Reject a malformed configuration file. Use the Nanide `setup` skill to save personal model choices in the provider's `config.local.json`. Back up that file before updating or removing the plugin.

The shared [delegation policy](../skills/mode/references/delegation.md) owns role resolution, panel sizing, ownership, and fallback behavior. Adapters map those choices to available host tools. Do not copy that policy into each provider folder.

## Capability contract

Every adapter supports the same skill sources, role configuration, durable checkpoints, verification requirements, and authorization boundaries. Native delegation, persistent tasks, history, scheduling, managed worktrees, and discovery-policy enforcement depend on the current host. Existing explicit-invocation metadata is retained in its adapter. Do not assume another host interprets that metadata or guarantees identical automatic selection. If a required capability is absent, report the missing proof and continue independent work. Never present sequential self-review as independent review.

When a step needs a native feature, check the current agent's tools and mode. Inspect the relevant schema for supported inputs, permissions, and results. A user command requires the user to invoke it. Use an optional integration only when connected and authorized. If no tool fits, follow the adapter's fallback. Report only what the result confirms.

Provider-specific tool names, metadata, and review integrations belong under the provider's folder. Shared skills define the workflow and link here for host tools. Add new providers through adapters and plugin metadata.

The repository includes portable plugin packaging and provider marketplace catalogs. Public listings require publication through the provider. Test skill discovery in a fresh session and run a representative workflow before claiming live support for an application version.
