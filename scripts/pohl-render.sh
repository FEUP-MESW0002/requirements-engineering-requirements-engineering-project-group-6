#!/usr/bin/env bash
# Render the scanned spreads of Pohl's book with a page in FIRST..LAST to PNG. Front matter (roman pages) counts as page 0.
# Usage: scripts/pohl-render.sh FIRST LAST [IMGDIR]
# Writes IMGDIR/pp-X-Y.png (the whole spread) plus pp-X-Y-left.png and pp-X-Y-right.png
# (each page with a small overlap, so small print stays legible), and prints one spread name per line.
# The book lives in $POHL_BOOKS (default: docs/books of this checkout), which is gitignored.
set -euo pipefail

first=${1:?FIRST page}; last=${2:?LAST page}
root=$(cd "$(dirname "$0")/.." && pwd)
books=${POHL_BOOKS:-$root/docs/books}
img=${3:-$books/pohl-2010-img}
pdf="$books/Requirements Engineering (Klaus Pohl).pdf"
ocr="$books/pohl-2010-ocr"
[ -f "$pdf" ] || { echo "no book at $pdf" >&2; exit 1; }
# The spread-to-PDF-page offset drifts (11 or 12), so the OCR headers from #78 are the index.
[ -d "$ocr" ] || { echo "no OCR index at $ocr" >&2; exit 1; }
mkdir -p "$img"

for f in "$ocr"/pp-*.txt; do
  name=$(basename "$f" .txt)
  [[ $name =~ ^pp-([0-9ivxlc]+)-([0-9ivxlc]+)(-rescan)?$ ]] || continue
  l=${BASH_REMATCH[1]}; r=${BASH_REMATCH[2]}; rescan=${BASH_REMATCH[3]}
  spread="pp-$l-$r"
  [[ $l =~ ^[0-9]+$ ]] || l=0
  [[ $r =~ ^[0-9]+$ ]] || r=0
  (( l <= last && r >= first )) || continue
  # A rescan, when there is one, replaces the first scan.
  [ -z "$rescan" ] && [ -f "$ocr/$spread-rescan.txt" ] && continue
  page=$(head -1 "$f" | sed -nE 's/.*PDF page ([0-9]+).*/\1/p')
  [ -n "$page" ] || { echo "no PDF page in $f" >&2; exit 1; }
  if [ ! -f "$img/$spread-right.png" ]; then
    pdftoppm -scale-to 3200 -png -singlefile -f "$page" -l "$page" "$pdf" "$img/$spread"
    magick "$img/$spread.png" -gravity West -crop 54%x100%+0+0 +repage "$img/$spread-left.png"
    magick "$img/$spread.png" -gravity East -crop 54%x100%+0+0 +repage "$img/$spread-right.png"
  fi
  echo "$spread"
done | sort -t- -k3,3n
