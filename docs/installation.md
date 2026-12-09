# Install or reinstall Nanide from a ZIP

Download `nanide-<version>.zip` if your chosen version includes a plugin asset. [Nanide releases](https://github.com/nanide/agent-skills/releases)

For a specific build, open its successful **Validate collection** run and download the **nanide-plugin** artifact. Extract the artifact to get the plugin ZIP. [GitHub Actions workflow runs](https://github.com/nanide/agent-skills/actions/workflows/validate.yml)

Extract the plugin ZIP into a new directory. Find the root directory that contains `plugin.json`, `skills/`, and the marketplace catalogs. Keep the entire directory together.

Before switching packages, back up `providers/<provider>/config.local.json` if you customized model roles. Save your backup outside the installed plugin.

## Codex

If a Nanide plugin is already installed, remove it with `codex plugin remove nanide@nanide`. If the `nanide` marketplace points somewhere else, remove it with `codex plugin marketplace remove nanide`.

Register the extracted directory and install the plugin. If that directory is already registered, skip the first command.

```sh
codex plugin marketplace add /path/to/nanide
codex plugin add nanide@nanide
```

Start a fresh chat and invoke `$nanide:mode`. See the [Codex marketplace commands](https://developers.openai.com/plugins/build/plugins#add-a-marketplace-from-the-cli).

## Cursor

1. In **Customize**, remove any marketplace installation of Nanide.
2. If `~/.cursor/plugins/local/nanide/` already exists, move it outside the local plugin directory.
3. Copy the extracted files into `~/.cursor/plugins/local/nanide/`. Check that `plugin.json` is directly inside `nanide/`.
4. Run **Developer: Reload Window**. Open **Customize** and confirm that the Nanide skills appear.

Your administrator may need to enable local plugin imports. See [Cursor local plugin testing](https://cursor.com/docs/plugins#test-plugins-locally).

## Claude Code

If Nanide is already installed, remove it with `claude plugin uninstall nanide@nanide` in the scope where you installed it. If the `nanide` marketplace points somewhere else, remove it with `claude plugin marketplace remove nanide`.

Register the extracted directory and install the plugin. If that directory is already registered, skip the first command. Keep the directory available after installation.

```sh
claude plugin marketplace add /path/to/nanide
claude plugin install nanide@nanide --scope user
```

Start a fresh session and invoke `/nanide:mode`. See the [Claude Code plugin guide](https://code.claude.com/docs/en/plugins/install).

## Restore model configuration

If you saved custom model roles, restore them after checking that the installed version supports those choices. See [configuration precedence](../providers/README.md#configuration).

## Choose a collection for the task

Explicitly invoke a Nanide skill or ask to use Nanide to select it for the current task. Keep that collection through the task's continuations unless you explicitly switch. A repository default applies only when you have yet to choose a collection.

To set a project default, add the following to the project's `AGENTS.md`.

```text
When the user has not explicitly selected a collection for the current task, use Nanide for completion audits and PR work. Keep an explicit collection choice through the current task unless the user switches.
```

Selecting Nanide chooses the workflow within the task's existing authorization. See [Nanide's collection selection guidance](../skills/mode/SKILL.md#select-a-collection-for-the-task) and [review scenarios](collection-selection-scenarios.md).
