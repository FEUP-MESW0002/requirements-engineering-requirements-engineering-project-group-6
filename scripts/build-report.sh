#!/usr/bin/env bash
# Build the report from report/: the PDF, and one GitHub wiki page per section file.
# Usage: scripts/build-report.sh [output-dir]   (default: build/report)
# The workshop IDs are graded from the wiki: set REPORT_WIKI to a clone of the repository's wiki, or the script
# clones it into <output-dir>/wiki-source.
# Writes <output-dir>/<git describe>.pdf and <output-dir>/wiki/Report-*.md, with Report-0-Contents linking the others,
# and the figures in <output-dir>/wiki/Report-figures/.
# Part I and Part II get their items from the GitHub issues and Project 24 (scripts/report-items.py), so `gh`
# must be logged in with the `repo`, `read:org` and `read:project` scopes.
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "${1:-$root/build/report}"
out="$(cd "${1:-$root/build/report}" && pwd)"
wiki="$out/wiki"
case "$out/" in "$root/report/"*) echo "The output directory can't be inside report/" >&2; exit 1 ;; esac

# Build from a copy of report/ whose StRS and SRS sections hold the items.
src="$out/src"
rm -rf "$src"
cp -R "$root/report" "$src"
wiki_source="${REPORT_WIKI:-}"
if [ -z "$wiki_source" ]; then
  wiki_source="$out/wiki-source"
  rm -rf "$wiki_source"
  git clone --quiet "$(git -C "$root" remote get-url origin | sed 's/\.git$//').wiki.git" "$wiki_source"
fi
python3 "$root/scripts/report-items.py" "$src" "$wiki_source"

# The section files, in the order report/pandoc.yaml lists them.
sections=()
while IFS= read -r f; do sections+=("$f"); done < <(sed -n 's|^ *- \${\.}/\(.*\.md\)$|\1|p' "$src/pandoc.yaml")
[ ${#sections[@]} -gt 0 ] || { echo "No section files found in $src/pandoc.yaml" >&2; exit 1; }

rm -rf "$wiki"
mkdir -p "$wiki"
cd "$root"
version="$(git describe --tags --always --dirty)"
pandoc -d "$src/pandoc.yaml" -o "$out/$version.pdf"

# Named so it sorts first in the wiki's Pages list, which GitHub orders alphabetically.
contents="$wiki/Report-0-Contents.md"
{
  echo "# Report"
  echo
  echo "Generated from \`report/\` at version \`$version\`. Edit the files there, not these pages."
  echo
} > "$contents"
# Each link's text is the section's first heading as pandoc reads it, so its {#id} is dropped and its citations resolve.
title_template="$out/title.template"
echo '$title$' > "$title_template"
for f in "${sections[@]}"; do
  page="Report-${f%.md}"
  pandoc "$src/$f" --citeproc --bibliography "$src/references.bib" \
    -M reference-section-title=References -M link-citations=true \
    --resource-path "$src" -t gfm -o "$wiki/$page.md"
  title="$(pandoc "$src/$f" --shift-heading-level-by=-1 --template="$title_template" \
    --citeproc --bibliography "$src/references.bib" -t gfm)"
  echo "- [$title]($page)" >> "$contents"
done
# The wiki's figures go in Report-figures/, since publish-wiki.sh touches only Report-* paths.
cp -R "$src/figures" "$wiki/Report-figures"

# A link to an {#id} (an item's ID link, or a heading) on another wiki page needs that page's name, e.g. the matrix's links to the items.
links="$(for f in "${sections[@]}"; do
  grep -o '{#[^ }]*' "$src/$f" | sed "s|^{#\(.*\)|s/](#\1)/](Report-${f%.md}#\1)/g|" || true
done)"
# And each figure's path needs Report-figures/.
links+=$'\ns|src="figures/|src="Report-figures/|g\ns|](figures/|](Report-figures/|g'
for page in "$wiki"/Report-*.md; do sed "$links" "$page" > "$page.tmp" && mv "$page.tmp" "$page"; done

if grep -qE '\{[#.]' "$contents"; then
  echo "A pandoc attribute block leaked into the link text in $contents:" >&2
  grep -E '\{[#.]' "$contents" >&2
  exit 1
fi

echo "Wrote $out/$version.pdf and $((${#sections[@]} + 1)) wiki pages in $wiki"
