---
name: how
user-invocable: false
description: "Use for \"how does X work\", code walkthroughs before changing something, and placement / ownership / layering questions (\"where should this live\", \"which package owns this\", \"is this the right layer\"). Explains subsystem architecture, runtime flow, onboarding mental models. Use why for motivation."
---

# How

Explore the codebase to answer "how does X work?" questions. Produce architectural explanations at the level of a senior engineer onboarding onto a subsystem, enough to build a working mental model, not so much that it reads like annotated source code.

Use `how explorer` for explorers and `how explainer` for explainers.

Follow [Delegation](../mode/references/delegation.md) for scoped briefs, ownership, concurrency, and missing-tool handling. All delegates are read-only.

## 1. Assess complexity

If the scope is ambiguous, state your interpretation and explore. The user can redirect.

- **Simple** (a single module, a small utility, a narrow question such as "how does function X work"): explore and explain directly using `references/explainer-prompt.md` without the explorer-findings section. Go to step 4.
- **Complex** (a subsystem spanning multiple files or services, a cross-cutting feature, a full architectural overview): go to step 2.

When in doubt, take the simple path.

## 2. Explore (complex only)

Decompose the question into 2 to 4 angles, each a distinct slice of the subsystem. Launch explorers within the available slots, each with `references/explorer-prompt.md` and its angle filled in.

## 3. Synthesize (complex only)

Synthesize the explorers’ findings with `references/explainer-prompt.md`. Delegate synthesis only when the findings exceed the current context budget or an independent explanation would resolve a concrete uncertainty.

## 4. Present

Own the final answer. Check the gathered evidence and summarize it for the user without changing supported findings or dropping relevant uncertainty.

## Output format

The explanation uses the sections defined in `references/explainer-prompt.md`, dropping any that do not apply: Overview, Key Concepts, How It Works, Where Things Live, Gotchas.
