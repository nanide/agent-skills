---
name: help
description: "Explain Nanide skills and help choose a workflow. Use only for an explicit request for Nanide help or a workflow question in a task that already uses Nanide."
---


# Nanide skills help

For a help request, explain the workflow and how to invoke it. Use the [selector guide](../../README.md#use-the-skills) if the user needs a client-specific selector. Suggest [Mode](../mode/SKILL.md) with the desired outcome or helper name for ordinary engineering work.

Use [Goal](../goal/SKILL.md) when the user explicitly wants durable acceptance tracking, including partway through an existing task. Use [Audit](../audit/SKILL.md) for completed work and [Setup](../setup/SKILL.md) for role configuration. Help explains the choices. A correction, progress question, or explicit pause can go in the current chat.

## Choose by outcome

Match the requested result to its owner. Open that owner's instructions when you need procedure details or the user has requested the action. Resolve links from this skill's real directory. For an action, follow the owner's procedure within the user's scope. Read [Delegation](../mode/references/delegation.md) only when that procedure calls for delegates.

| Requested result | Owner |
|---|---|
| Explain how code works, trace why a decision was made, or teach someone a subsystem | [How](../how/SKILL.md) for mechanics, [Why](../why/SKILL.md) for history, [Teach](../teach/SKILL.md) for a learner's explanation. |
| Summarize changes and pending decisions in this chat, recover context on a topic across chats, or resume one prior run | [Ketchup](../ketchup/SKILL.md) for this chat, [Recall](../recall/SKILL.md) for scoped cross-chat research, [Session pickup](../mode/playbooks/session-pickup.md) to continue a handoff. |
| Restate the last answer plainly, play back the user's intent, or rewrite a prompt for another agent | [Bro](../bro/SKILL.md), [In your own words](../in-your-own-words/SKILL.md), or [Sharpen](../sharpen/SKILL.md), respectively. |
| Find the technical terms for a problem and rewrite its description | [Reframe](../reframe/SKILL.md) distinguishes plausible interpretations and checks how practitioners use each term. |
| Show what a change could break downstream or independently challenge a diff | [Blast radius](../blast-radius/SKILL.md) for downstream risk. [Interrogate](../interrogate/SKILL.md) for independent review. For PR operations, use [Mode’s PR routes](../mode/SKILL.md#work-on-a-pr). |
| Settle a consequential design, compare competing implementations, or divide checks among workers | [Architect](../architect/SKILL.md) for design, [Arena](../arena/SKILL.md) for competing candidates, [Swarm](../swarm/SKILL.md) for partitioned work. |
| Investigate repeated steps, duplicate records or excessive context in past tasks | [Investigation](../mode/playbooks/investigation.md#investigate-workflow-overhead) traces each finding to the work and the applicable rule. |
| Establish whether a performance measurement supports a claim | [Benchmark checklist](../benchmark-checklist/SKILL.md). |
| Create a reusable way to drive the app, or update a stale feature map | [Create an app verifier](../create-verification-skill/SKILL.md) or [maintain the existing verifier](../maintain-verification-skill/SKILL.md). For a request to verify one change, use the existing project checks. |
| Prove an invariant and create a repeatable formal check, or reconcile a model with changed code | [Create a formal verifier](../create-formal-verification-skill/SKILL.md) or [maintain the formal verifier](../maintain-formal-verification-skill/SKILL.md). For a TLA+ counterexample path or a diagram of a Lean 4 theorem and its trust assumptions, use [Statechart](../statechart/SKILL.md). |
| Audit completed work against applicable instructions | [Audit](../audit/SKILL.md) under the task's existing authorization. |
| Simplify agent instructions and identify rules that checks can enforce | [No prose](../no-prose/SKILL.md) audits existing guidance. Ask explicitly for edits to apply changes. |
| Prevent a repeated class of agent mistakes, learn from one run, or capture personal working preferences | [Correct](../correct/SKILL.md) for repeated mistakes, [Reflect](../reflect/SKILL.md) for a requested retrospective, [Automate me](../automate-me/SKILL.md) for a personal skill. |
| Build a dashboard for a configured bot service | [Make bot UI](../make-bot-ui/SKILL.md). |
| Start or continue a durable Goal, or change the collection's model roles | Use [Goal](../goal/SKILL.md) for an explicit Goal request. Use [Setup](../setup/SKILL.md) for a role change. To explain current settings, read the effective configuration. |

For other engineering tasks, consult [Mode’s playbooks](../mode/SKILL.md#playbooks). Use the [prompt recipes](references/recipes.md) for examples.

Give at most one relevant example prompt and link the actual installed file. For update questions, follow the [plugin guide](../../docs/plugins.md#configure-and-update).
