---
name: plan
description: "Write or revise a feature or product development plan. Use for small features, research and requirements, multi-cycle delivery, scope changes, and splitting work into linked subplans."
---

# Plan a feature or product

Use the plan the user names or the one established in the conversation. Check the project’s existing plans and documentation conventions. Ask which plan to edit if several match and the choice matters. Honor a requested destination or chat draft. Planning covers research and edits to planning documents. Starting implementation, creating issues, publishing, or activating a Goal requires a separate request.

## Start at the scale of the decision

For one clear outcome, write a paragraph naming who benefits, what changes, the scope boundary, and how someone can demonstrate success. Mention a prerequisite only when it affects delivery. Add an identifier when another item needs to reference the outcome.

For a new product or uncertain feature, establish the current problem and collect evidence from the project and relevant sources. Connect each research question to a decision. Describe the smallest investigation that can settle it and the result that would change the plan. Distinguish findings from assumptions and proposed work. If evidence is unavailable, record what is missing and continue with independent decisions.

## Expand or revise a plan

Read the current plan, its linked subplans, and relevant delivery evidence before editing. State the revised outcome and what prompted the change. Preserve completed acceptance results with their evidence. If the new scope changes what success means, add the new obligation explicitly. Link consequential requirements to their source or rationale. Account for every known requirement in an outcome or a deferral with a reason and a condition for reconsideration.

Group work into cycles that end with a demonstrable behavior or a research decision. For each cycle give the outcome, direct prerequisites, acceptance condition, and why it belongs there. Detail the next cycle’s inputs, scope boundary, and expected evidence. For later cycles, name the finding or milestone that will justify refining them.

Schedule required inputs before their consumers. Among ready items, weigh user value, downstream work unlocked, and uncertainty resolved. Use effort to choose between otherwise comparable items. On expansion, record the rough effort, confidence, and main sizing assumption for new work that affects cycle scope or order. If sizing is premature, name the finding needed to estimate it. Identify independent work and distinguish readiness from team capacity. Show what the revision displaced and how it changes the next cycle.

## Split by outcome

Keep one document while its sections are easy to read and revise together. Create a child when its outcome can be accepted, deferred, or revised independently and a separate document makes those decisions easier to follow. Keep shared constraints, release acceptance, cycle order, and links to children in the parent. Put detailed requirements and acceptance evidence in one authoritative home. One cycle can advance several children and one child can span several cycles.

1. Inventory the affected deliverables, their inputs, downstream consumers, and parent release criteria. Include sibling and nested plans. Reuse existing children and identifiers on repeated requests.
2. Preserve each moved item's identifier, status, and evidence. Update references to its new home. When dividing an item, mark its old identifier as superseded and name its successors. Keep identifiers unique within the plan family.
3. For each successor, inherit only the inputs it consumes. Include already delivered inputs and link to their acceptance evidence. For every prior consumer, replace the old prerequisite with the specific successor outputs that consumer needs. Record direct dependencies on the consumer, including links across files. Derive parent summaries from those dependencies. If the required output is unclear, mark the consumer blocked and record the unresolved question.
4. Walk prerequisites across the linked documents. Check that each reference resolves to one producer, each prior requirement has a disposition, and active consumers follow their inputs. If a requested change creates a loop, report the exact chain and its impact. Look for a smaller output that could be accepted independently to break the loop. Record the conflict and hold affected work until the dependency is resolved. List independent work that can still start.
5. On a deferral or changed input, trace direct and indirect consumers through release acceptance. Recompute readiness using completed evidence. Retain the agreed release criteria unless the user changes scope. Reread the affected files together before reporting the new order.

When a cycle is ready for file-level implementation planning, follow the [multi-phase plan playbook](../mode/playbooks/multi-phase-plan.md) for that cycle. Its checker covers one implementation plan. Verify cross-plan references and readiness across the linked documents separately.

Return the plan location or requested draft, material decisions, next ready work, and blockers. Report missing evidence or an unsaved edit explicitly.
