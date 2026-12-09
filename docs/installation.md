# Install or reinstall Nanide from a ZIP

Download `nanide-<version>.zip` if your chosen version includes a plugin asset. [Nanide releases](https://github.com/nanide/agent-skills/releases)

For a specific build, open its successful **Validate collection** run and download the **nanide-plugin** artifact. Extract the artifact to get the plugin ZIP. [GitHub Actions workflow runs](https://github.com/nanide/agent-skills/actions/workflows/validate.yml)

Extract the plugin ZIP into a new directory. Keep the full package together, including `skills/`, `providers/`, and the hidden directories `.agents/`, `.codex-plugin/`, `.cursor-plugin/`, and `.claude-plugin/`. The commands below use `/path/to/nanide` for the directory that contains them.

If you customized model roles, follow the [configuration backup and restore steps](../providers/README.md#configuration).

## Remove old checkout links

If you still have the original checkout with its installer, run `.venv/bin/python scripts/skills.py uninstall --provider <provider> --dry-run` there. Use the original `--target-dir` for a custom discovery directory. Omit `--provider` for the old `agent-skills` bundle link. If the preview lists only the old Nanide links you intend to remove, rerun the same command without `--dry-run`. For the original instructions, run `git show 269c506:docs/installation.md` in the Nanide repository.

If the old installer is unavailable, use its install record under `.agent-skills/<discovery-directory-name>/` beside the discovery directory to identify candidates. Verify each exact path and symlink target against the old checkout before removing the link. Preserve uncertain entries, the checkout, configuration, and backups.

## Codex

If a Nanide plugin is already installed, remove it with `codex plugin remove nanide@nanide`. If the `nanide` marketplace points somewhere else, remove it with `codex plugin marketplace remove nanide`.

Register the extracted directory and install the plugin. If that directory is already registered, skip the first command.

```sh
codex plugin marketplace add /path/to/nanide
codex plugin add nanide@nanide
```

See the [Codex marketplace commands](https://developers.openai.com/plugins/build/plugins#add-a-marketplace-from-the-cli).

## Cursor

1. In **Customize**, remove any marketplace installation of Nanide.
2. If `~/.cursor/plugins/local/nanide/` already exists, move it outside the local plugin directory.
3. Copy the extracted files into `~/.cursor/plugins/local/nanide/`. Include hidden directories. Check for `~/.cursor/plugins/local/nanide/.cursor-plugin/plugin.json`.
4. Run **Developer: Reload Window**. In a new chat, type `/nanide-` and check for the [five Nanide commands](../README.md#use-the-skills).

Your administrator may need to enable local plugin imports. See [Cursor local plugin testing](https://cursor.com/docs/plugins#test-plugins-locally).

## Claude Code

If Nanide is already installed, remove it with `claude plugin uninstall nanide@nanide` in the scope where you installed it. If the `nanide` marketplace points somewhere else, remove it with `claude plugin marketplace remove nanide`.

Register the extracted directory and install the plugin. If that directory is already registered, skip the first command. Keep the directory available after installation.

```sh
claude plugin marketplace add /path/to/nanide
claude plugin install nanide@nanide --scope user
```

See the [Claude Code plugin guide](https://code.claude.com/docs/en/plugins/install).

## Try the installed plugin

Start a fresh session. Check for the [five Nanide commands](../README.md#use-the-skills). Ask Mode to use How to explain where your project starts.

## Choose a collection for the task

Explicitly invoke a Nanide skill or ask to use Nanide to select it for the current task. Keep that collection through the task's continuations unless you explicitly switch. A repository default applies only when you have yet to choose a collection.

To set a project default, add the following to the project's `AGENTS.md`.

```text
When the user has not explicitly selected a collection for the current task, use Nanide for completion audits and PR work. Keep an explicit collection choice through the current task unless the user switches.
```

Selecting Nanide chooses the workflow within the task's existing authorization. See [Nanide's collection selection guidance](../skills/mode/SKILL.md#select-a-collection-for-the-task) and [review scenarios](collection-selection-scenarios.md).
