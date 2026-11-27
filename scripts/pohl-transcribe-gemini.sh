#!/usr/bin/env bash
# Transcribe the spreads of Pohl's book whose first page is in FIRST..LAST with Gemini, through the Antigravity CLI.
# Usage: scripts/pohl-transcribe-gemini.sh FIRST LAST OUTDIR [MODEL]
# Writes OUTDIR/pp-X-Y.md per spread and skips a spread whose file already exists, so a stopped run resumes.
# MODEL defaults to gemini-3.8-flash-medium; `agy models` lists the others. See scripts/pohl-transcribe-prompt.md.
set -euo pipefail

first=${1:?FIRST page}; last=${2:?LAST page}; out=${3:?OUTDIR}
model=${4:-gemini-3.8-flash-medium}
here=$(cd "$(dirname "$0")" && pwd)
books=${POHL_BOOKS:-$here/../docs/books}
img="$books/pohl-2010-img"
mkdir -p "$out"

"$here/pohl-render.sh" "$first" "$last" "$img" | while read -r spread; do
  [ -s "$out/$spread.md" ] && { echo "skip $spread"; continue; }
  pages=${spread#pp-}
  prompt=$(sed -e "s|SPREAD|$img/$spread|g" -e "s|LEFT_PAGE|${pages%-*}|g" -e "s|RIGHT_PAGE|${pages#*-}|g" "$here/pohl-transcribe-prompt.md")
  # agy takes the prompt as the argument right after -p, so -p comes last.
  agy --model "$model" --add-dir "$img" --print-timeout 600s -p "$prompt" </dev/null > "$out/$spread.md.tmp"
  # Models sometimes wrap the reply in a code fence despite the prompt.
  sed -e '1{/^```/d;}' -e '${/^```$/d;}' "$out/$spread.md.tmp" > "$out/$spread.md"
  rm "$out/$spread.md.tmp"
  echo "done $spread"
done
