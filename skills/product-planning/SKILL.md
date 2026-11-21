---
name: product-planning
description: "Write, revise, or review a feature or product development plan. Use for small features, product comparisons, research and requirements, multi-cycle delivery, scope changes, and splitting work into linked subplans."
---

# Plan a feature or product

Resolve this skill through symlinks. Give delegates the absolute path to the sibling [Mode skill](../mode/SKILL.md) under its [delegation rules](../mode/references/delegation.md).

Use the plan the user names or the one established in the conversation. Check the project’s existing plans and documentation conventions. Ask which plan to edit if several match and the choice matters. Use [Execution state](../mode/references/execution-state.md#where-to-save-a-plan) to choose between a chat draft, a shared document, and a private plan folder. Planning covers research and edits to planning documents. Starting implementation, creating issues, publishing, or activating a Goal requires a separate request.

## Start at the scale of the decision

For one clear outcome, write a paragraph naming who benefits, what changes, the scope boundary, and how someone can demonstrate success. Mention a prerequisite only when it affects delivery. Add an identifier when another item needs to reference the outcome.

## Choose the reference for the request

Read the matching reference before performing that part of the task. Use the compact path above for a settled single outcome. Combine references when the request includes several decisions.

| When the request involves | Read |
|---|---|
| An uncertain problem, user need, first release, or substantially changed scope | [Scope](references/scope.md) |
| Deciding whether an idea is worth pursuing or choosing among product approaches | [Discovery](references/discovery.md) |
| Choosing an outcome measure, interpreting usage, or deciding whether to widen, change, or stop a pilot | [Measurement](references/measurement.md) |
| Refining a draft, finding material gaps, or reconciling conflicting plan decisions | [Refinement](references/refinement.md) |
| Comparing products, applying their findings, or revisiting a decision informed by a comparison | [Product research](references/product-research.md) |
| Expanding across cycles, sizing work, prioritizing outcomes, or revisiting delivery order | [Cycles](references/cycles.md) |
| Splitting subplans, changing inputs, deferring work, or tracing blocked consumers | [Dependencies](references/dependencies.md) |

For substantial research or revision, use [Swarm](../swarm/SKILL.md) when two or more independent questions could change the plan. Give each reader a read-only question, the same starting revision, its sources, and the decision it informs. Settle prerequisites before assigning dependent questions. The parent checks material findings against their sources, resolves disagreements against the acceptance criteria, and edits the plan and its children. If a reader cannot finish, check the missing evidence directly when possible and identify any decision that remains blocked.

For a revision, read the existing plan, affected subplans, and relevant evidence. Preserve completed results and their evidence. Record new obligations separately when acceptance changes. Link consequential requirements to their source or rationale. State the revised outcome and what changed. Account for each requirement in an outcome or a deferral with a reason and a reconsideration condition. For a research-only request, return the findings, sources, and open questions. Apply them to a plan when the user requests that planning work.

When a cycle is ready for file-level implementation planning, follow the [multi-phase plan playbook](../mode/playbooks/multi-phase-plan.md) for that cycle. For a chat-only draft, apply its acceptance criteria in chat. Run its file checker when the user requests a saved implementation plan. Verify cross-plan references and readiness across the linked documents separately.

For an explicit plan review, a contested decision, or a revision that changes release readiness across subplans, follow [independent plan review](references/review.md) on the assembled draft before reporting the result.

For planning requests, return the plan location or requested draft, material decisions, next ready work, and blockers. Report missing evidence or an unsaved edit explicitly.
