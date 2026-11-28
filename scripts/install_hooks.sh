#!/usr/bin/env bash
# install_hooks.sh - set the anonymous lab identity and install privacy hooks
# in the current git repository.
# Usage: scripts/install_hooks.sh [EXTRA_TERMS_FILE]
#   EXTRA_TERMS_FILE (optional, path relative to the repo root) is a list of extra
#   forbidden regexes; it is referenced by the hook only and never committed.
set -eu
root="$(git rev-parse --show-toplevel)"
cd "$root"
git config user.name "Millennium Research Lab"
git config user.email "lab@users.noreply.github.com"
git config commit.gpgsign false
extra="${1:-}"
hookdir="$(git rev-parse --git-dir)/hooks"
mkdir -p "$hookdir"
{
  echo '#!/usr/bin/env bash'
  [ -n "$extra" ] && echo "export PRIVACY_EXTRA_TERMS=\"$extra\""
  echo 'exec scripts/privacy_check.sh --staged'
} > "$hookdir/pre-commit"
{
  echo '#!/usr/bin/env bash'
  [ -n "$extra" ] && echo "export PRIVACY_EXTRA_TERMS=\"$extra\""
  echo 'exec scripts/privacy_check.sh --msg "$1"'
} > "$hookdir/commit-msg"
chmod +x "$hookdir/pre-commit" "$hookdir/commit-msg" scripts/privacy_check.sh
echo "hooks installed; identity: $(git config user.name) <$(git config user.email)>"
