#!/usr/bin/env bash
# privacy_check.sh - blocks content that leaks local identity, absolute paths or secrets.
#
# Usage:
#   scripts/privacy_check.sh --staged          # pre-commit: staged blobs only (default)
#   scripts/privacy_check.sh --tree            # every tracked file in the working tree
#   scripts/privacy_check.sh --all             # --tree plus untracked, non-ignored files
#                                              # (run before ending a task that wrote new files)
#   scripts/privacy_check.sh --history         # every blob, author and message in all history
#   scripts/privacy_check.sh --msg FILE        # commit-msg: one message file
#
# Local identifiers (username, hostname, global git identity) are read at runtime
# and never written anywhere. Patterns are assembled from fragments so this file
# does not match itself. Optional extra forbidden regexes (one per line,
# case-insensitive, extended syntax) can be supplied in the file named by
# PRIVACY_EXTRA_TERMS.
set -u
MODE="${1:---staged}"
LAB_EMAIL="lab@users.noreply.github.com"

uname_rt="$(id -un 2>/dev/null || true)"
host_full="$(hostname 2>/dev/null || true)"
host_short="${host_full%%.*}"
g_name="$(git config --global user.name 2>/dev/null || true)"
g_email="$(git config --global user.email 2>/dev/null || true)"

slash="/"
p_abs="${slash}(Use""rs|ho""me|priv""ate|t""mp|Vol""umes)${slash}|(^|[^A-Za-z0-9_.])~${slash}"
p_email='[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
p_tok='(gh''p_|gh''o_|gh''u_|gh''s_|github''_pat_)[A-Za-z0-9_]{20,}|s''k-[A-Za-z0-9_-]{24,}|AK''IA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIV''ATE KEY-----|xo''x[baprs]-[A-Za-z0-9-]{10,}'

fail=0
report() { echo "privacy_check: $1" >&2; fail=1; }

# scan_text NAME  (text on stdin)
scan_text() {
  local name="$1" txt
  txt="$(cat)"
  [ -z "$txt" ] && return 0
  if printf '%s' "$txt" | grep -Eq -- "$p_abs"; then report "absolute path in $name"; fi
  if printf '%s' "$txt" | grep -Eq -- "$p_tok"; then report "token-like string in $name"; fi
  local bad
  bad="$(printf '%s' "$txt" | grep -Eo -- "$p_email" | grep -Fxv "$LAB_EMAIL" | grep -Fxv "git@github.com" | head -1 || true)"
  if [ -n "$bad" ]; then report "foreign email address in $name"; fi
  local s
  for s in "$uname_rt" "$host_short" "$host_full" "$g_name" "$g_email"; do
    [ "${#s}" -ge 4 ] || continue
    if printf '%s' "$txt" | grep -Fqi -- "$s"; then report "local identifier in $name"; fi
  done
  if [ -n "${PRIVACY_EXTRA_TERMS:-}" ] && [ -f "$PRIVACY_EXTRA_TERMS" ]; then
    # Single exception decided by the owner (2026-11-29): the exact whole lines listed in
    # provenance_allow.txt (next to the terms file) are skipped, and only in paper/main.tex.
    local allow chk="$txt"
    allow="$(dirname "$PRIVACY_EXTRA_TERMS")/provenance_allow.txt"
    if [ "$name" = "paper/main.tex" ] && [ -s "$allow" ]; then
      chk="$(printf '%s\n' "$txt" | grep -Fxv -f "$allow" || true)"
    fi
    if printf '%s' "$chk" | grep -Eqi -f "$PRIVACY_EXTRA_TERMS"; then report "forbidden term in $name"; fi
  fi
}

is_text() { grep -Iq . 2>/dev/null; }

case "$MODE" in
  --staged)
    while IFS= read -r f; do
      [ -n "$f" ] || continue
      if git show ":$f" | is_text; then scan_text "$f" < <(git show ":$f"); fi
      scan_text "filename $f" <<< "$f"
    done < <(git diff --cached --name-only --diff-filter=ACMR)
    ;;
  --tree|--all)
    while IFS= read -r f; do
      [ -f "$f" ] || continue
      if is_text < "$f"; then scan_text "$f" < "$f"; fi
      scan_text "filename $f" <<< "$f"
    done < <(git ls-files; if [ "$MODE" = --all ]; then git ls-files --others --exclude-standard; fi)
    ;;
  --history)
    while IFS= read -r f; do scan_text "filename $f" <<< "$f"; done < <(
      git rev-list --all | while IFS= read -r c; do git ls-tree -r --name-only "$c"; done | sort -u)
    while IFS= read -r b; do
      if git cat-file -p "$b" | is_text; then scan_text "blob $b" < <(git cat-file -p "$b"); fi
    done < <(git rev-list --all --objects | awk 'NF==2{print $1}' | while read -r o; do
               [ "$(git cat-file -t "$o")" = blob ] && echo "$o"; done | sort -u)
    scan_text "commit messages" < <(git log --all --format='%B')
    scan_text "ref names" < <(git for-each-ref --format='%(refname)')
    ids="$(git log --all --format='%an|%ae|%cn|%ce' | sort -u)"
    if [ -n "$ids" ] && [ "$ids" != "Millennium Research Lab|$LAB_EMAIL|Millennium Research Lab|$LAB_EMAIL" ]; then
      report "commit identity other than the lab identity in history"
    fi
    ;;
  --msg)
    scan_text "commit message" < "$2"
    if grep -Eqi '^(co''-authored''-by|signed''-off''-by):' "$2"; then report "attribution trailer in commit message"; fi
    ;;
  *) echo "usage: $0 [--staged|--tree|--all|--history|--msg FILE]" >&2; exit 2 ;;
esac

[ "$fail" -eq 0 ] && exit 0
echo "privacy_check: blocked" >&2
exit 1
