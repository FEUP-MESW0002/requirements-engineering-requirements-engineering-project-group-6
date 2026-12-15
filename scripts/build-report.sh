#!/usr/bin/env bash
# Build the report from report/: the PDF, and one GitHub wiki page per section file.
# Usage: scripts/build-report.sh [output-dir]   (default: build/report)
# Writes <output-dir>/<git describe>.pdf and <output-dir>/wiki/Report-*.md, with Report-Home linking the others.
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
src="$root/report"
mkdir -p "${1:-$root/build/report}"
out="$(cd "${1:-$root/build/report}" && pwd)"
wiki="$out/wiki"

# The section files, in the order report/pandoc.yaml lists them.
sections=()
while IFS= read -r f; do sections+=("$f"); done < <(sed -n 's|^ *- \${\.}/\(.*\.md\)$|\1|p' "$src/pandoc.yaml")
[ ${#sections[@]} -gt 0 ] || { echo "No section files found in $src/pandoc.yaml" >&2; exit 1; }

rm -rf "$wiki"
mkdir -p "$wiki"
cd "$root"
version="$(git describe --tags --always --dirty)"
pandoc -d "$src/pandoc.yaml" -o "$out/$version.pdf"

home="$wiki/Report-Home.md"
{
  echo "# Report"
  echo
  echo "Generated from \`report/\` at version \`$version\`. Edit the files there, not these pages."
  echo
} > "$home"
for f in "${sections[@]}"; do
  page="Report-${f%.md}"
  pandoc "$src/$f" --citeproc --bibliography "$src/references.bib" \
    -M reference-section-title=References -M link-citations=true \
    --resource-path "$src" -t gfm -o "$wiki/$page.md"
  echo "- [$(sed -n 's/^# //p' "$src/$f" | head -1)]($page)" >> "$home"
done
cp -R "$src/figures" "$wiki/figures"

echo "Wrote $out/$version.pdf and $((${#sections[@]} + 1)) wiki pages in $wiki"
