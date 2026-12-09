# Prepare a Nanide plugin release

Build one ZIP for Codex submission and local provider testing. The same source repository supplies the Cursor and Claude marketplaces. Publishing, workspace import, and changing repository visibility are separate actions.

## Build the package

Prepare the repository's Python environment using the [validation instructions](../README.md#validate-changes).

When adding a helper, register its canonical name in `skill-names.json` and set `user-invocable: false` in its frontmatter. If you change a public command's description, run `.venv/bin/python scripts/skills.py generate-launchers` to refresh `skills/aliases/`.

1. Update `.codex-plugin/plugin.json`, `.cursor-plugin/plugin.json`, and `.claude-plugin/plugin.json` to the same new version.
2. Stage the intended package files. The builder includes tracked working-tree files, including staged additions, and excludes untracked files.
3. Run the checks and build command.

```sh
.venv/bin/python scripts/skills.py validate
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/package_plugin.py --check
.venv/bin/python scripts/package_plugin.py --output-dir dist
```

The output is `dist/nanide-<version>.zip` and its SHA-256 sidecar. Keep the native manifests in their hidden directories. A root `plugin.json` overrides the Codex skill list.

The build rejects tracked private configuration and generated state. A directory allowlist limits archive contents. Git-based marketplaces install the repository directly, so the tracked-file check also protects that route. This check does not inspect Git history or detect secrets inside otherwise permitted source files.

The validation workflow builds and uploads the ZIP as a CI artifact. It does not create a GitHub release or publish to a plugin directory.

## Verify the extracted package

Extract the ZIP into a new temporary directory. Validate the extracted package with the repository's Python environment.

```sh
/path/to/repo/.venv/bin/python /path/to/extracted/scripts/skills.py validate
claude plugin validate /path/to/extracted/.claude-plugin/plugin.json
claude plugin validate /path/to/extracted/.claude-plugin/marketplace.json
```

In disposable Codex and Claude Code profiles, register the extracted directory as a marketplace and install `nanide@nanide`. Check the files each client loads for `skills/mode/SKILL.md`, a sibling helper, `providers/README.md`, and `agent-config.json`. Follow the [ZIP installation steps](installation.md).

For Cursor, copy the extracted package into an isolated local plugin test directory supported by your environment. Cursor's documented location is `~/.cursor/plugins/local/<plugin-name>`. Use a test profile without personal Nanide commands or skills. Reload the application. In a new chat, type `/nanide-` and check the five commands. Local imports may be disabled by an administrator. See [Cursor local plugin testing](https://cursor.com/docs/plugins).

## Check the plugin in each app

Test the previous revision and the candidate with the same prompts, starting files, app version, and permissions. Compare exit codes for `scripts/skills.py validate`, `python -m unittest discover -s tests -v`, and `scripts/package_plugin.py --check` across both revisions.

Test a fresh installation and an upgrade from the previous version in separate disposable profiles. Repeat with the checkout and the extracted ZIP. Start each case in a fresh session with one version visible. Compare the command list with the [five selectors for each client](../README.md#use-the-skills). Check for missing, extra, or duplicate names. For Claude Code, also load each directory directly with `claude --plugin-dir /path/to/nanide` in a clean profile. The marketplace filter applies only to marketplace installs.

1. Ask Mode to explain a fixture project with How. Repeat with Architect for a design and Swarm for a parallel review. Check that the read trace shows Mode, its sibling helper, and the active app's adapter from the installed plugin. Request each named workflow through Mode.
2. Run the [question cases](../tests/fixtures/ask.json) with and without a suitable picker. Check that Setup asks once, accepts typed answers, and changes only the chosen role. Confirm cancellation leaves the file intact. Ask Mode to run Automate Me with an existing profile. Check that it asks before replacing the profile.
3. Run the [progress cases](../tests/fixtures/track.json). Verify the first step, amend the second, and resume twice. Compare the list or chat with the saved checkpoint. Check for one next action, no duplicate Goal, and unchanged unrelated rows. Repeat without list access and without Goal controls. Verify that ordinary planning can update a private session checklist without prompting. Check that it starts no execution task, Goal, implementation, or schedule and leaves unauthorized shared lists untouched.
4. In Codex, ask Mode to display the checkpoint with and without panel access. Open the link and check that a queued request stays pending until confirmed. In an authorized scratch repository, compare the attachment path with `git worktree list --porcelain` and the requested base commit. Without registration tools, check that the agent claims only a local checkout where Git is allowed.

Use `swift` and `deep` only in controlled fixtures. For a live run, record the app's available model IDs and supported efforts. Before each case, map the fixture choices to real choices that preserve the case's constraints. For a rejection case, verify that the requested model or effort is unavailable. Substitute the mapped values in the prompt and answer. Keep expected results out of the session.

Follow each fixture's capture instructions. Preserve the raw evidence. In a separate JSON capture, map observed IDs and efforts back to the fixture names. Keep unexpected events and values. If the app lacks an equivalent choice or control, mark that case unsupported. Record any fallback run separately.

From the repository root, compare each normalized capture with its case. These commands check cancellation and a stale list.

```sh
.venv/bin/python tests/check_interaction.py ask cancel /path/to/cancel.json
.venv/bin/python tests/check_interaction.py track stale-list /path/to/stale-list.json
```

Record the app, app version, plugin version, installation path, selector, exposed tools, and outcome for each run. Link redacted transcripts, screenshots, tool events, configuration diffs, checkpoint versions, command exits, and the baseline comparison. Mark unsupported and untested cases separately.

Have the operator review one decision and one pickup for each app. Record the verdict before claiming support. If a workflow loses state, repeats a question, or crosses a permission boundary, withdraw it. Keep the checkpoint and rerun the affected cases with the fallback.

## Publish for Codex

Upload the ZIP using the [OpenAI plugin submission flow](https://developers.openai.com/plugins/deploy/submission). The package includes its display metadata and SVG icon. Codex loads only the five public skills. The package includes no MCP server or lifecycle hooks.

Resolve portal findings and complete any required publisher information. After approval, explicitly publish the listing. For a workspace trial, an administrator can use [workspace plugin publishing](https://developers.openai.com/plugins/build/plugins). The repo marketplace is also available through the commands in the [installation guide](plugins.md).

## Share with other providers

Push the reviewed files to a repository revision teammates can access. Use the [Cursor and Claude installation instructions](plugins.md). Cursor public listing requires its own review. Claude teammates can use the repository marketplace without a public directory listing.

Preserve the license and upstream attribution. Keep existing release tags immutable. For rollback, retain the previous version and follow the provider's version selection or reinstall flow.
