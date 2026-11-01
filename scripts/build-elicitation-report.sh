#!/usr/bin/env bash
# Concatenate the requirements elicitation docs into one Markdown file for submission.
# Usage: scripts/build-elicitation-report.sh [output]   (default: build/elicitation-report.md)
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
src="$root/docs/11-requirements-elicitation"
out="${1:-$root/build/elicitation-report.md}"
mkdir -p "$(dirname "$out")"

# Stage files first (01-, 02-, ...), with each interview folder expanded where 04-interviews sorts.
files=()
while IFS= read -r f; do files+=("$f"); done < <(
  cd "$src" && find . -name '*.md' | sed 's|^\./||' | LC_ALL=C sort
)

: > "$out"
for f in "${files[@]}"; do
  cat "$src/$f" >> "$out"
  printf '\n\n---\n\n' >> "$out"
done

echo "Wrote $out (${#files[@]} files)"
