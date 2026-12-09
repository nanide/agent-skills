---
name: arena
user-invocable: false
description: "Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. Use for arena, 'arena this', 'throw it in the arena', or when one attempt at a non-trivial artifact would lock in the wrong shape."
---

# Arena

Follow [Progress display](../mode/references/execution-state.md#progress-display) to list Frame, Fan out, Cross-judge, Pick, Graft, and Verify before launching anything.

## Phase A: Frame

Every candidate gets the same prompt, so the prompt is the contract.

1. State the artifact each candidate is producing.
2. Derive the rubric, 3-6 concrete gradeable criteria for what success looks like on *this* task. It is the picker's tool in Phase D. Candidates only see the task.
3. Pick runners from `roles["arena runners"]` in the effective configuration. Use the list's length when configured. Otherwise use `panel_size` (default two).
4. Give each candidate an isolated output location. Use a git worktree when possible and follow the [worktree lifecycle](../mode/references/execution-state.md#worktrees). Otherwise create one unique arena directory in the host's temporary directory and a separate `candidate-<n>/` inside it for each candidate. Pass absolute paths in the briefs.

## Phase B: Fan out

Follow [Delegation](../mode/references/delegation.md) for scoped briefs, ownership, concurrency, and missing-tool handling. Each candidate gets the task, shared grounding path, its own output path, and instructions to produce the artifact and a short rationale naming the alternatives considered and rejected.

If a candidate produces no output, proceed with N-1 and note the dropout.

## Phase C: Cross-judge

After all Phase B candidates complete, resolve `arena cross-judge pool` from the configuration. Choose one entry if it is a list, preferring an available model different from the parent when configured. Otherwise inherit the parent. Spawn one independent read-only judge. It sees the rubric and the candidates by path label, scores each criterion, and recommends a base with rationale. It runs in parallel with your reading in Phase D. Don't spawn it while candidates are still writing.

## Phase D: Pick a base

Read every candidate end to end before picking. Score each against the rubric criterion by criterion, not on holistic feel, and compare with the cross-judge. Agreement on the base confirms the pick. Disagreement means one of you is biased or the rubric was ambiguous. Read both rationales before deciding.

Pick the base a future maintainer can extend most easily without breaking invariants. When two feel tied, prefer the cleaner boundary or smaller API, per the Laziness Protocol.

## Phase E: Graft

Walk each losing candidate once more for what is worth porting into the base, usually one or two things per candidate, not most of it. Fold each graft in by hand, per the **principle-redesign-from-first-principles** principle skill, so the result stays coherent under one mental model. Don't paste mechanically.

If the candidates converge on one shape, that is strong agreement. Note it and ship the consensus shape. No graft is needed. If they wildly diverge, Phase A was under-specified. Reframe and re-run rather than averaging the divergence.

## Phase F: Verify

Verify the synthesized artifact like any other output, per the **principle-prove-it-works** principle skill. If verification finds a problem the arena missed, either Phase A was wrong (re-frame and re-run) or a candidate caught it and you missed the graft (go back to Phase E). Don't paper over it.

Preserve the synthesized artifact and required evidence before cleaning up task-owned temporary candidate directories.

## Outputs

One synthesized artifact, with a short synthesis note alongside naming the base and why, the cross-judge's verdict, each graft with its source candidate, what was rejected and why, any convergence or dropouts, and the verification result.
