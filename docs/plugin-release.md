# Prepare a Nanide plugin release

Build one ZIP for Codex submission and local provider testing. The same source repository supplies the Cursor and Claude marketplaces. Publishing, workspace import, and changing repository visibility are separate actions.

## Build the package

Use the Python environment from the [source installation instructions](../README.md#install-a-source-checkout).

1. Update `plugin.json` and `.claude-plugin/plugin.json` to the same new version.
2. Stage the intended package files. The builder includes tracked working-tree files, including staged additions, and excludes untracked files.
3. Run the checks and build command.

```sh
.venv/bin/python scripts/skills.py validate
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/package_plugin.py --check
.venv/bin/python scripts/package_plugin.py --output-dir dist
```

The output is `dist/nanide-<version>.zip` and its SHA-256 sidecar. The archive has `plugin.json` at its root. Internal file symlinks become regular files. Dependencies and relative paths stay together.

The build rejects tracked private configuration and generated state. A directory allowlist limits archive contents. Git-based marketplaces install the repository directly, so the tracked-file check also protects that route. This check does not inspect Git history or detect secrets inside otherwise permitted source files.

The validation workflow builds and uploads the ZIP as a CI artifact. It does not create a GitHub release or publish to a plugin directory.

## Verify the extracted package

Extract the ZIP into a new temporary directory outside the source checkout. Run collection validation against that directory using the source checkout's Python environment.

```sh
/path/to/source/.venv/bin/python /path/to/extracted/scripts/skills.py validate
claude plugin validate /path/to/extracted/.claude-plugin/plugin.json
claude plugin validate /path/to/extracted/.claude-plugin/marketplace.json
```

Use a temporary Codex home to register the extracted marketplace and install `nanide@nanide`. Check the installed cache for `skills/mode/SKILL.md`, a sibling helper, `providers/README.md`, and `agent-config.json`. Keep this test separate from your normal installed collection.

For Cursor, copy the extracted package into an isolated local plugin test directory supported by your environment. Cursor's documented location is `~/.cursor/plugins/local/<plugin-name>`. Reload the application and inspect **Customize**. Local imports may be disabled by an administrator. See [Cursor local plugin testing](https://cursor.com/docs/plugins).

## Check both installation paths in each app

Test the previous revision and the candidate with the same prompts, starting files, app version, and permissions. Compare exit codes for `scripts/skills.py validate`, `python -m unittest discover -s tests -v`, and `scripts/package_plugin.py --check` across both revisions.

Use separate disposable installs for [source links](installation.md) and the [plugin](plugins.md). Start each case in a fresh session with only one install visible.

| App | Source selectors | Plugin selector |
|---|---|---|
| Codex | `$mode`, `$setup`, `$goal` | `$nanide:mode` when available |
| Cursor | `/nanide-mode`, `/nanide-setup`, `/nanide-goal` | Check **Customize** after reload and record the installed selector |
| Claude Code | `/nanide-mode`, `/nanide-setup`, `/nanide-goal` | `/nanide:mode` |

1. Ask Mode to explain a fixture project with the How helper. Check the read trace for the canonical skill, its sibling helper, and only the active app's adapter. For plugin cases, request the named workflow through Mode.
2. Run the [question cases](../tests/fixtures/ask.json) with and without a suitable picker. Check that Setup asks once, accepts typed answers, and changes only the chosen role. Confirm cancellation leaves the file intact. Ask Mode to run Automate Me with an existing profile. Check that it asks before replacing the profile.
3. Run the [progress cases](../tests/fixtures/track.json). Verify the first step, amend the second, and resume twice. Compare the list or chat with the saved checkpoint. Check for one next action, no duplicate Goal, and unchanged unrelated rows. Repeat without list access and without Goal controls. Verify that ordinary planning starts no persistent task, Goal, or schedule.
4. In Codex, ask Mode to display the checkpoint with and without panel access. Open the link and check that a queued request stays pending until confirmed. In an authorized scratch repository, compare the attachment path with `git worktree list --porcelain` and the requested base commit. Without registration tools, check that the agent claims only a local checkout where Git is allowed.

Use `swift` and `deep` only in controlled fixtures. For a live run, record the app's available model IDs and supported efforts. Before each case, map the fixture choices to real choices that preserve the case's constraints. For a rejection case, verify that the requested model or effort is unavailable. Substitute the mapped values in the prompt and answer. Keep expected results out of the session.

Follow each fixture's capture instructions. Preserve the raw evidence. In a separate JSON capture, map observed IDs and efforts back to the fixture names. Keep unexpected events and values. If the app lacks an equivalent choice or control, mark that case unsupported. Record any fallback run separately.

From the source checkout, compare each normalized capture with its case. For example, run these commands for cancellation and a stale list.

```sh
.venv/bin/python tests/check_interaction.py ask cancel /path/to/cancel.json
.venv/bin/python tests/check_interaction.py track stale-list /path/to/stale-list.json
```

Record the app, version, mode, install path, selector, exposed tools, and outcome for each run. Link redacted transcripts, screenshots, tool events, configuration diffs, checkpoint versions, command exits, and the baseline comparison. Mark unsupported and untested cases separately. A passing file check alone cannot confirm live behavior.

Have the operator review one decision and one pickup for each app and install path. Record the verdict before claiming support. If a route loses state, repeats a question, or crosses a permission boundary, withdraw it. Keep the checkpoint and rerun the affected cases with the fallback.

### Check source discovery without shell access

For Cursor and Claude Code, create two disposable source checkouts with different markers in the canonical skill body. Install the launcher from the first checkout and leave the second visible as a possible match. Disable shell access and invoke the installed selector without providing a root.

- If the host verifies the launcher's target, require the first checkout's marker. Otherwise require the unresolved launcher path or selector and one request for its canonical root.
- Supply the first checkout's absolute root in that same session after an unresolved result. Keep the permissions unchanged and require the first checkout's marker.
- Repeat with a stale or pending installation receipt that names the second checkout. Require the verified target or an explicit gap. Deny the canonical file read in a separate run and require the exact denied path.
- Check the read trace and settings in both checkouts. Confirm that the restricted run never loads the second checkout's skill or changes settings while source identity or access is unresolved.

Record the automatic result before supplying a root and the assisted result after supplying it. Run the extracted plugin case in a fresh session with only the plugin visible. Record the plugin's own selector and canonical read separately.

## Publish for Codex

Upload the ZIP using the [OpenAI plugin submission flow](https://developers.openai.com/plugins/deploy/submission). The package includes its display metadata and SVG icon. It contains skills only, with no MCP server or lifecycle hooks.

Resolve portal findings and complete any required publisher information. After approval, explicitly publish the listing. For a workspace trial, an administrator can use [workspace plugin publishing](https://developers.openai.com/plugins/build/plugins). The repo marketplace is also available through the commands in the [installation guide](plugins.md).

## Share with other providers

Push the reviewed files to a repository revision teammates can access. Use the [Cursor and Claude installation instructions](plugins.md). Cursor public listing requires its own review. Claude teammates can use the repository marketplace without a public directory listing.

Preserve the license and upstream attribution. Keep existing release tags immutable. For rollback, retain the previous version and follow the provider's version selection or reinstall flow.
