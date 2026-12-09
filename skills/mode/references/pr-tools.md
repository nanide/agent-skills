# PR tools

## Choose the forge

Resolve the forge before the first PR operation. If `command -v origin` succeeds and Origin can resolve the repository, select Origin and use `origin pr` for PR operations. Otherwise select GitHub and record why Origin was unavailable. For GitHub, prefer connected GitHub tools when they support the operation. Use GitHub CLI (`gh`) otherwise or when the workflow requires a GitHub CLI helper. These workflows work without Graphite (`gt`).

Keep the same forge for creating, editing, viewing, watching, and merging PRs in the task or stack. Pass the choice to owners and reuse it across phases.

## Confirm and link the result

Link each created or accessed PR that the user asked you to work on or inspect. When attachments are available, attach created PRs and existing PRs the user asks to review, update, or continue. Keep context-only PRs and dependencies out of chat attachments. If a required tool or helper is unavailable, report which step remains open and continue independent authorized work. Return a labeled draft when useful. Read back external state before claiming that a PR update or merge took effect.
