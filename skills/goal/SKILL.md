---
name: goal
description: "Run a long-running task through Nanide skills with the collection’s durable execution state and native goal tracking when available. Use when the user invokes goal to start or continue task execution."
---

# Nanide Goal

Use Nanide skills to own a long-running task in the current chat. A direct request such as `goal <task>` requests starting that task with durable goal tracking and the host’s native goal lifecycle when available. A request to explain, edit, or prepare this skill does not request Goal activation. Automatic skill selection alone is not authorization to create a Goal. Honor explicit research-only or planning-only scope.

On return from compaction, make the first checkpoint read a bounded read of the assessment and checklist. If the checkpoint layout is unknown, locate its headings first.

## Start

Follow [mode](../mode/SKILL.md) for playbook selection and [Execution state](../mode/references/execution-state.md) for checkpoints and Goal lifecycle.

Ground the requested outcome and completion check in the user's request and repository evidence. Ask for a task if none is available. Resolve material ambiguity before dependent implementation without inventing acceptance thresholds.

When a request refers to earlier work, identify the proposal, plan, or findings the user selected and any later corrections. Link the existing source in place. If the selected source exists only in chat, save its text and evidence links beside the checkpoint before activating the Goal or starting dependent work. Keep later corrections distinguishable from the original and unresolved choices open. Verify the saved source and its checkpoint links. If the source is missing or the save fails, record the gap and try to recover it. Ask for the missing text if necessary before starting dependent work. A self-contained request needs only the checkpoint.

Reuse a concise execution plan as the checkpoint. If the plan must stay untouched or contains detailed group instructions or accumulated receipts, keep it in place as a source. Save a short checkpoint beside it with the current assessment and checklist. Link to the relevant sections in the original. Use the short checkpoint as the Goal’s pickup path. Prepare and display the plan before creating or continuing a Goal. Keep its path discoverable from the Goal objective or existing checkpoint. Resume from the saved checkpoint. Use [Session pickup](../mode/playbooks/session-pickup.md) to reconstruct missing state when the checkpoint and linked sources cannot resolve it.

Record applicable guidance paths and required checks in the plan and delegate briefs. Revisit them when scope changes.

## Keep the plan visible

Put the current step, blockers, and next action at the top of the checkpoint. List chunks in execution order as Markdown task items (`- [ ]`). Give each an outcome and completion check covering the requested work and constraints. Link each row to the source heading or finding that defines its acceptance criteria when one exists. Keep shared constraints in the current assessment. Store detailed instructions and receipts in the linked records so even a full checkpoint read stays short. Keep a short original request verbatim below the checklist. For a long request, link there to its complete verbatim text in the saved source or a sibling file.

Display the saved plan using the active [provider adapter](../../providers/README.md) when available. Confirm success before reporting a panel as open. Immediately before creating the Goal, send one or two sentences in chat saying which Goal is about to start, with a clickable link to the saved plan. With local tracking, introduce the local plan instead. A missing panel does not block execution. If the save fails, report the path and error and resolve the failure before starting the Goal.

When a chunk passes its completion check, mark its row `- [x]`, record the milestone result there with its evidence link when available, and advance the current step. Leave partial or blocked rows unchecked. Before starting the next chunk, even in the same turn, summarize what passed in one or two sentences and link the updated plan. The final report can carry the last update. Reconcile every required row before completion.

At each continuation, milestone, scope change, post-compaction pickup, or lifecycle assessment, read only the current assessment and checklist first, then check available native Goal status. Read the active row’s cited section by heading or range. If an older Goal points at a combined plan, keep its pickup path valid and put the short assessment and checklist at the top on the next update. Follow Execution state for dependencies or missing links. Reconcile the evidence and save the timestamped assessment before continuing. If nothing changed, update only the timestamp. Record the returned status after a native transition. Label locally tracked status as local.

For each open assignment, keep its owner, artifact, and remaining check beside the owning row. On advancement or pickup, check the latest receipts and live processes. When the assignment passes, replace it with a result link. Apply [Delegation's reuse rule](../mode/references/delegation.md#choose-whether-to-resume-a-delegate) before dispatch.

On pickup, reopen the plan beside the chat only if needed. If a later save fails, report the visible plan as stale and retry at the next checkpoint.

## Amend an active plan

When a user instruction or authorized handoff changes the work, read the saved assessment, checklist, and affected sections. Apply outstanding clarifications in arrival order before the next affected action. A status question or detour alone leaves the objective intact.

Trace each change to the affected outcome, steps, dependencies, and completion checks. Edit those rows in place. Insert new steps in execution order using the existing checklist format. Preserve unaffected wording, headings, order, checkbox states, and evidence links. Remove superseded work from the pending queue and briefly record what retired it. Keep completed work with the evidence it earned. Give newly required proof its own unchecked step. Reassess in-flight assignments before using their results or dispatching more work.

For a material change, record its source and effect in the linked decision trail or history file. Update affected source links to identify the governing version or correction. Refresh the effective objective, completion check, and next action wherever they have changed. Compare the saved plan with its previous version: every changed requirement must be accounted for, and every removed obligation must follow from the clarification. Correct unrelated rewrites. Repeated steering should leave one set of steps. If the amendment cannot be saved, recover it before continuing dependent work.

After compaction, resume at the first authorized, actionable step of the amended checklist. If the native objective predates an amendment, record the difference and follow the provider's lifecycle rules. An incompatible replacement requires resolving the native conflict before claiming completion.

## Return after side work

When the user asks for side work and then continuation, record the first unfinished Goal step before switching. A detour alone does not request a pause. After the detour, read the current assessment and checklist in the same plan and check native status when available. For an active Goal, execute the next authorized step in the same turn. Do the same for a local plan.

For a paused Goal, an explicit request to continue authorizes returning to the work in this turn. If the host still reports paused, say so, identify the provider's resume control for automatic continuation, and do the next authorized step. Report native resumption only after observing active status. Honor a pause that the user has not lifted, unresolved blockers, and host limits. Preserve the existing Goal.

## Finish

At Finish, a request to complete the Goal includes its read-only review and verification assignments within the host’s permissions. Apply these checks to small diffs too. If the operator restricts the review method, give reviewers that same restriction. If required independence is unavailable, leave the review open.

At completion, reconcile every accepted requirement in the governing source and its amendments with a verified result or an open check. Use the selected playbook's completion checks. Before declaring completion or making a final commit or push, open [interrogate](../interrogate/SKILL.md) and follow it to review the complete task diff and resulting artifacts. Include the applicable skills and guidelines from the plan in its review context so the independent audit covers compliance as well as correctness. Let interrogate own reviewer selection, read-only review, synthesis, and lead judgment.

Open [swarm](../swarm/SKILL.md) and follow it to delegate required verification checks, using the repository's existing test and verification skills for the commands and real-surface checks. Let swarm own worker briefs, revision evidence, coverage, and reporting. Assign verification without source edits. Respect each verification skill's resource ownership and approval rules, including any requirement that the coordinator drive a shared app. Reuse review and verification already performed by the selected playbook when their scope and evidence cover the current work. Do not launch a duplicate pass merely because the Goal is ending.

Resolve actionable findings within the authorized task through the selected playbook. Corrections may belong in code, tests, documentation, configuration, or the applicable skills. Use [Authoring a skill](../mode/playbooks/authoring-a-skill.md) for skill corrections. Do not weaken guidance to make the implementation pass. Record out-of-scope findings as follow-ups. Rerun affected verification and review corrected requirements before completion.

Use [show-me-your-work](../show-me-your-work/SKILL.md) for the decision trail and its independent evidence review. In the canonical plan, link the independent review verdict and verification results for the revision they cover. Leave each missing result unchecked and record the failed read or capability, when applicable. Mark the Goal complete only when required acceptance evidence and audits support it. Missing required proof prevents completion. Follow Execution state and current runtime rules for lifecycle transitions and blocked work.

After completing and pushing changes, check for an existing PR for each changed branch before workspace cleanup. Refresh its description using [PR description instructions](../mode/references/pr-descriptions.md). When a stack is available, inspect related PRs and refresh descriptions whose scope, dependencies, validation claims, or stack context changed because of the work. Leave descriptions that remain accurate unchanged. This step does not authorize creating a PR.

Only edit descriptions of PRs personally owned by the user. Verify the PR author against the user's confirmed hosting-service identity before each update. Repository ownership, collaborator access, and write permission do not establish personal ownership. Skip PRs authored by others or with uncertain ownership, and report any affected descriptions left unchanged. Record updated PR links and any verification or publication gaps in the checkpoint.

Before the final handback, clean up temporary branches and workspaces created for the task. Use the [worktree cleanup playbook](../mode/playbooks/worktree-cleanup.md) for task-owned workspaces, including its ownership checks, preservation, hold conditions, and cleanup report. Preserve the canonical checkpoint and needed evidence outside workspaces being removed.

After an authorized push, fetch the relevant remote refs and reset the task's original local branches to their verified origin heads. Check each branch's checkout for uncommitted work and active users before resetting it. Verify that local-only work is included in the pushed result or preserved before replacing a ref. Do not reset unrelated branches or delete remote branches. Delete temporary local branches only after their work is preserved and no checkout needs them.

Retain branches needed for unresolved work, active processes, or uncertain ownership. Record retained branch refs and workspace paths, reasons, and cleanup conditions in the checkpoint. Verify final branch refs and record resets alongside the worktree cleanup report. A queued archive request is pending, not completed cleanup. Resolve required cleanup outcomes and report failures before marking the Goal complete.

Use mode and Execution state for authorization and scheduling rules. This skill adds no authorization for external actions and requires no external preparation or handoff workflow.
