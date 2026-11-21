---
name: product-planning
description: "Write, revise, or review a feature or product development plan. Use for small features, product comparisons, research and requirements, multi-cycle delivery, scope changes, and splitting work into linked subplans."
---

# Plan a feature or product

Use the plan the user names or the one established in the conversation. Check the project’s existing plans and documentation conventions. Ask which plan to edit if several match and the choice matters. Use [Execution state](../mode/references/execution-state.md#where-to-save-a-plan) to choose between a chat draft, a shared document, and a private plan folder. Planning covers research and edits to planning documents. Starting implementation, creating issues, publishing, or activating a Goal requires a separate request.

## Start at the scale of the decision

For one clear outcome, write a paragraph naming who benefits, what changes, the scope boundary, and how someone can demonstrate success. Mention a prerequisite only when it affects delivery. Add an identifier when another item needs to reference the outcome.

## Divide independent planning questions

Handle a compact request directly. For review alone, go straight to [independent plan review](references/review.md). For substantial research or revision, identify the questions whose answers could change the plan. When at least two can proceed from the evidence already available, use the partition workflow in [Swarm](../swarm/SKILL.md) to launch the readers together. If one answer determines the next question, settle it first. Resolve this skill through symlinks and give each delegate the resolved absolute path of the sibling [Mode skill](../mode/SKILL.md). Follow its [delegation rules](../mode/references/delegation.md) for the active host.

Give each reader a read-only assignment with one question, its sources, the same starting plan revision, and the decision it informs. For product comparisons, agree on the actor, starting state, action, and consequence before dividing products. For a split, assign distinct deliverables and their consumers. Readers return their finding, the supporting source, the affected decision, and any uncertainty. Only the parent edits the plan and its children.

Check material findings against their sources. Resolve disagreements from the consumer's acceptance criteria or record which decision is still open. If a reader drops out or cannot access its source, cover that question directly where possible. If delegation is unavailable, do the research directly and report the limitation. Return one answer in the requested format.

## Choose the reference for the request

Read the matching reference before performing that part of the task. Use the compact path above for a settled single outcome. Combine references when the request includes several decisions.

| When the request involves | Read |
|---|---|
| An uncertain problem, user need, first release, or substantially changed scope | [Scope](references/scope.md) |
| Comparing products, applying their findings, or revisiting a decision informed by a comparison | [Product research](references/product-research.md) |
| Expanding across cycles, sizing work, prioritizing outcomes, or revisiting delivery order | [Cycles](references/cycles.md) |
| Splitting subplans, changing inputs, deferring work, or tracing blocked consumers | [Dependencies](references/dependencies.md) |

For a revision, read the existing plan, affected subplans, and relevant evidence. Preserve completed results and their evidence. Record new obligations separately when acceptance changes. Link consequential requirements to their source or rationale. State the revised outcome and what changed. Account for each requirement in an outcome or a deferral with a reason and a reconsideration condition. For a research-only request, return the findings, sources, and open questions. Apply them to a plan when the user requests that planning work.

When a cycle is ready for file-level implementation planning, follow the [multi-phase plan playbook](../mode/playbooks/multi-phase-plan.md) for that cycle. Its checker covers one implementation plan. Verify cross-plan references and readiness across the linked documents separately.

For an explicit plan review, a contested decision, or a revision that changes release readiness across subplans, follow [independent plan review](references/review.md) on the assembled draft before reporting the result.

For planning requests, return the plan location or requested draft, material decisions, next ready work, and blockers. Report missing evidence or an unsaved edit explicitly.
