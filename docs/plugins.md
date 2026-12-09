# Install Nanide as a plugin

Install the complete Nanide collection through your application's plugin tools. Some workflows also require Git, Node.js, or Java.

Marketplace installations require the marketplace catalogs to be available in the repository revision you install. A private repository also requires access. Preparing the repository does not publish a listing in any provider's public directory.

## Install in Codex

For a published listing, open the Plugins directory, find **Nanide**, and install it. A workspace administrator can distribute the plugin to selected workspace roles without a public listing. See [OpenAI plugin distribution](https://developers.openai.com/plugins/build/plugins).

Before a listing exists, use the Codex CLI marketplace commands. These commands fetch and manage the plugin for you.

```sh
codex plugin marketplace add nanide/agent-skills
codex plugin add nanide@nanide
```

Start a fresh session. Ask Codex to use Nanide to explain your project. Use the installed skill selector for `nanide:mode` when available.

## Install in Cursor

For a personal installation, follow the [GitHub import or CLI instructions](../README.md#cursor).

### Install from a ZIP

If GitHub import is unavailable, follow the [Cursor ZIP installation](installation.md#cursor).

### Distribute through a Cursor team marketplace

A team administrator can import this repository once for the team.

1. Open **Dashboard > Plugins & MCPs > Team Marketplaces**.
2. Select **Add Marketplace**, then **Import from Repo**.
3. Enter `https://github.com/nanide/agent-skills` and grant repository access when prompted.
4. Select **Add to Marketplace** and review Nanide. Under **Marketplace Settings**, set **Marketplace Access** and save. To give teammates access through Cursor when they lack GitHub repository access, enable **Serve marketplace from Cursor** and wait for the initial sync.

Teammates open **Customize**, find the plugin, and select **Install**. Cursor accepts the portable root `plugin.json`. Team marketplaces require a supported Teams or Enterprise plan. See [Cursor plugin installation](https://cursor.com/docs/plugins).

For public discovery, the maintainer must submit the repository through [Cursor's publishing portal](https://cursor.com/marketplace/publish). A catalog in Git does not create that listing.

## Install in Claude Code

Run these commands inside Claude Code.

```text
/plugin marketplace add nanide/agent-skills
/plugin install nanide@nanide
```

Start a fresh session and invoke the namespaced skill.

```text
/nanide:mode explain how this project works.
```

The equivalent shell commands are `claude plugin marketplace add nanide/agent-skills` and `claude plugin install nanide@nanide`. See [Claude Code marketplaces](https://code.claude.com/docs/en/plugin-marketplaces).

## Configure and update

Nanide uses bundled defaults. To choose different models, invoke Nanide's `setup` skill. See the [selectors for each client](../README.md#use-the-skills).

Configuration saved inside a plugin cache can be replaced during an update or uninstall. Keep a separate copy of `providers/<provider>/config.local.json` if you customize it. Restore it only after checking that the new package supports those choices.

For marketplace installations, use the provider's plugin manager to update or remove the plugin. For a ZIP installation, repeat the [reinstall steps](installation.md) with the new package. Start a fresh session after updating.

## Report a problem

Include the provider and application version, the installed plugin version from `plugin.json`, your prompt, and the error. For a missing helper, include the path the agent tried to read. Report issues through the repository's GitHub issue tracker.
