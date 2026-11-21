# Revise dependencies

For a deferral or changed prerequisite, start with the affected deliverables and trace their consumers even in a single document. For a split, also choose the home of each outcome.

Keep one document while its sections are easy to read and revise together. Create a child when its outcome can be accepted, deferred, or revised independently and a separate document makes those decisions easier to follow. Keep shared constraints, release acceptance, cycle order, and links to children in the parent. Put detailed requirements and acceptance evidence in one authoritative home.

1. Inventory the affected deliverables, their inputs, downstream consumers, and parent release criteria. Include sibling and nested plans. Reuse existing children and identifiers on repeated requests.
2. Preserve each moved item's identifier, status, and evidence. Update references to its new home. When dividing an item, mark its old identifier as superseded and name its successors. Keep identifiers unique within the plan family.
3. For each successor, inherit only the inputs it consumes. Include already delivered inputs and link to their acceptance evidence. For every prior consumer, replace the old prerequisite with the specific successor outputs that consumer needs. Record direct dependencies on the consumer, including links across files. Derive parent summaries from those dependencies. If the required output is unclear, mark the consumer blocked and record the unresolved question.
4. Walk prerequisites between deliverables across the linked documents. Two plans can consume outputs from each other at different stages without forming a cycle. Check that each reference resolves to one producer, each prior requirement has a disposition, and active consumers follow their inputs. If a requested change creates a loop, report the exact chain and its impact. Look for a smaller output that could be accepted independently to break the loop. Record the conflict and hold affected work until the dependency is resolved. List independent work that can still start.
5. On a deferral or changed input, trace direct and indirect consumers through release acceptance. Recompute readiness using completed evidence. Retain the agreed release criteria unless the user changes scope. Reread the affected files together before reporting the new order.

Carry each consequential decision’s rationale and links to research findings with the requirement it informs. Keep shared research in one stable location. Update relative links from each affected child to the finding and verify the heading still supports the decision. List the adopted rule or required output among prerequisites. Put the research citation with its rationale.

Derive acceptance examples from the agreed meaning of the input. A publishing step that consumes a reviewer mapping must show that the resulting reviewers match the mapping. Who may publish is a separate policy decision.

For example, splitting team publishing from migration may leave both dependent on the same visibility decision. Publishing consumes permission to change the team default. Migration consumes the mapping from old owners to allowed audiences. A pilot that exercises both still needs both delivered outputs.
