#!/usr/bin/env bash
# Tests for publish-wiki.sh against a local bare repository standing in for the wiki.
# Usage: scripts/test-publish-wiki.sh   (exits 1 on the first failed check)
set -euo pipefail

publish="$(cd "$(dirname "$0")" && pwd)/publish-wiki.sh"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
export GIT_AUTHOR_NAME=test GIT_AUTHOR_EMAIL=test@example.org GIT_COMMITTER_NAME=test GIT_COMMITTER_EMAIL=test@example.org

fail() { echo "FAIL: $*" >&2; exit 1; }
check() { local name="$1"; shift; "$@" || fail "$name"; echo "ok - $name"; }

# A wiki with hand-written pages and a Report- page the build no longer makes.
new_wiki() {
  rm -rf "$tmp/wiki.git" "$tmp/seed" "$tmp/clone"
  git init -q --bare -b master "$tmp/wiki.git"
  git clone -q "$tmp/wiki.git" "$tmp/seed" 2>/dev/null
  echo "home" > "$tmp/seed/Home.md"
  echo "nav" > "$tmp/seed/_Sidebar.md"
  echo "old" > "$tmp/seed/Report-Old.md"
  git -C "$tmp/seed" add -A && git -C "$tmp/seed" commit -qm seed && git -C "$tmp/seed" push -q origin master
  git clone -q "$tmp/wiki.git" "$tmp/clone"
}

built="$tmp/built"
mkdir -p "$built/Report-figures"
echo "entry" > "$built/Report-0-Contents.md"
echo "strs" > "$built/Report-3-StRS.md"
echo "<svg/>" > "$built/Report-figures/a.svg"

remote_file() { git -C "$tmp/wiki.git" show "master:$1" 2>/dev/null; }
commits() { git -C "$tmp/wiki.git" rev-list --count master; }

new_wiki
"$publish" "$built" "$tmp/clone" > /dev/null
check "writes every built Report- page" test "$(remote_file Report-0-Contents.md)$(remote_file Report-3-StRS.md)$(remote_file Report-figures/a.svg)" = "entrystrs<svg/>"
check "deletes a Report- page no longer built" test -z "$(remote_file Report-Old.md)"
check "leaves pages without the prefix alone" test "$(remote_file Home.md)$(remote_file _Sidebar.md)" = "homenav"

before="$(commits)"
"$publish" "$built" "$tmp/clone" > /dev/null
check "makes no commit when nothing changed" test "$(commits)" = "$before"

# A hand edit lands on the wiki after the clone, so the first push is rejected.
new_wiki
git clone -q "$tmp/wiki.git" "$tmp/editor"
echo "edited home" > "$tmp/editor/Home.md"
git -C "$tmp/editor" commit -qam "hand edit" && git -C "$tmp/editor" push -q origin master
rm -rf "$tmp/editor"
"$publish" "$built" "$tmp/clone" > /dev/null 2>&1
check "rebases onto a concurrent edit and pushes" test "$(remote_file Home.md)$(remote_file Report-0-Contents.md)" = "edited homeentry"

# A wiki that rejects every push.
new_wiki
printf '#!/bin/sh\nexit 1\n' > "$tmp/wiki.git/hooks/pre-receive" && chmod +x "$tmp/wiki.git/hooks/pre-receive"
if "$publish" "$built" "$tmp/clone" > "$tmp/out" 2>&1; then fail "fails when every push is rejected"; fi
check "fails loudly when the retries run out" grep -q "Gave up" "$tmp/out"

mkdir -p "$tmp/stray" && echo x > "$tmp/stray/Home.md"
new_wiki
if "$publish" "$tmp/stray" "$tmp/clone" > /dev/null 2>&1; then fail "refuses a built page without the prefix"; fi
check "refuses a built page without the prefix" test "$(remote_file Home.md)" = "home"
