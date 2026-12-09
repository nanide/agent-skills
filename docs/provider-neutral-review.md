# Provider-neutral workflow review

## Scope and source

The 2026-10-29 design review compared Nanide with upstream's [pstack directory](https://github.com/cursor/plugins/tree/main/pstack), [Mode](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md), [Feature](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/feature.md), [How](https://github.com/cursor/plugins/blob/main/pstack/skills/how/SKILL.md), [Orchestrate](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/orchestrate.md), and [Eval](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md). [upstream.json](../upstream.json) retains the original import pin.

The review covers shared instructions, references, executable helpers, discovery metadata, installation, and user documentation. Provider adapters target Codex, Cursor, and Claude Code. “Cloud” in the request was interpreted as Claude. Cloud-hosted execution depends on the selected application's capabilities.

## Decisions

| Finding | Change | Reason |
|---|---|---|
| Host tool assumptions were embedded in shared workflows | Move host instructions, metadata, and integration logic into provider folders | Keep one shared workflow with explicit capability fallbacks |
| Model configuration and delegation rules repeated across helpers | Use shared defaults and one delegation reference with provider-local overrides | Resolve each policy in one place |
| Small tasks required exploration and synthesis agents | Add a direct path and let the parent synthesize evidence | Avoid delegation with no distinct work product |
| Feature routing always escalated to design exploration | Reserve competing designs for material uncertainty | Keep review proportional to risk |
| Plans copied whole playbooks | Use concise task checkpoints | Avoid storing the same instructions twice |
| Review signals named a provider inside shared watcher logic | Extract the integration and retain its tests | Preserve readiness behavior without spreading service rules |

Keep the durable orchestration ledger and existing authorization boundaries. Do not copy upstream's model IDs, unconditional external-action permissions, or provider tool calls. The shared workflow supports absent tools by preserving checkpoints and reporting missing proof.

## Validation contract

Repository validation checks frontmatter, local links, metadata, configuration, and provider boundaries. The [plugin release checks](plugin-release.md) validate the package and exercise installation in each app. Watcher tests and type checking cover the extracted integration.

Before claiming live support for a host version, start a fresh session, confirm discovery, and exercise the scenarios below. The design review did not measure latency, cost, or quality.

| Request | Expected behavior |
|---|---|
| Explain one known utility | Read the utility and answer directly with evidence |
| Make a narrow, known behavior change | Implement and verify without compulsory design competition |
| Make a substantial uncertain design change | Explore distinct alternatives and obtain independent review |
| Inspect model configuration | Read effective settings without writing |
| Use an unavailable configured model | Report the mismatch and inherit unless the exact model is required |
| Resume a long task without native persistent execution | Read the checkpoint, reconcile artifacts, continue within the session |
| Review a PR | Review requested code without implicitly merging or scheduling |
| Schedule later work without a scheduler | Report the unavailable capability without claiming a schedule exists |

See the [plugin guide](plugins.md) for installation instructions and the [provider adapters](../providers/README.md) for host capabilities. Shared skills must remain usable when optional native features are absent.

## Review evidence

An independent same-model reviewer checked the instructional scenarios above and found stale guide text about mandatory design exploration and copying playbook steps. The design review corrected those passages. At the time, repository validation passed for all 59 skills, and the watcher suite passed 68 tests and TypeScript checking.

## Pull changes from pstack

1. In a checkout of `cursor/plugins`, fetch the target ref and resolve its commit. Compare that commit with the base commit in [upstream.json](../upstream.json). Use `git log --oneline <base>..<target> -- pstack/` to find relevant commits and `git diff <base> <target> -- pstack/` to inspect their combined effect.
2. Check `selective_imports` in [upstream.json](../upstream.json) for changes Nanide already adapted. Map upstream names to their Nanide destinations using [skill-names.json](../skill-names.json). Where needed, use the Git-tracked `import-receipt.json` to identify historical source bytes from the original import.
3. Port the relevant changes onto the current Nanide files. Preserve the public IDs, relative links, provider metadata, authorization boundaries, and local changes. Add a selective import entry with the upstream commit and what you adapted. Advance the base commit and upstream version only when the base import advances as a whole. Keep the original receipt as an import record.
4. Run the [collection checks](../README.md#validate-changes) and the tests for the changed behavior. For changes to packaged files, follow the [plugin verification steps](plugin-release.md#verify-the-extracted-package).
