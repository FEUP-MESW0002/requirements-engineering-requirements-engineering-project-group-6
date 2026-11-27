#!/usr/bin/env bash
# Transcribe the spreads of Pohl's book with a page in FIRST..LAST with Gemini, through the Antigravity CLI.
# Usage: scripts/pohl-transcribe-gemini.sh FIRST LAST [OUTDIR] [MODEL]
# Writes OUTDIR/pp-X-Y.md per spread (default docs/books/pohl-2010-md) and skips a spread whose file already exists,
# so a stopped run resumes. A reply without both page markers, or with a refusal, is kept as pp-X-Y.md.rejected.
# MODEL defaults to gemini-3.8-flash-medium; `agy models` lists the others. See scripts/pohl-transcribe-prompt.md.
set -euo pipefail

first=${1:?FIRST page}; last=${2:?LAST page}
here=$(cd "$(dirname "$0")" && pwd)
books=${POHL_BOOKS:-$here/../docs/books}
out=${3:-$books/pohl-2010-md}
model=${4:-gemini-3.8-flash-medium}
img="$books/pohl-2010-img"
mkdir -p "$out" "$img"
img=$(cd "$img" && pwd)  # absolute: agy runs from inside it

"$here/pohl-render.sh" "$first" "$last" "$img" | while read -r spread; do
  [ -s "$out/$spread.md" ] && { echo "skip $spread"; continue; }
  pages=${spread#pp-}; left=${pages%-*}; right=${pages#*-}
  # Bare file names, run from $img: the model mistyped the long absolute path and got denied.
  prompt=$(sed -e "s|SPREAD|$spread|g" -e "s|LEFT_PAGE|$left|g" -e "s|RIGHT_PAGE|$right|g" "$here/pohl-transcribe-prompt.md")
  # agy takes the prompt as the argument right after -p, so -p comes last.
  # Models sometimes wrap the reply in a code fence despite the prompt.
  # agy can hang past --print-timeout on a stuck MCP server from the user's config; perl's alarm kills it.
  # Its reply goes to a file, not a pipe, so an orphaned MCP child can't hold the pipe open.
  (cd "$img" && perl -e 'alarm shift; exec @ARGV' 900 agy --model "$model" --add-dir "$img" --print-timeout 600s -p "$prompt" </dev/null) \
    > "$out/$spread.md.raw" || true
  sed -e '1{/^```/d;}' -e '${/^```$/d;}' "$out/$spread.md.raw" > "$out/$spread.md.tmp"; rm -f "$out/$spread.md.raw"
  # A refusal can follow a page marker, so require both markers and no Gemini refusal ("I cannot provide a verbatim transcription…").
  if grep -q "^<!-- p. $left -->" "$out/$spread.md.tmp" && grep -q "^<!-- p. $right -->" "$out/$spread.md.tmp" \
     && ! grep -qi "verbatim transcription" "$out/$spread.md.tmp"; then
    mv "$out/$spread.md.tmp" "$out/$spread.md"; echo "done $spread"
  else
    mv "$out/$spread.md.tmp" "$out/$spread.md.rejected"; echo "REJECTED $spread: see $out/$spread.md.rejected" >&2
  fi
done
