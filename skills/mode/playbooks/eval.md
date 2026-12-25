### Eval

**You own the experiment design. Plan, blind, run, synthesize.**

**Non-negotiables for blinding:**

- Remove experiment labels from the prompts, paths and files you create for candidates. Preserve ordinary project terms such as `test` in the original material.
- The candidate prompt looks like an organic user request. State the goal, not the meta.
- No chain-eliciting cues. Don't ask the candidate to list which skills, principles, or files they applied. Ask for design notes generally and grade chain-following from code shape, not self-report.
- Sanitize directory and slug names. Use project-shaped names a user might pick.
- Don't tell the candidate other candidates exist.
- The judge can know it's judging but sees outputs by sanitized label only, never by model name.

**Steps:**

1. **Define the decision.** Use direct checks for mechanical changes. For a behavioral change, record the variants, tasks, checks, exclusion rules and promotion threshold before running. Pair each variant with the unchanged baseline on the same tasks and models. Include an unrelated task when the change might trigger extra work. For a multi-part change, remove one part at a time to see which parts help.
2. **Prepare the tasks.** Write realistic prompts and deterministic checks first. Reserve a rubric of 3 to 6 criteria for judgments that checks cannot make. Keep both hidden. Pilot the baseline to catch tasks that always pass or always fail. If the design changes, freeze it again and restart the comparison.
3. **Run isolated trials.** Follow [Arena](../../arena/SKILL.md) Phase B with fresh contexts and separate sanitized directories. Keep inputs identical except for the variant. Use supported model settings from [Delegation](../references/delegation.md). Run at least two independent trials per task, model and variant when variation could change the decision. Treat differences within the observed noise as inconclusive.
4. **Check what each run saw.** Use tool results exposed in this run and authorized current chat reads scoped to this evaluation. Verify that agents read the intended instructions and had no access to other variants, history or outputs. Summaries cannot establish every read. Never infer a transcript filesystem path or scan unrelated chats. Mark missing evidence as unavailable. Report all assigned runs, including dropouts and leaks, before any subset that met the protocol.
5. **Grade observable behavior first.** Run the checks on the artifacts. Skip judging if the checks decide the outcome. Otherwise follow Arena Phase C for an independent judge, preferring another vendor when configured and available. Strip identifying details. Give the judge only labeled outputs and the rubric. For pairwise comparisons use the same scale in two fresh passes with reversed order. Count reversals as ties and check whether longer answers win regardless of content.
6. **Decide.** Read each output in full. Resolve disagreements against the checks and rubric. For prose or judgment calls, show blinded pairs to the user before revealing which variant produced each answer.

**Reply:** Report the variants, decision rule, checks, rubric if used, per-run results, spread, evidence gaps and any judge verdict. Recommend promotion, trimming, rejection or another trial based on the recorded threshold.
