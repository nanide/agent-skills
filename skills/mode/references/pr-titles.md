# Write a PR title

Use these instructions when Nanide is selected under [collection selection](../SKILL.md#select-a-collection-for-the-task). Follow the repository’s title rules and applicable title skills. Use [Opening a PR’s forge and tool rules](../playbooks/opening-a-pr.md) for the requested operation.

Read the actual base, head, commit list and complete diff against the base. For a stack, describe what this PR adds over its verified parent. Choose the type that describes the primary outcome of the whole PR. Use an established scope from recent accepted titles when it covers that outcome.

By default, follow [Conventional subjects](../../technical-writing/references/commit-messages.md#conventional-subjects). If the title becomes a squash commit subject, check the repository’s release rules and title lint against the entire proposed title. Explain a public break in the body when a body draft is requested. Apply [Technical Writing](../../technical-writing/SKILL.md) and [Unslop](../../unslop/SKILL.md).

## Title a stacked PR

Add a prefix only when repository instructions, an applicable title skill, or a verified existing convention calls for one. Follow the established prefix format and reuse the stack name. Trace parent and child PRs through base and head refs. For numbered prefixes, derive the position and total from the verified stack order. Count merged predecessors in their original positions, including after retargeting. Branch names and old descriptions alone cannot establish the order.

If topology is incomplete, return the verified subject and identify the missing evidence. If the required title check rejects the prefix, use the repository’s accepted format and explain the conflict. For a stack-wide request, calculate any new positions together and limit authorized title edits to the affected open PRs.

## Deliver the requested result

For a draft, return the title. For a review, return findings or confirm that the evidence supports the supplied title. If the forge is unavailable, review the supplied text and identify what the missing diff or stack evidence prevents you from verifying. For a draft or update with limited evidence, return a labeled draft and report what could not be verified or saved.

Before an authorized edit, re-read the title and head. Reconcile concurrent edits, save only the title and read it back. A title-only request leaves sibling titles, the body, base, state and code untouched. Opening, monitoring and landing follow their separate routes.
