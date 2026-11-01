#!/usr/bin/env bash
# Concatenate the requirements elicitation docs into one Markdown file for submission,
# with links between them rewritten to anchors and the trace matrix appended.
# Usage: scripts/build-elicitation-report.sh [output]   (default: build/elicitation-report.md)
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
src="$root/docs/11-requirements-elicitation"
out="${1:-$root/build/elicitation-report.md}"
mkdir -p "$(dirname "$out")"

# Stage files first (00-, 01-, ...), with each interview folder expanded where 04-interviews sorts.
# The folder README is only an index for browsing, so it stays out.
files=()
while IFS= read -r f; do files+=("$f"); done < <(
  cd "$src" && find . -name '*.md' -not -name README.md | sed 's|^\./||' | LC_ALL=C sort
)

# Each file gets an anchor named after its path; a link to another included file becomes a link
# to that anchor. Links to anything else are left as they are.
link_rewrite='
  my %have = map { $_ => 1 } split /\n/, $ENV{FILES};
  my $f = $ENV{FILE}; (my $dir = $f) =~ s{[^/]*$}{};
  sub slug { my $s = shift; $s =~ s/\.md$//; $s =~ s{[/.]}{-}g; $s }
  sub norm { my @o; for (split m{/}, shift) { next if $_ eq "." || $_ eq ""; $_ eq ".." ? pop @o : push @o, $_ } join "/", @o }
  print qq{<a id="}, slug($f), qq{"></a>\n\n} if $. == 1;
  s{\]\(([^)\s#]+\.md)(?:#[^)]*)?\)}{ my $p = norm($dir . $1); $have{$p} ? "](#" . slug($p) . ")" : $& }ge;
'

: > "$out"
for f in "${files[@]}"; do
  FILES="$(printf '%s\n' "${files[@]}")" FILE="$f" perl -pe "$link_rewrite" "$src/$f" >> "$out"
  printf '\n\n---\n\n' >> "$out"
done
"$root/scripts/trace.sh" - >> "$out"

echo "Wrote $out (${#files[@]} files + trace matrix)"
