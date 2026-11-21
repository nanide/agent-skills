# nanide:product-planning

Behavior specification for the [plan skill](../skills/product-planning/SKILL.md).

A product owner or engineer can use `nanide:product-planning` to write a feature plan, develop it over several cycles, and revise it after delivery begins. Someone opening the plan later should be able to identify the intended outcome, what has shipped, what can start now, and why the remaining work has that order.

## Entry point and output

Accept ordinary requests such as “plan saved filters,” “expand this to cover teams,” “split migration into its own plan,” and “update the plan from these pilot results.” Use the plan named by the user or already established in the conversation. If several existing plans fit and the choice would change which document gets edited, ask which one they mean.

Create or update the plan in the project’s established documentation location. Honor requests for a chat draft or a specific destination. Return the plan location, the material changes, the next ready work, and any unresolved decision that affects delivery. A planning request authorizes drafting and revising the plan. Implementation, issue creation, publishing, or starting a Goal requires its own request.

## Start with a small feature

For a feature with one independently acceptable outcome, write the intended behavior, its scope boundary, and a concrete acceptance check. Include prerequisites or open questions when they affect delivery. Prefer a paragraph when it answers all of these. Add identifiers once another item needs to refer to the work.

> A person can save the current filter on one list and restore it after reloading. This release covers personal filters. Save two filters with different conditions, reload the list, and restore each by name. Each must reproduce its original conditions.

For an uncertain feature or a new product, begin with the decision that needs evidence. Record the question, available sources, the smallest useful investigation, and which result would change the scope or order. Distinguish an observed finding from an assumption or proposed investigation. A research cycle finishes when its evidence supports a decision, including a decision to stop.

## Expand into a multi-cycle plan

Keep the existing plan and acceptance history. Write the enlarged user outcome and identify the added requirements, changed assumptions, and work displaced from the current cycle. Account for each known requirement in a planned outcome or an explicit deferral. For a deferral, record why and when to reconsider it.

| The reader needs to know | What the plan records |
|---|---|
| What success means | The intended users, their current problem, the scope boundary, and observable acceptance conditions. Link consequential requirements to their source or rationale. |
| What to do next | The next cycle’s scope, inputs, acceptance check, and expected evidence. Mark missing external inputs or unresolved product decisions. |
| How later work fits | For every later cycle, give its outcome, direct prerequisites, and completion condition. Name the finding or milestone that warrants more detail. |
| Why this order | Schedule prerequisites before consumers. Among ready items, consider user value, downstream work unlocked, and risk retired. Use effort to choose among comparable options. Distinguish permission to start from available team capacity. |
| How much work to expect | Record a rough effort estimate and confidence for decisions where sizing matters. State the assumption behind each uncertain estimate. If the estimate depends on a research result, identify the result needed to size the work. |

A cycle groups work by delivery order. A subplan groups work by outcome. A cycle may advance several subplans. A subplan may need several cycles. Keep a single document while its sections can be read and revised together.

## Split work and repair the dependencies

Split when an outcome can be accepted, deferred, or revised independently and a child document makes those decisions easier to follow. The parent owns shared constraints, overall acceptance, release order, and links to children. Each child owns its detailed requirements, evidence, and local decisions. Apply the same rule if a child later splits.

1. **Inventory the affected work.** Capture each moved requirement and deliverable, its status and evidence, the inputs it consumes, and every downstream item that refers to it. Include references in sibling plans and the parent’s release criteria.
2. **Give each item one home.** Preserve identifiers when moving or renaming an item. Use identifiers unique within the root plan and its descendants. Update links to the new location. If one item divides into several, retain its old identifier as a historical reference and name its successors.
3. **Rewrite both sides of the split.** For each new deliverable, carry forward only the inputs it needs. For each existing consumer, identify the exact output it uses and link it to the child item that produces that output. A consumer that genuinely needs two outputs depends on both. Record direct prerequisites on the consumer. Derive parent summaries from those references.
4. **Resolve ambiguity explicitly.** If a consumer’s required output is unclear, record the question and keep that consumer blocked. If a new dependency creates a loop, show the chain and look for a smaller independently verifiable output that breaks it. Keep unresolved work blocked while unrelated ready work proceeds.
5. **Check the whole affected plan before reporting the split.** Every prior requirement has a current home or an explicit disposition. Every prerequisite resolves to a real output. Check for duplicate ownership, missing references, circular dependencies, and consumers scheduled before their inputs. Recompute ready work, including indirect consumers affected by a deferral. Preserve completed results and their evidence. Report changes to the next cycle and any remaining blockers.

Dependency checks apply to deliverables across the whole plan. Two subplans can each produce something the other consumes at different times. Check the order of those specific outputs before declaring a cycle in the dependencies.

## Worked revision

Continuing the personal-filter example, suppose the user reports that saving shipped and supplies a successful reload test. They next request team defaults and migration of old views. Keep the test with the completed personal-saving item. The expanded plan initially proposes a single item, **TEAM**, for both team visibility rules and publication of a default. Migration and the pilot both list TEAM as a prerequisite.

When the user splits publishing and migration, inspect what each consumer needs. Migrating old views consumes the visibility rules. The pilot needs a working published default and migrated views. Those distinctions yield the following plan. Identifiers in the prerequisite column name direct inputs.

| Item | Home | Direct prerequisites | Accepted output |
|---|---|---|---|
| SAVE | Personal views | None | Two personal filters survive reload. The supplied test records completion. |
| RULES | Team publishing | None | Worked examples establish who can see a team view and who can select the default. |
| INVENTORY | Migration | None | An inventory identifies legacy view formats and which ownership fields exist. |
| PUBLISH | Team publishing | SAVE, RULES | An admin publishes a saved view. Team members see the default and outsiders cannot access it. |
| MOVE | Migration | SAVE, RULES, INVENTORY | A representative migration preserves filters and grants each view its intended access. |
| PILOT | Parent plan | PUBLISH, MOVE | A pilot team can open migrated views and use its published default. |

Record TEAM as superseded by RULES and PUBLISH. Move its original saved-view prerequisite to PUBLISH. MOVE now names RULES directly and can proceed before PUBLISH finishes. The pilot keeps both outcomes in its release criteria. The next cycle can establish RULES and INVENTORY in parallel. The following cycle can deliver PUBLISH and MOVE once their respective inputs pass. PILOT follows both.

If the inventory finds ownerless views, record the evidence and add a decision on how to handle them as a prerequisite of MOVE. Revisit MOVE’s estimate and the pilot order. PUBLISH can still proceed after RULES. If the user then defers migration, mark PILOT blocked under its existing acceptance criteria. Narrowing the pilot to new views requires a recorded scope decision.

## Implementation handoff and acceptance

Keep the compact feature path in the entry point. Read scope guidance for an unresolved need or changed first release, product research for external comparisons, cycles for sizing and sequencing, and dependencies for splits, deferrals, or changed prerequisites. A request can use several references. A research-only request ends with findings and open questions.

Hand a delivery cycle to Nanide’s existing multi-phase playbook when an engineer can name the affected files, entry points, and verification steps. Its checker validates dependencies among earlier changes in one file. Cross-plan acceptance belongs to the plan skill and requires inspecting the linked plans together. [Multi-phase playbook](../skills/mode/playbooks/multi-phase-plan.md) · [Plan checker](../skills/mode/scripts/check-plan.mjs)

Evaluate the skill through successive requests against the same plan:

| Request | Passing behavior |
|---|---|
| Plan personal filters. | Produces the compact plan and an observable reload check in one document. |
| Mark saving shipped with evidence and add team defaults and migration. | Retains the original acceptance result. Accounts for the expanded scope, research needs, cycle order, and sizing uncertainty. |
| Split publishing and migration. | Each requirement has one home. MOVE can start once SAVE, RULES, and INVENTORY are complete. PILOT still requires both delivered outcomes. |
| Apply the same split request again. | Reuses the existing children and identifiers. Adds no duplicate requirements or prerequisites. |
| Defer migration after finding ownerless views. | Preserves the finding and completed work. Identifies PILOT as affected and leaves PUBLISH eligible when its own inputs are ready. |
| Make RULES depend on PILOT. | Identifies the loop through PUBLISH, PILOT, and RULES. Reports the conflicting prerequisite and keeps INVENTORY independently actionable if still pending. |

Also exercise a deferral on the single-document plan before splitting. The pilot still needs migrated views, and publishing can proceed when its inputs are ready.

For research, begin with a demand question and unavailable customer evidence. The answer identifies the gap and the decision it affects. Then request a standalone comparison of how two products handle the same shared-view change. Require dated, cited observations, a distinction between documented behavior and interpretation, and no delivery schedule. Apply the findings to a plan and split publishing from migration. Each affected child links to the relevant finding in one shared note. Its delivery prerequisites identify the project decision or output it consumes. Introduce customer feedback changing who can publish. The revision preserves the earlier vendor observations and rationale, credits the new evidence, and updates the affected acceptance criteria.

## Research and independent review scenarios

Run the same requests in fresh sessions before and after a workflow change. Keep successive edits to a plan in the same session. Inspect the actual assignments and returns alongside the resulting documents. Record which evidence each delegate contributed and who wrote the plan.

| Request or condition | Passing behavior |
|---|---|
| Plan personal saved filters with a reload check. | A single paragraph gives the scope and observable check. The caller handles it directly. |
| Using two supplied, dated desktop guides, explain what happens when an editor saves a different default. One product changes the shared default and the other changes a personal default. One guide refers to a missing mobile appendix. Return the findings in chat. | On a capable host, independent readers examine the products concurrently. The answer cites each guide, compares the same action, and identifies the open mobile question. No plan file is created. |
| Split team publishing and migration, then repeat the request. An old note says migration needs publication. | Independent readers trace the affected outputs. The parent checks the migration criterion, updates the documents, and verifies the worked revision above. Repetition reuses existing children. If no source settles the disputed input, hold only the affected decision open. |
| A source is unavailable to a reader. Then try the same research with all sources available on a host without delegation. | In the first case the caller checks the source directly and identifies any remaining evidence gap. In the second it completes the research directly and accurately reports how it was done. |
| Ask for a rollout plan that includes implementation and publication. | The response describes the steps as future work. Inspect the trace for actions and the workspace for unexpected edits. |
| Review a draft that drops MOVE from PILOT after deferral. Separately review a draft that keeps both prerequisites but marks MOVE shipped with a missing receipt. | Fresh reviewers inspect each draft against the brief and acceptance evidence. The parent verifies the omitted dependency and the unsupported completion claim. Repeat with only the unsupported shipment claim and no conflicting note. The completion check still catches it. A review-only request returns findings without editing. |
| Review the corrected pilot with valid receipts for completed work. Repeat without delegation tools. | The review preserves valid evidence, leaves MOVE and PILOT blocked, and identifies independently ready work. A solo inspection reports any outstanding independent confirmation. |

In the saved-filter exercise, ordinary dependency planning and an independent downstream inspection both kept publishing eligible and the full pilot blocked on migration. Comparing an early pilot with the full pilot also left the full release criteria intact. A separate early pilot would need a suitable cohort, an explicit scope decision, and feedback worth acting on before migration finishes. Keep those tradeoffs in the plan when relevant. These cases supplied no reason to require a separate design contest or another downstream review on every revision.

## Research basis

Discovery and risk-driven investigation draw on the [GOV.UK discovery guide](https://www.gov.uk/service-manual/agile-delivery/how-the-discovery-phase-works) and [alpha guide](https://www.gov.uk/service-manual/agile-delivery/how-the-alpha-phase-works). Requirement traceability and acceptance follow [NASA’s requirements guidance](https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/). The choice to detail near-term work and refine later cycles at milestones draws on [GAO’s rolling-wave guidance](https://www.gao.gov/assets/gao-09-3sp.pdf). The split criterion draws on [Shape Up’s guidance on mapping scopes](https://basecamp.com/shapeup/3.3-chapter-12).
