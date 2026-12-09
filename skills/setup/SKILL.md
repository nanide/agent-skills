---
name: setup
description: "Inspect or change Nanide model roles only on explicit request. Use when the user asks for Nanide setup or requests role configuration in a task that already uses Nanide."
---


# Set up Nanide skills

Resolve the effective file using [configuration precedence](../../providers/README.md#configuration). If the user only asks to show, inspect, or explain the configuration, report the values and effective defaults, then stop without writing. For a requested change, start from the effective file and preserve every setting outside the request. Ask about additional roles or panel size only if the user requested changes to them.

For model or effort changes, inspect the current subagent tool's available models and the reasoning levels each supports. Show only available choices. If a required choice remains open, follow [Ask once](../mode/SKILL.md#ask-once). For a model-only change, ask only which model to use. If the user also requests reasoning effort, offer only supported model and effort pairs, or ask for effort after the model is known. Limit that question to levels the selected model supports. If the choices exceed the picker's capacity, ask in chat.

Validate each resulting model and effort pair against that inventory, including typed answers and menu selections. For a model-only change, retain any saved effort and check it against the new model. If a choice is incompatible or unverifiable, explain why and leave the file unchanged.

Validate the JSON syntax and structure before writing. Save the complete configuration to the provider's personal configuration file at the path specified in the configuration reference. The file controls Nanide delegation only.

The JSON has default_model (inherit-parent), panel_size (positive integer), and roles (object). A role value is inherit-parent, auto, or an object with model and optional reasoning_effort. A panel role can be a list of those values. Recognized roles include feature, refactoring; bug-fix; perf-issue; hillclimb; judgment and prose; hardest tasks; how explorer; how explainer; why investigators; why synthesizer; reflect tooling; reflect judgment, divergent, synthesizer; arena runners; arena cross-judge pool; architect runners; interrogate reviewers; swarm workers. The combined labels containing commas are single role keys.

A missing role inherits the default. Do not manufacture a multi-provider panel from unavailable models. Report the saved choices and show one mode example.
