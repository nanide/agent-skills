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

## Install in Cursor

1. Open **Customize** in Cursor and choose **From GitHub Repository**.
2. Paste `https://github.com/nanide/agent-skills` and import the repository.
3. Select **Nanide → Install** and choose **User** to make the commands available across your projects.
4. In a new chat, type `/nanide-` to see the five commands.

To register the marketplace through the Cursor CLI, run the following command. Then open **Customize** and install **Nanide** with **User** scope.

```sh
agent plugin marketplace add https://github.com/nanide/agent-skills
```

### Install from a ZIP

If GitHub import is unavailable, follow the [Cursor ZIP installation](installation.md#cursor).

### Distribute through a Cursor team marketplace

A team administrator can import this repository once for the team.

1. Open **Dashboard > Plugins & MCPs > Team Marketplaces**.
2. Select **Add Marketplace**, then **Import from Repo**.
3. Enter `https://github.com/nanide/agent-skills` and grant repository access when prompted.
4. Select **Add to Marketplace** and review Nanide. Under **Marketplace Settings**, set **Marketplace Access** and save. To give teammates access through Cursor when they lack GitHub repository access, enable **Serve marketplace from Cursor** and wait for the initial sync.

Teammates open **Customize**, find the plugin, and select **Install**. Cursor reads `.cursor-plugin/plugin.json`. Team marketplaces require a supported Teams or Enterprise plan. See [Cursor plugin installation](https://cursor.com/docs/plugins).

For public discovery, the maintainer must submit the repository through [Cursor's publishing portal](https://cursor.com/marketplace/publish). A catalog in Git does not create that listing.

## Install in Claude Code

Run these commands inside Claude Code.

```text
/plugin marketplace add nanide/agent-skills
/plugin install nanide@nanide
```

The equivalent shell commands are `claude plugin marketplace add nanide/agent-skills` and `claude plugin install nanide@nanide`. See [Claude Code marketplaces](https://code.claude.com/docs/en/plugin-marketplaces).

## Configure and update

Start a fresh session after installing and follow the [selector guide](../README.md#use-the-skills). If you customized model roles, follow the [configuration backup and restore steps](../providers/README.md#configuration).

For marketplace installations, use the provider's plugin manager to update or remove the plugin. For a ZIP installation, repeat the [reinstall steps](installation.md) with the new package. Start a fresh session after updating.

## Report a problem

Include the provider and application version, the version from your provider's plugin manifest, your prompt, and the error. For a missing helper, include the path the agent tried to read. Report issues through the repository's GitHub issue tracker.
