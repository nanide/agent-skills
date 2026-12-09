---
name: lookup
user-invocable: false
description: "Resolve one bounded read-only question for a caller who needs a cited answer to make a decision."
---

# Lookup

The main chat or a row owner can request a lookup. Use [Delegation](../mode/references/delegation.md#route-a-lookup) to choose who handles the question.

**Caller.** When dispatching, give one fresh explorer the question, the decision it informs, a starting clue, the search scope, and the evidence that would settle it. Give the explorer exclusive responsibility for that search. Continue other work or wait for the answer.

**Explorer.** Follow the clues within the assigned scope. Stop when primary evidence settles the decision or when a missing fact prevents an answer. Return the finding, precise evidence locations (file and symbol, runbook section, or saved result), and any gap that changes what the caller can conclude. Distinguish where to check live state from what was observed in a particular run. Leave live operations and changes with their owner.

**Caller.** Use the cited finding to make the decision. Inspect a specific source if the answer leaves a gap, the evidence has changed, or an applicable verification rule requires it.
