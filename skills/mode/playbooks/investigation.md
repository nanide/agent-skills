### Investigation

**You own the answer. Plan, route, write.**

Investigation requests are read-only. They produce a cited explanation or a recommendation, not a code change.

1. Choose the helper for the requested answer. For overhead in prior tasks, follow [Investigate workflow overhead](#investigate-workflow-overhead) below. Use [teach](../../teach/SKILL.md) for a lesson paced to the reader, [blast-radius](../../blast-radius/SKILL.md) when asked what a change could break downstream, [why](../../why/SKILL.md) for motivation or history, and [how](../../how/SKILL.md) for mechanics, ownership, or a code walkthrough. Keep downstream checks within the investigation’s read-only scope and report any unverified assumption.
2. Throughput checkpoint stays one line: `throughput checkpoint: n/a, read-only investigation`.
3. Return the selected helper’s answer with its evidence. For a choice between alternatives, give a recommendation with the tradeoffs.
4. Apply the [unslop](../../unslop/SKILL.md) skill to the reply.

No PR, no babysit, no `architect` unless the investigation precedes a code change. If it does, hand back to the user and re-route to Bug fix or Feature.

**Reply:** the investigation output. For "are we sure?" answers, include your real judgment with reasons. Push back if the premise is wrong (see Autonomy).

#### Investigate workflow overhead

Use [Recall](../../recall/SKILL.md) to select chats within the requested projects, topic and time window. For each suspected extra step or repeated record:

1. Cite the turn and tool call, file contents, or diff showing what the agent did. Label summary-only claims as reported and leave their execution unverified.
2. Identify the instruction in force at the time when recoverable. Compare it with today's rule. Distinguish a required step from an agent's choice. If the old rule is unavailable, label attribution uncertain.
3. Identify the decision, evidence or recovery step that the work supported. Check what a repeated review found and whether its input changed. Mark superseded problems as already addressed when the current rule covers them.
4. Recommend the smallest change that would remove observed duplication while retaining useful proof. Name a replay that would distinguish improvement from lost coverage. Report missing timing or token data when relevant.

Return findings in chat. A request to investigate authorizes read-only analysis. Use [Reflect](../../reflect/SKILL.md) for a requested single-run retrospective and [Correct](../../correct/SKILL.md) for separately authorized remediation of recurring mistakes.
