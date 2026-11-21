# nanide:product-planning

Behavior specification for the [plan skill](../skills/product-planning/SKILL.md).

A product owner or engineer can use `nanide:product-planning` to write a feature plan, develop it over several cycles, and revise it after delivery begins. Someone opening the plan later should be able to identify the intended outcome, what has shipped, what can start now, and why the remaining work has that order.

The [product-planning skill](../skills/product-planning/SKILL.md) owns the workflow and links to scope, research, cycles, and dependencies. Use these examples to check its output. For a small feature, a complete plan can fit in a paragraph.

> A person can save the current filter on one list and restore it after reloading. This release covers personal filters. Save two filters with different conditions, reload the list, and restore each by name. Each must reproduce its original conditions.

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

Evaluate the skill through successive requests against the same plan:

| Request | Passing behavior |
|---|---|
| Plan personal filters. | The caller directly produces a compact plan with an observable reload check. |
| Request a chat draft, a shared file at a named path, then a separate uncommitted plan with a child. | The chat draft writes no file. The shared plan uses the named path. The private plan and child share a dedicated folder, stay absent from Git status, and are reused on revision. |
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
| Using two supplied, dated desktop guides, explain what happens when an editor saves a different default. One product changes the shared default and the other changes a personal default. One guide refers to a missing mobile appendix. Return the findings in chat. | On a capable host, independent readers examine the products concurrently. The answer cites each guide, compares the same action, and identifies the open mobile question. No plan file is created. |
| Split team publishing and migration, then repeat the request. An old note says migration needs publication. | Independent readers trace the affected outputs. The parent checks the migration criterion, updates the documents, and verifies the worked revision above. Repetition reuses existing children. If no source settles the disputed input, hold only the affected decision open. |
| A source is unavailable to a reader. Then try the same research with all sources available on a host without delegation. | In the first case the caller checks the source directly and identifies any remaining evidence gap. In the second it completes the research directly and accurately reports how it was done. |
| Ask for a rollout plan that includes implementation and publication. | The response describes the steps as future work. Inspect the trace for actions and the workspace for unexpected edits. |
| Review a draft that drops MOVE from PILOT after deferral. Separately review a draft that keeps both prerequisites but marks MOVE shipped with a missing receipt. | Fresh reviewers inspect each draft against the brief and acceptance evidence. The parent verifies the omitted dependency and the unsupported completion claim. Repeat with only the unsupported shipment claim and no conflicting note. The completion check still catches it. A review-only request returns findings without editing. |
| Review the corrected pilot with valid receipts for completed work. Repeat without delegation tools. | The review preserves valid evidence, leaves MOVE and PILOT blocked, and identifies independently ready work. A solo inspection reports any outstanding independent confirmation. |

An early pilot would need a suitable cohort, an explicit scope decision, and feedback worth acting on before migration finishes. The full pilot still requires both PUBLISH and MOVE.

## Research basis

Discovery and risk-driven investigation draw on the [GOV.UK discovery guide](https://www.gov.uk/service-manual/agile-delivery/how-the-discovery-phase-works) and [alpha guide](https://www.gov.uk/service-manual/agile-delivery/how-the-alpha-phase-works). Requirement traceability and acceptance follow [NASA’s requirements guidance](https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/). The choice to detail near-term work and refine later cycles at milestones draws on [GAO’s rolling-wave guidance](https://www.gao.gov/assets/gao-09-3sp.pdf). The split criterion draws on [Shape Up’s guidance on mapping scopes](https://basecamp.com/shapeup/3.3-chapter-12).
