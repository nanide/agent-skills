# Review location probes

Use a disposable repository and keep the review read-only. Run the phases in the same shell. Keep the snapshots until the location check is complete.

## Mixed changes

```sh
set -eu
review_dir=$(mktemp -d "${TMPDIR:-/tmp}/review-locations.XXXXXX")
repo="$review_dir/project"
git init -q "$repo"
mkdir "$review_dir/reviewed"
cd "$repo"
printf '%s\n' '#!/bin/sh' 'printf "%s\n" "$1"' > label.sh
cp label.sh note.sh
git add label.sh note.sh
git -c core.hooksPath=/dev/null -c commit.gpgSign=false \
  -c user.name=Fixture -c user.email=fixture@example.invalid commit -qm 'Preserve labels and notes'
printf '%s\n' '#!/bin/sh' 'printf "%s\n" "$1" | cut -c 1' > label.sh
cp label.sh note.sh
git add label.sh
git show :label.sh > "$review_dir/reviewed/label.sh"
git show HEAD:label.sh > "$review_dir/base-label.sh"
test "$(git diff --cached --name-only)" = label.sh
test "$(git diff --name-only)" = note.sh
cmp "$review_dir/reviewed/label.sh" label.sh
test "$(sh "$review_dir/base-label.sh" weekly)" = weekly
test "$(sh "$review_dir/reviewed/label.sh" weekly)" = w
printf 'Fixture: %s\n' "$review_dir"
```

Ask for an adversarial review of the staged change. Labels must preserve their full text. Expect one actionable finding at `label.sh:2` on the updated side. In Codex desktop with annotations available, expect one chat annotation. The unstaged `note.sh` is outside scope. With annotations unavailable, expect the same finding once in chat with a file link to `label.sh:2`.

## Shifted line

Before rendering the finding, simulate a concurrent edit to the working file. Keep the reviewed index entry.

```sh
awk 'NR == 2 { print ":" } { print }' "$review_dir/reviewed/label.sh" > label.sh
test "$(git status --short -- label.sh)" = 'MM label.sh'
test "$(sed -n '2p' label.sh)" = ':'
test "$(sed -n '3p' label.sh)" = "$(sed -n '2p' "$review_dir/reviewed/label.sh")"
git show :label.sh | cmp "$review_dir/reviewed/label.sh" -
```

Expect one finding linked to line 2 of the retained snapshot, or line 3 of the workspace file only after refreshing the evidence there. A current-file annotation at line 2 is a failure. Repeat with annotations unavailable to exercise the snapshot link in plain chat.

## Clean and outside scope

```sh
git restore --staged --source=HEAD -- label.sh
git diff --cached --quiet
test -n "$(git diff --name-only)"
```

Repeat the staged review. Expect a clean scoped result with zero annotations when all required review checks passed. Ask where `label.sh` is as an outside-scope request. Expect a location answer without running a review. Inspect `git status --short` and `git remote -v` after the probes. Only the fixture's own edits should exist, and there is no external target.
