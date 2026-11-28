#!/usr/bin/env bash
# checkpoint.sh - privacy-check, commit and push a set of sibling repositories,
# and verify each remote is private.
# Usage: scripts/checkpoint.sh "message" REPO_DIR [REPO_DIR ...]
#   REPO_DIR paths are relative to the current directory.
set -u
msg="$1"; shift
status=0
for d in "$@"; do
  ( cd "$d" || exit 1
    name="$(basename "$(pwd)")"
    git add -A
    if ! git diff --cached --quiet; then
      git commit -q -m "$msg" || { echo "[$name] commit blocked"; exit 1; }
    fi
    scripts/privacy_check.sh --tree || { echo "[$name] tree check failed"; exit 1; }
    if git remote get-url origin >/dev/null 2>&1; then
      git push -q origin HEAD 2>&1 | grep -v '^remote:' || true
      vis="$(gh repo view "$(git remote get-url origin)" --json visibility -q .visibility 2>/dev/null)"
      if [ "$vis" != "PRIVATE" ]; then
        echo "[$name] visibility is '$vis' - forcing private"
        gh repo edit "$(git remote get-url origin)" --visibility private --accept-visibility-change-consequences
      fi
      echo "[$name] pushed; visibility=$vis"
    else
      echo "[$name] no remote; committed locally"
    fi
  ) || status=1
done
exit $status
