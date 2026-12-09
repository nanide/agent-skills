# Nanide

This collection derives from [pstack in cursor/plugins](https://github.com/cursor/plugins/tree/main/pstack). Its skills, engineering principles, playbooks, and supporting tools provided the foundation for Nanide. Thank you to Lauren Tan and the upstream contributors for that work.

Nanide adds engineering workflows to Cursor, Codex, and Claude Code. Use it to trace unfamiliar code, investigate a bug, or review a change.

## Install as a plugin

Follow the [plugin installation guide](docs/plugins.md) for your client. For Claude Code, you can register the marketplace and install in one command.

```sh
claude plugin install nanide --marketplace nanide/agent-skills
```

To use a specific build, [install Nanide from a standalone ZIP](docs/installation.md).

## Use the skills

Start a fresh chat in your project. Select **mode** and ask how the project starts and where its tests live. Look for an answer that points to files in your project. To request a workflow, enter its selector followed by a space and your request.

| Skill | Cursor | Codex | Claude Code |
| --- | --- | --- | --- |
| Mode | `/nanide-mode` | `$nanide:mode` | `/nanide:mode` |
| Goal | `/nanide-goal` | `$nanide:goal` | `/nanide:goal` |
| Audit | `/nanide-audit` | `$nanide:audit` | `/nanide:audit` |
| Help | `/nanide-help` | `$nanide:help` | `/nanide:help` |
| Setup | `/nanide-setup` | `$nanide:setup` | `/nanide:setup` |

In Cursor, type `/nanide-` to see all five commands. To use a helper in any client, ask Mode by name. For example, enter `/nanide-mode use how to trace a failed invoice retry` in Cursor.

Here are three ways to start. Each example uses one client's spelling. To use it in another client, change only the selector.

| Task | Example message |
| --- | --- |
| Plan in Cursor | `/nanide-mode create a plan to make invoice retries safe. Include a test that retries the same invoice twice.` |
| Ask why in Codex | `$nanide:mode why does the invoice worker acknowledge a job before saving its result?` |
| Investigate in Claude Code | `/nanide:mode investigate why retrying a failed invoice sometimes creates a second charge. Trace one retry and draft a fix plan.` |

Once you have a plan, choose how to run it. These examples use Codex.

- `$nanide:mode implement the plan` works through the agreed change and verifies the result in the current chat.
- `$nanide:goal implement the plan` starts a longer-running task. Goal saves the plan and checkpoints each verified step. If the conversation context is compacted one or more times, the agent can pick up from the saved checkpoint. Hosts with native Goal tracking also show the task's lifecycle status.

You can change a plan while it runs. In the same chat, ask:

```text
$nanide:mode update the plan to cover retries after a worker restart. Add that test before changing the worker, then continue.
```

Goal updates the existing plan, keeps the evidence for completed steps, and continues with the revised work.

### Audit the branch before review

```text
$nanide:audit check changes in this branch
```

Audit compares the changes since the branch split from its base, including relevant uncommitted work, with the task requirements and repository instructions. For the invoice example, it would check whether the restart test actually exercises the retry path and whether its assertions catch a second charge. It reports confirmed defects, the evidence for each finding, and gaps that still need verification. A standalone audit is read-only. During an authorized implementation task, it can also correct findings within that scope.

See the [skill catalog](docs/catalog.md) for other helpers and the [workflow guide](docs/guide/README.md) for more examples.

## Configure model roles

Select Nanide [`setup`](skills/setup/SKILL.md) to inspect or change model roles. See [configuration paths, defaults, and backups](providers/README.md#configuration).

## Install a stable version or roll back

Use a versioned plugin ZIP to install or return to a specific version. See [release and rollback instructions](docs/releases.md).

## Validate changes

From the repository root, use Python 3.9 or newer.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/skills.py validate
.venv/bin/python -m unittest discover -s tests -v
```

The validator parses YAML and checks metadata, local Markdown links, and configuration. See the [authoring playbook](skills/mode/playbooks/authoring-a-skill.md) for instruction changes and the [plugin release guide](docs/plugin-release.md) for packaging and installation checks.

Distributed copies must include the [MIT license](LICENSE) and its attribution.

## Shared workflows and provider support

Shared skills contain workflow decisions. [Provider adapters](providers/README.md) describe host-specific tools and discovery behavior. The [review notes](docs/provider-neutral-review.md) explain the changes and validation limits.

## Upstream attribution

Nanide adds its own skill namespace, provider-neutral workflows, provider adapters, and changes to delegation and verification. Borys maintains this fork independently of upstream.

[upstream.json](upstream.json) records the imported upstream revision, version, and selective imports. See the [upstream update procedure](docs/provider-neutral-review.md#pull-changes-from-pstack).

The MIT license retains Lauren Tan's copyright notice for the upstream material and adds Borys's notice for Nanide modifications. Include the license and copyright notices when redistributing copies or substantial portions of the derived material. [MIT license](LICENSE)
