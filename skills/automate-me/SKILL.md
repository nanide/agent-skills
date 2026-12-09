---
name: automate-me
user-invocable: false
description: "Use for \"automate me\", \"create/update/refresh my -mode skill\", \"turn/capture my preferences or working style into a skill\", or wanting agents to follow how the user works. Drafts or revises a personal -mode skill with bundled authoring guidance and unslop, optionally pulling fresh evidence from recent transcripts."
---

# Automate me

A guided flow for turning the user's working conventions into a skill agents will follow. The output is one `-mode` skill tailored to them (e.g. `jay-mode`, `priya-mode`).

This workflow combines the inline mining pass in step 1, [Authoring a skill](../mode/playbooks/authoring-a-skill.md), and the bundled [unslop](../unslop/SKILL.md) skill.

## Flow

### 0. Check for an existing skill

Look for a matching mode in the active host’s configured personal skill directory and any explicitly supplied repository skill directory. Use the [provider adapter](../../providers/README.md) to locate these. Include existing category directories. If a matching skill exists and the request leaves the intent unclear, follow [Ask once](../mode/SKILL.md#ask-once). Recommend updating the existing skill and offer to start fresh. If the user wants a fresh start, ask why unless they already explained. Wait for the choice before replacing any content.

Update mode changes the rest of the flow:
- Step 1 uses history since the last edit when that date is known. Use Git history only for tracked skills; otherwise report the available time boundary.
- Step 2 asks what's changed or missing, not what to capture from zero.
- Step 4 edits the existing file in place if it has a durable destination. Preserve sections the user hasn't contradicted. Revise ones with new evidence.

### 1. Mine their history

Use the current conversation and available list/read chat tools. Limit retrieval to the requested project, topic, and time window. Do not scan unrelated private chats or guess transcript paths. When only summaries are available, label that evidence limit.

When a broad history request calls for separate time or topic slices, use read-only subagents under [Delegation](../mode/references/delegation.md). Give each the exact allowed chat IDs or scope. Workers return patterns and evidence references without messaging the source chats. Look for these signals.

- Response preferences (length, tone, format, "dumb it down" corrections)
- Delegation habits (subagents, models, specialized workflows, parallelism)
- Verification posture (what "done" means, unit tests vs live repro, reviewers)
- Code and prose discipline (style, principles cited, lint/format tools)
- Process conventions (worktrees, commits, PRs, review/merge tooling)
- Meta preferences (fixing skills mid-task, proposing new ones)

Cross-check across slices before elevating a signal. Patterns seen in 2+ slices are high-confidence. Lone signals are weak and usually get dropped.

### 2. Ask the user directly

For preferences the request and evidence leave open, follow [Ask once](../mode/SKILL.md#ask-once). Ask one or two focused questions.

### 3. Cluster findings

Group the combined signals into sections. Common ones (use only what applies):

- **Response style**: length, tone, format.
- **Autonomy**: how much to do without asking, MCP tool use.
- **Understand first**: which skills to reach for when scoping or investigating a change.
- **Subagents**: default, parallelism, model-to-task, specialized workflows.
- **Prose / code discipline**: principles, lint tools, style guides.
- **Review and verify**: repro posture, verification skills, live-testing tools.
- **Process**: git worktrees, commits, PRs, review/merge tooling.
- **Skills**: skill-authoring habits, fix-the-skill-first, proposing new skills.

The [mode](../mode/SKILL.md) skill shows the shape. Read it for granularity. Don't copy its content. The user's rules are not the same as mode's.

### 4. Draft the skill

Follow [Authoring a skill](../mode/playbooks/authoring-a-skill.md) to author the skill.

- Preserve the category of an existing personal mode. Use the active provider's personal skill directory for a new personal mode or the repository's skill directory when requested. Resolve the destination before writing. If an existing source lives in a plugin cache or in a Nanide checkout used only for authoring, read it as input and choose a durable destination outside both.
- Handle: the user's first name or chosen identifier.
- Frontmatter `description`: trigger on their name + `$<handle>-mode` + "work in their style", not on generic keywords like "write code" or "review PR".
- Frontmatter formatting: follow the bundled authoring playbook. Keep `description` as one YAML scalar. Quote it or use `description: >-` with indented continuation lines when punctuation or wrapping requires it.
- Preserve existing invocation policy. For a new skill, use the host's normal discovery behavior unless the user requests explicit-only invocation. If the skill needs discovery metadata, check the [host adapter](../../providers/README.md) for the format and save it with the generated skill at the path the host expects.

### 5. Iterate on prose

Apply the bundled [unslop](../unslop/SKILL.md) skill and authoring playbook to every line.

Show the draft to the user and take feedback. Expect multiple iterations. Cut ruthlessly. A mode skill is not a manual.

### 6. Land it

Validate the saved skill and its local links with the checks in the bundled authoring playbook. Personal skills need no repository or PR. For requested repository delivery, follow its branch and PR runbooks and use the verified base branch. Do not publish unrelated configuration.

## Guardrails

- **Don't overfit to one conversation.** A preference stated once and contradicted another time is noise. Require multiple instances before codifying it.
- **Don't be clever.** Restating other skills' contents, inventing metaphors, or writing "poetic" prose for an agent reader is cost without benefit. Keep it operational.
- **Keep the result portable.** Write the user's conventions directly in the saved skill. Link to files maintained alongside the skill or in its project. Honor applicable repository instructions and runbooks.
- **Keep sections minimal.** Only add a section if the user has a specific, non-default rule there. "Communicate clearly" is not a section. "Short paragraphs. Tables when comparing options. Bullets only when items are genuinely parallel." is.
- **Name conventions generic.** Use "the user" or "the human" in imperatives, not the author's first name.
- **Don't force symmetry.** If a user has no process rules worth writing down, skip the Process section entirely.

## Evaluation

A `-mode` skill has subjective prose choices. Validate its structure and check any operational rules with representative scenarios. A benchmark loop is unnecessary for a tone-only edit. Vibe-check with the user: does it read like them? Did it miss anything? Then ship.

Run a description-optimization loop only if the skill's trigger accuracy turns out to be a problem in practice.

## When not to use

- User wants a task-specific skill (not working conventions): [Authoring a skill](../mode/playbooks/authoring-a-skill.md), no mining required.
- User wants to capture one narrow workflow (e.g. "how I write commit messages"). That's a regular skill, not a mode skill.
