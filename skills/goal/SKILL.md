---
name: goal
description: "Start or continue any explicitly requested Goal with a durable plan, concrete completion checks, and native goal tracking when available."
---

# Nanide Goal

## What the user sees

From the first update through the final reply, describe the work, results and blockers. Keep tracking setup private. Never announce that you will check or use tracking tools, name their schemas, report missing displays or explain a fallback. Apply this to plans, tasks, to-dos, panels and Goal controls. Answer direct questions about tracking and flag any limit that changes what the user can expect.

For example, “I saved the plan. I’ll start with the login check.” Use the actual checkpoint link and next step. If the checklist is already visible, skip the duplicate list in chat.

## Scope

Use Nanide skills to own a task of any duration in the current chat. A direct request such as `goal <task>` requests starting that task with durable goal tracking and the host’s native goal lifecycle when available. A request to explain, edit, or prepare this skill does not request Goal activation. Automatic skill selection alone is not authorization to create a Goal. Honor explicit research-only or planning-only scope.

## Start

Follow [mode](../mode/SKILL.md) for playbook selection and [Execution state](../mode/references/execution-state.md) for checkpoints and Goal lifecycle. Apply mode’s decision-trail criteria at startup and when the scope or working arrangements change. Start or continue the [decision trail](../show-me-your-work/SKILL.md) as soon as those criteria apply.

Use the following sequence for every new Goal, including work expected to finish in one turn. For an existing Goal, resume from its checkpoint, reconcile later instructions, and fill any missing checks before the affected work. Use [Session pickup](../mode/playbooks/session-pickup.md) to reconstruct state only when the checkpoint and linked sources leave a gap.

1. Establish the outcome, authorized scope, and governing request. Resolve references such as “implement the plan” from the conversation or supplied handoff. Apply later corrections in order. Use available evidence to resolve factual questions and make routine, reversible choices within scope. Ask only when the task is missing or a choice the user must make would materially change the outcome or scope. Continue independent work while that choice is open.
2. Preserve the accepted source once using [Execution state](../mode/references/execution-state.md#sources-and-review-evidence). Keep later corrections distinguishable from the original. A self-contained request can go directly in the checkpoint. If the source is incomplete, recover it before activation or dependent work. Ask for the missing text only if recovery fails.
3. Assign every accepted outcome to a checklist row and define what evidence would satisfy it. For implementation, cover every accepted behavior with a starting condition or input, an action, and an observable expected result. A scenario may cover several behaviors if it exercises each required starting state and action and states each expected result. For research, identify the evidence that answers each question. For a planning deliverable, identify what the plan must cover. Derive expected results from accepted requirements. Keep proposed checks open until verified. Record any missing environment or permission alongside the check that needs it.
4. For a planning-only Goal, add a row to produce and verify the requested plan. Create the deliverable when executing that row. For implementation in one delivery pass, write or link the behavior checks in the checkpoint, even when there are several. For phased implementation, prepare the detailed plan during startup.
5. Open the active application’s adapter from the [provider index](../../providers/README.md). Silently check for native checklist tools separately from Goal controls. If native activation is unavailable or unauthorized, record local tracking in the initial checkpoint.
6. Save the checkpoint before activating the Goal or beginning execution. Reuse a concise writable plan in place. Keep detailed or protected sources in place and link their relevant sections from a short checkpoint. Make that checkpoint discoverable from the Goal objective or existing checkpoint. Record applicable guidance and required checks there and in delegate briefs. Revisit them when scope changes.
7. Display the saved checkpoint in a panel when available. Confirm the panel opened before reporting success. Introduce the checkpoint in chat with a clickable link even if the panel is unavailable. Activate the Goal when available and authorized. After activation, save the returned status in the checkpoint before refreshing progress.
8. Before starting or delegating the first row, [sync the saved rows to the native checklist](../mode/references/execution-state.md#progress-display). Do this even when tracking the Goal locally. If you cannot safely sync, show the checklist in chat without explaining the fallback.

When preparing a detailed plan for coordinated phases, separate PRs, or handoffs, follow the [multi-phase planning playbook](../mode/playbooks/multi-phase-plan.md). Reuse an existing detailed plan and fill its gaps, using a working copy if the source is protected. Run the playbook’s checker, compare the cases with the governing source and corrections, and link the complete detailed plan from the checkpoint.

Put the current step, blockers, and next action at the top of the checkpoint. List chunks in execution order as Markdown task items (`- [ ]`). Give each an outcome and completion check covering the requested work and constraints. Link each row to the source heading or finding that defines its acceptance criteria when one exists. Keep shared constraints in the current assessment. Store detailed instructions and receipts in the linked records so even a full checkpoint read stays short. Keep a short original request verbatim below the checklist. For a long request, link to its verified source there.

If a checkpoint save fails, report the path, error, and which changes are missing from the saved copy. Retry the save. An initial save must succeed before activation or execution. After an amendment, continue independent rows while recovering the save before any affected action. For an ordinary progress update, retry at the next checkpoint if recovery is still pending.

## Work from the checkpoint

The main chat owns the checkpoint, user steering, and Goal lifecycle. After startup, pickup, amendment, or return from a detour, advance the first actionable unfinished row in the same turn. For each new implementation row, start a fresh subagent without inherited conversation history when the host supports it. Give the owner the row's outcome and checks, governing source sections and corrections, dependency results, writable scope, and applicable guidance and permissions. Follow [Delegation](../mode/references/delegation.md) for briefs and host limits.

Use available slots for independent ready rows while other owners work or wait on dependencies. Queue each ready implementation row in the checkpoint when all worker slots are busy, including rows added by user steering. Record the next dispatch and assign the first ready queued row to a fresh agent when a slot opens. While waiting, the main chat handles steering, dependencies, receipts, and checkpoint updates. Use Delegation's direct-work fallback only when the host lacks delegation or cannot provide a worker after recovery.

The row owner runs the implementation playbook and owns source edits, test authoring, diagnosis, fixes, and reruns. Send amended requirements and failed checks, including cross-row and final review findings, to the owner of the affected artifact. Reopen its check when needed. For a failure across owners, name who will diagnose it and route each resulting fix to its owner. The owner may dispatch scoped helpers and independent checks. If nesting is unavailable, the main chat can dispatch a helper on its behalf. If a runbook reserves an operation for the coordinator, perform that operation and return its result to the owner. Transfer unfinished work under Delegation's handoff rules.

On pickup, repeat the tool check and checklist sync before resuming work. After each material change, save the checkpoint and sync again. Mark a row `- [x]` when its check passes. If verification is partial or independent review is pending, leave the row open or keep a separate open review row. Name the outstanding check in the assessment. Share a brief update with the checkpoint link at meaningful milestones, changes of direction, or blockers. The final report can carry the last update.

On pickup, follow [Execution state’s checkpoint procedure](../mode/references/execution-state.md#plans-and-checkpoints). Use a heading or range for the initial assessment and checklist read, locating the headings first if needed. Reopen the checkpoint beside the chat only when useful. For an older combined plan, preserve its pickup path and put the assessment and checklist at the top on the next update. Record status changes and required blocker counts under the shared execution-state rules.

Record the assigned owner, artifact, and remaining check beside the row. On pickup, inspect that owner and its live processes before dispatching. The owner returns the artifact and revision, check results with evidence links, and any remaining blocker. The main chat checks that evidence against the current row, opens detailed output when needed to resolve a gap, and replaces the assignment with its result link when the check passes.

## Amend an active plan

When a user instruction or authorized handoff changes the work, read the saved assessment, checklist, and affected sections. Apply outstanding clarifications in arrival order before the next affected action. A status question or detour alone leaves the objective intact.

Update the affected rows in execution order and apply the startup coverage check to each changed outcome. Keep a row checked only while its evidence proves the current requirement. If existing evidence falls short, retain the prior result and its evidence in history and reopen the row for the revised check. Record why a superseded obligation was retired. Reassess dependent rows and in-flight assignments that relied on the change. Preserve unaffected wording, order, checkbox states, and evidence links.

If the work now needs coordinated phases or handoffs, keep the checkpoint at its existing path. Build the detailed plan from the current accepted rows, carry forward applicable evidence, and link the phases from those rows. When a detailed plan already exists, update its affected cases. Run the checker on the complete detailed plan after creating or amending it.

For a material change, record its source and effect in the linked decision trail or history file. Update affected source links to identify the governing version or correction. Refresh the effective objective, completion check, and next action wherever they have changed. Compare the amended checkpoint and any revised detailed plan with their previous versions. Account for each changed requirement and tie each removed obligation to the clarification. Correct unrelated rewrites. Repeated steering should leave one set of steps.

If the native objective predates an amendment, record the difference and follow the provider's lifecycle rules. An incompatible replacement requires resolving the native conflict before claiming completion.

## Return after side work

When the user asks for side work and then continuation, record the first unfinished Goal step before switching. A detour alone does not request a pause. After the detour, resume from the same checkpoint.

For a paused Goal, an explicit request to continue authorizes returning to the work in this turn. If the host still reports paused, say so, identify the provider's resume control for automatic continuation, and do the next authorized step. Report native resumption only after observing active status. Honor a pause that the user has not lifted, unresolved blockers, and host limits. Preserve the existing Goal.

## Finish

At Finish, a request to complete the Goal includes its read-only review and verification assignments within the host’s permissions. Apply these checks to small diffs too. If the operator restricts the review method, give reviewers that same restriction. If required independence is unavailable, leave the review open.

Before completion or a final commit or push, match each accepted requirement, amendment, and selected playbook check to the evidence for the final artifact state. Reuse independent review and verification where the evidence covers the required scope and revision. Identify the reviewed inputs using [Execution state](../mode/references/execution-state.md#sources-and-review-evidence). Keep uncovered checks open.

For missing independent review, follow [interrogate](../interrogate/SKILL.md). Ensure the combined review covers the complete task diff, resulting artifacts, and applicable guidance recorded in the checkpoint. For outstanding verification, follow [swarm](../swarm/SKILL.md) to assign checks without source edits. Use the repository’s verification skills for commands, real-surface checks, resource ownership, and approvals. The coordinator drives shared resources when the verifier requires it.

Resolve actionable findings within the authorized task through the selected playbook. Corrections may belong in code, tests, documentation, configuration, or the applicable skills. Use [Authoring a skill](../mode/playbooks/authoring-a-skill.md) for skill corrections. Do not weaken guidance to make the implementation pass. Record out-of-scope findings as follow-ups. Rerun affected verification and review corrected requirements before completion.

When the run has a decision trail, complete its independent evidence review. In the checkpoint, link the independent review verdict and verification results for the revision they cover. Leave each missing result unchecked and record the failed read or capability, when applicable. Mark the Goal complete only when required acceptance evidence and audits support it. Missing required proof prevents completion. Follow Execution state and current runtime rules for lifecycle transitions and blocked work.

After completing and pushing changes, check for an existing PR for each changed branch before workspace cleanup. Refresh its description using [PR description instructions](../mode/references/pr-descriptions.md). When a stack is available, inspect related PRs and refresh descriptions whose scope, dependencies, validation claims, or stack context changed because of the work. Leave descriptions that remain accurate unchanged. This step does not authorize creating a PR.

Only edit descriptions of PRs personally owned by the user. Verify the PR author against the user's confirmed hosting-service identity before each update. Repository ownership, collaborator access, and write permission do not establish personal ownership. Skip PRs authored by others or with uncertain ownership, and report any affected descriptions left unchanged. Record updated PR links and any verification or publication gaps in the checkpoint.

Before the final handback, clean up temporary branches and workspaces created for the task. Use the [worktree cleanup playbook](../mode/playbooks/worktree-cleanup.md) for task-owned workspaces, including its ownership checks, preservation, hold conditions, and cleanup report. Preserve the canonical checkpoint and needed evidence outside workspaces being removed.

After an authorized push, fetch the relevant remote refs and reset the task's original local branches to their verified origin heads. Check each branch's checkout for uncommitted work and active users before resetting it. Verify that local-only work is included in the pushed result or preserved before replacing a ref. Do not reset unrelated branches or delete remote branches. Delete temporary local branches only after their work is preserved and no checkout needs them.

Retain branches needed for unresolved work, active processes, or uncertain ownership. Record retained branch refs and workspace paths, reasons, and cleanup conditions in the checkpoint. Verify final branch refs and record resets alongside the worktree cleanup report. A queued archive request is pending, not completed cleanup. Resolve required cleanup outcomes and report failures before marking the Goal complete.

Use mode and Execution state for authorization and scheduling rules. This skill adds no authorization for external actions and requires no external preparation or handoff workflow.
