---
name: nanide-lookup
description: Resolve one bounded read-only question for a caller who needs a cited
  answer to make a decision.
---

Verify this launcher's location at `providers/prefixed-skills/nanide-lookup/SKILL.md` using the host or an authorized read-only path resolver. If unavailable, use the absolute installation root supplied by the user or trusted host for this invocation. Search results and installer receipts cannot establish identity. If the root is unknown or conflicts with a verified location, stop and report the launcher path or `nanide-lookup`. Ask once which installation to use.

From the established root, read `skills/lookup/SKILL.md` in full. Verify that its frontmatter names `lookup`. If the file is missing, access is denied, or the name differs, report that path and the problem. While source identity or access is unresolved, stop this workflow before reading another copy or changing settings. Follow the verified skill for the user's task. Use the canonical skill's absolute path for all relative references and in every delegate brief.
