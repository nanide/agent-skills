# Check How and Lookup retrieval

Run these checks before changing search instructions for [How](../skills/how/SKILL.md) or [Lookup](../skills/lookup/SKILL.md). Use the same prompts in both conditions.

## Prepare the workspace

From the collection checkout, copy the workshop code into a fresh directory outside the checkout. Keep this guide and the unit test outside the workshop workspace.

```sh
python3 -m unittest discover -s tests -p test_retrieval.py
workshop_parent=$(mktemp -d)
cp -R tests/fixtures/retrieval/workshop-desk "$workshop_parent/workshop-desk"
```

Open a fresh chat rooted at `"$workshop_parent/workshop-desk"` for each prompt and condition. Invoke [Mode](../skills/mode/SKILL.md) explicitly and name How or Lookup. If the host cannot invoke Mode, use an authorized read of the named canonical skill file as a direct retrieval control. Keep the prompt wording below and withhold workshop source paths and expected answers.

## Run the prompts

**How**

> How does the workshop portal prevent an older seat change from overwriting a newer one? Point me to the rule and the code that calls it.

**Lookup**

> Which `apply` handles a seat change from the workshop portal? I need the definition and call site before I change it.

For the indexed condition, wait for the host's workspace index or language server to be ready. Record which indexed search or navigation calls appear in the trace and which source reads confirm the result. If the host has no applicable index or the chat uses only text search, leave indexed retrieval open.

For the unindexed condition, use a host without indexed retrieval or disable that capability for the isolated workspace. Keep direct reads and text search available. Save the queries and reads that support the answer.

## Check the answers

- How cites `workshops/roster.py` (`apply`) and `portal/forms.py` (`submit_change`). It explains that the portal passes the form's revision and seat count, a revision mismatch preserves the current reservation, and an accepted change increments the revision.
- Lookup resolves the `set_seats` import alias to `workshops/roster.py` (`apply`) and cites the call in `portal/forms.py` (`submit_change`). `supplies/inventory.py` defines a second `apply` for stock adjustments.

Record the host, index state, skill invocation or canonical skill read, answer, and search trace. Claim direct retrieval when the trace shows the main chat's searches and source reads. Claim explorer routing when the trace shows the dispatch and the explorer's searches and source reads. Leave any unobserved route open. Label manual search and synthetic indexes as local checks. Use a wrong citation or a capability missed in an available trace to decide whether the search instructions need a change.
