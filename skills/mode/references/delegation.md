# Delegation

Read the [provider adapter](../../../providers/README.md) for the current host only. It owns configuration paths, native tool mappings, and model override syntax. Resolve this collection through symlinks before reading its configuration. A local configuration replaces the defaults. Reject invalid local configuration rather than silently falling back.

Resolve a named role from `roles`, then `default_model`, then `inherit-parent`. Missing configuration, `inherit-parent`, and `auto` mean inherit without an override. A configured panel list sets the reviewer count. Otherwise use `panel_size`, default two. Validate explicit model and reasoning choices against the live tool schema. Report an unavailable choice and inherit unless the user requires that exact model. Never invent model IDs or substitute families. Report actual models when the host exposes them, and distinguish independent same-model review from model diversity.

Use supported delegation tools within the host's concurrency and depth limits. Do not create user-visible chats as substitutes for subagents.

## Route a lookup

If the question belongs to another agent’s existing assignment, ask that owner. Read a known location directly for a small answer. When one bounded read-only question requires following clues across sources and a cited answer will unblock a decision, use [lookup](../../lookup/SKILL.md). Use [how](../../how/SKILL.md) for an architectural walkthrough.

If nesting is unavailable, the main chat can dispatch on a row owner's behalf. With all slots busy, queue a separable lookup or let the responsible row owner perform a bounded search within its assignment. When the host prohibits or lacks delegation, report the limitation and perform the authorized lookup directly. Follow the active Goal's queue rules for implementation rows.

## Write the assignment brief

Give each delegate the objective, scope and ownership, allowed actions and operator constraints, relevant evidence paths, and completion check. Include the absolute path to the resolved mode skill and any required references. For nested assignments, narrow ownership to the child's slice and carry forward the applicable constraints and acceptance checks. A draft request remains a draft at every level. Route decisions outside the delegate's authority back to the parent.

Keep source and external state read-only in review briefs. Name any isolated temporary repro files or generated outputs the reviewer may write. Give writers exclusive files or isolated worktrees. Tell them they share the codebase and must preserve others' changes.

Judge the result against the assignment and required repository checks. Add a diagnostic when it helps establish a result. A new sign-off requires an applicable instruction. Before attributing a failing check to the change, run the same check on the base under comparable conditions. Report a reproduced baseline failure separately, including its effect on the requested proof. If comparison or required evidence is unavailable, report the gap to the parent.

## Choose whether to resume a delegate

Before sending more work to an existing agent, use its last brief or receipt to name the artifact, the original completion check that remains open or needs correction, and the specific evidence or unfinished work its history supplies. Include that reason in the follow-up. A defect in a completed artifact can reopen its check.

- Resume the owner to finish, correct, or retry that check when its history helps. Otherwise, give a fresh agent the brief after confirming any required handoff. For a status inquiry, inspect the agent and its process.
- Start a fresh agent for a new deliverable, even when it uses the previous result, touches the same subsystem, or fits an idle agent's role. If capacity is full, queue the independent item or perform it directly when authorized. Keep required independent judgments pending until a fresh reviewer is available.
- For an independent judgment, start a fresh reviewer with the criteria and primary evidence. Withhold earlier verdicts until the reviewer records its assessment.

Start fresh agents without inherited conversation history when the host supports it. If the host includes history or leaves inheritance unclear, report what the host exposes. If an earlier verdict may be visible, keep the independent assessment pending until a reviewer can receive it blind.

On pickup, inspect the agent and its process without restarting either. Keep a running process or unfinished write with its owner through completion or a confirmed handoff. Before transferring work, confirm the previous writer has stopped writing and follow [Execution state](execution-state.md#processes-and-prs) to verify process status. Give the successor a consolidated brief with corrections, verified progress, remaining work, and the owner and identifier of each active process or writable path.

If delegation is unavailable, report the limitation and perform authorized work directly. Do not claim independent review or model diversity. When independent review is a required acceptance gate, keep that gate unmet and report it. The parent reviews the actual artifacts and owns the final result.
