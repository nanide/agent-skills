# Plan delivery cycles

Group work into cycles that end with a demonstrable behavior or a research decision. For each cycle give the outcome, direct prerequisites, acceptance condition, and why it belongs there. Detail the next cycle’s inputs, scope boundary, and expected evidence. For later cycles, name the finding or milestone that will justify refining them.

Schedule required inputs before their consumers. Among ready items, weigh user value, downstream work unlocked, and uncertainty resolved. Use effort to choose between otherwise comparable items. On expansion, record the rough effort, confidence, and main sizing assumption for new work that affects cycle scope or order. If sizing is premature, name the finding needed to estimate it. Identify independent work and distinguish readiness from team capacity. Show what the revision displaced and how it changes the next cycle.

A cycle can advance several subplans. One subplan can span several cycles. Keep cycle order in the parent so an engineer can see which deliverables are ready together.

For a multi-phase product pitch, use the roadmap to summarize what each phase introduces, why it ships then, and any later outcome that needs it. For phases that can ship independently, check each against the shared release criteria with the other phases still unavailable. When the user requires phases to ship in sequence, state that release rule once. Name a handoff when the next phase relies on specific shipped behavior. A groundwork phase earns its place when a named consumer needs its demonstrable output.

## Write a phase pitch

Check which existing entry points and actions gain, lose, or change behavior. Describe routes separately when their outcomes differ. Include an unchanged step only when someone needs it to perform or verify the changed action.

Open with the problem and the phase outcome. For research, name the evidence to collect and the decision it will settle. For groundwork, name the output and the next workflow that needs it. For a change users will experience, say who benefits and what they can do when it ships. If users lose or must change an existing way of working, put **Breaking changes** immediately after the goal. Describe today's behavior first, then the new behavior and who gets it when.

When the phase changes a user workflow, use the product's name for the main action as a heading. Walk through the shortest path that demonstrates that change, with one action per step. When another workflow uses the result, say what triggers it, who receives or uses what, and what they can observe. Keep the requirements, rationale, and acceptance in the phase that delivers them. Link shared research and leave engineering tasks for implementation planning.

Put a short exception beside its step. Group distinct exceptions under **Edge cases** when they would interrupt the main path. Give the condition and visible result. Include retry limits only when specified and examples only when they distinguish outcomes. For a migration, start with what happens to existing items. Give the actual triggers, when the requested action completes, and what the user sees if migration fails, as established by the plan. Explain legacy behavior while users can still encounter it. Include rollout conditions that affect who gets the behavior or when delivery can advance.

Derive each release check from a behavior the phase affects or an explicit requirement to preserve an existing behavior. “All three routes still work” describes the current product. Omit those routes from release acceptance unless the phase changes something they rely on or a requirement calls for their preservation. “All three routes must still work after migration” supplies that requirement. For an affected workflow, demonstrate the consequence of the change. For a required compatibility check, verify the promised behavior.

Check prior decisions and available evidence before raising a phase question. Make choices the user has delegated. When acceptance or release still requires explicit input, add **Open questions** to the owning phase or its section in a shared plan. Ask the question in plain language. Name who can decide when known and what their answer blocks. Link affected phases to the question and continue independent work. Omit the section when no decision needs input.

When a pitch needs separate phase documents, use one file per phase by default. Keep requested rollout companions together with their phase. On consolidation, fold side notes into their owning phase, retain unique requirements and evidence links, and flatten folders left with a single phase file when the request includes simplifying the layout. Preserve established paths used by other documents or update their incoming links as part of the move.
