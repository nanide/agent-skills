---
name: no-prose
user-invocable: false
description: "Audit agent instructions for redundant text, replace enforceable rules with checks, and use blinded comparisons to identify prose that can safely be removed."
---

# Audit agent instructions

Use this helper when the user wants to simplify existing agent instructions. For a review of completed work against instructions, use [Audit](../audit/SKILL.md). For recurring agent mistakes, use [Correct](../correct/SKILL.md).

## Inventory the claims

Inspect the named paths, or the repository for an unscoped audit. Include agent instruction files, skills, path rules and the parts of specs that direct agents. Record file sizes and the total for multi-file changes. For each claim, cite the source and classify it as a restatement, a rule a check could enforce, or a judgment call.

**An audit or plan ends with findings.** Report the evidence, proposed checks and gaps. Do not edit files or launch experiments. For an implementation request, change only authorized paths. Keep any claim whose replacement requires changes outside that scope.

## Verify enforcement

For mechanical replacements, follow [Encode lessons in structure](../principle-encode-lessons-in-structure/SKILL.md). Leave judgment calls unchanged until the comparison. Trace restatements to the actual code or checks. For enforceable rules, prefer a type, lint or test that points to the fix. Show that the check rejects a real violation and accepts a valid case in the applicable workflow before removing duplicate guidance. Preserve any rationale or exception the check cannot express.

Keep authorization, security, runtime and operational safeguards unless a verified replacement enforces the entire rule wherever it applies and the user authorized its removal. Never remove a safeguard based on an experiment. Stop if no other prose remains to assess.

## Test the remaining guidance

Follow the [Eval playbook](../mode/playbooks/eval.md). Before running, map each proposed cut to the distinct workflows it affects. Include ordinary work, a case designed to expose the failure the rule prevents, and an unrelated task. Define acceptable differences and hard failure checks up front.

Compare full instructions, domain guidance only, and minimal root instructions in isolated copies. Vary only the text under study. Keep mandatory safeguards in every copy. Run at least three independent trials per task and condition. Use the broad comparison to find candidates for removal. Confirm each cut separately against the full version with only that claim omitted.

Remove a claim only when every affected workflow is covered, the targeted comparison meets the preset threshold, and no required check regresses. Keep the claim if trials disagree about safety, isolation or adherence cannot be verified, or results are inconclusive. An unopened file alone proves nothing.

Before applying several cuts together, repeat the behavioral comparison on the combined version. Keep the affected guidance if the combined result fails or remains uncertain.

Report what changed and what stayed, with evidence for each decision. Include sizes before and after for multi-file edits, medians and spread by condition, check outcomes, unread instructions and any gaps in the run evidence. Rerun the relevant checks on the combined changes.
