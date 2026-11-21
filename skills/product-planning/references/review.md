# Review a plan against its evidence

Use [Interrogate](../../interrogate/SKILL.md) for a named-file or design review. Supply the user’s request, the exact draft (including a chat draft), affected children, sources, and prior acceptance results. Ask reviewers to examine the following.

- Trace requirements to an owned outcome or a reasoned deferral. Check the acceptance criteria against the agreed release scope.
- Trace each proposed change back to an outcome, necessary prerequisite or project constraint. Flag unsupported additions. Compare the authoritative scope with its consumers for conflicting terms, roles, data states and failure behavior. Cite the locations, consequence and smallest correction for each material finding.
- Try to satisfy the acceptance example with an implementation that violates the requirement. If it can pass, supply contrasting inputs and expected observations that distinguish the two behaviors. For the next ready cycle, identify any product decision an implementer would have to guess after reading the plan and project evidence.
- For each completion claim, open the cited artifact or receipt. Match its revision and observed result to the claimed outcome. Record missing evidence against that claim.
- Follow changed inputs through direct consumers to release acceptance. Check blocked and ready work, including independent items whose prerequisites still hold.

For review alone, return the findings in chat. For an authorized revision, correct the plan and recheck affected decisions against the final text. Report any outstanding independent assessment.
