# Set up Nanide skills

Install Nanide through your client's plugin manager. Follow the [installation steps for your client](../../README.md#install-as-a-plugin).

The examples use Codex plugin selectors. Use the [selector table](../../README.md#use-the-skills) for Cursor and Claude Code. In any client, you can ask mode to use a helper by name.

## Pick your models

Invoke `$nanide:setup` to inspect the defaults in [agent-config.json](../../agent-config.json) or save model choices to `providers/<provider>/config.local.json` inside the installed plugin. Every unconfigured role inherits the parent chat's model. `auto` and `inherit-parent` both omit model and reasoning overrides.

An explicit role override contains `model` and optionally `reasoning_effort`. Use only values supported by the current subagent tool. A panel role can contain a list of overrides. Its length sets the reviewer count. Otherwise `panel_size` sets the count, with two as the default. Queue reviewers within the available concurrency limit.

Setup preserves existing overrides unless you ask to change them. Remove a role's override to restore inherited execution. Unsupported configured models are reported rather than replaced with a guessed model. Independent reviewers can use the same model. The report says which models actually ran.

## Choose verification for your project

Use the repository's existing verification tools first. If none can prove the changed behavior, `create-verification-skill` can create a project skill with launch, control, evidence, and cleanup steps. It follows the repository's skill-directory convention. Personal skills use the selected [provider adapter](../../providers/README.md).

Use `create-formal-verification-skill` when one important property needs a model checker or another verifier. The result states the model, bounds, and limitations. Neither generator changes product code or creates schedules merely because you ran setup.

## Keep cost in check

Use fewer reviewers when independent coverage does not need more. Choose supported role overrides deliberately. Inherited execution avoids a stale model catalog. There is no fixed model-family or reasoning-budget ladder.

## Run your first task

```text
$nanide:mode add a --json flag to this command. text output stays byte-identical. verify both.
```

Start a fresh chat after installing or updating the plugin. Mode selects a playbook, tracks its steps in the available plan tool or a checklist, and loads the bundled helpers it needs. Follow-ups keep the current task's scope.

Next: [Route work through `$nanide:mode`](./02-nanide-mode.md).
