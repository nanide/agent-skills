# Write a commit message

For a new commit, inspect the staged diff. If the index is empty, use the working tree and check relevant untracked files. For an amend, inspect the target commit and the staged changes that would be included. For a review, compare the supplied message with its actual change set. A request for wording authorizes a draft or findings. Stage, commit, or amend only when the task authorizes that operation.

Read the repository’s contribution rules and recent subjects. Follow its message format. When it uses Conventional Commits, apply the rules below.

## Conventional subjects

Use `<type>[optional scope][optional !]: <description>`. Write a concise imperative phrase without a trailing period. Use lowercase except for names and identifiers. Use backticks for identifiers when local conventions permit, especially when the forge could interpret an identifier as a mention.

Choose the type from the public effect. Use `feat` for a capability, `fix` for a correction, `perf` for a performance improvement, and `revert` to undo a change. Consult the repository’s release policy for type selection, changelog inclusion, and version impact.

Check the supported public contract before classifying a change as internal. Use `!` for a breaking public change. For maintenance, choose the closest accepted type. Use `refactor` for behavior-preserving restructuring, `build` for build tooling, `ci` for CI, `test` for tests, `docs` for documentation, and `style` for formatting. Reserve `chore` for other housekeeping.

Choose a scope from the repository’s accepted scopes and recent history. In a workspace, prefer the affected package or an established shared scope. Use multiple scopes only with a supported separator. Omit an optional scope when none describes the change. Suggest splitting unrelated changes if one subject would hide a release effect.

## Finish and validate the message

Add a body only when the subject needs context. Separate the body and footers with blank lines. Use a `BREAKING CHANGE:` footer to explain what consumers must change.

Include relevant issue references in the repository’s accepted format. Use a closing keyword only when the change should close the issue. Follow local trailer and release-override rules.

Run the repository’s configured message checker on the exact candidate, including the body and footers. Correct diagnostics and rerun the check. If the checker is unavailable, report that gap with the candidate.

For a draft, return the message alone unless there is a validation gap or an unresolved release decision. For a review, report findings.

Adapted from the MIT-licensed conventional commit message guidance by dangreen.
