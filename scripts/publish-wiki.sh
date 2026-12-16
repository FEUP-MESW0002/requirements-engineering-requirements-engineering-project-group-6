#!/usr/bin/env bash
# Publish the built report pages to the wiki: replace every Report-* page in a clone of the wiki repository
# with the built ones, commit, and push. Pages without the Report- prefix are never touched.
# Usage: scripts/publish-wiki.sh <built-wiki-dir> <wiki-clone>   (e.g. build/report/wiki and a clone of the .wiki.git)
# Makes no commit when nothing changed. If a concurrent edit rejects the push, fetches, rebases and retries;
# exits 1 after the last retry, or on a rebase conflict.
set -euo pipefail

[ $# -eq 2 ] || { echo "Usage: $0 <built-wiki-dir> <wiki-clone>" >&2; exit 1; }
built="$(cd "$1" && pwd)"
cd "$2"

shopt -s nullglob
for f in "$built"/* "$built"/.[!.]*; do
  case "$(basename "$f")" in Report-*) ;; *) echo "Not a Report- page, so not published: $f" >&2; exit 1 ;; esac
done

rm -rf Report-*
cp -R "$built"/Report-* .
# The pathspec's * also matches /, so it takes in the files under Report-figures/.
git add -A -- 'Report-*'
if git diff --cached --quiet; then
  echo "The wiki's Report- pages are up to date."
  exit 0
fi
git commit -qm "Publish the report's Report- pages"

for attempt in 1 2 3 4 5; do
  git push -q origin HEAD && { echo "Published the Report- pages."; exit 0; }
  [ "$attempt" -eq 5 ] && break
  echo "Push $attempt rejected; fetching and rebasing." >&2
  sleep "$attempt"
  # A conflict means someone hand-edited a Report- page; set -e fails the run with git's message.
  git pull -q --rebase origin "$(git branch --show-current)"
done
echo "Gave up publishing the Report- pages after 5 rejected pushes." >&2
exit 1
