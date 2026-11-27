#!/usr/bin/env bash
# Render the scanned spreads of Pohl's book whose first page is in FIRST..LAST to PNG.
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

for f in "$ocr"/pp-[0-9]*-[0-9]*.txt; do
  name=$(basename "$f" .txt)
  [[ $name =~ ^pp-([0-9]+)-([0-9]+)(-rescan)?$ ]] || continue
  p=${BASH_REMATCH[1]}
  spread="pp-$p-${BASH_REMATCH[2]}"
  (( p >= first && p <= last )) || continue
  # A rescan, when there is one, replaces the first scan.
  [ -z "${BASH_REMATCH[3]}" ] && [ -f "$ocr/$spread-rescan.txt" ] && continue
  page=$(head -1 "$f" | sed -nE 's/.*PDF page ([0-9]+).*/\1/p')
  [ -n "$page" ] || { echo "no PDF page in $f" >&2; exit 1; }
  if [ ! -f "$img/$spread-right.png" ]; then
    pdftoppm -scale-to 3200 -png -singlefile -f "$page" -l "$page" "$pdf" "$img/$spread"
    magick "$img/$spread.png" -gravity West -crop 54%x100%+0+0 +repage "$img/$spread-left.png"
    magick "$img/$spread.png" -gravity East -crop 54%x100%+0+0 +repage "$img/$spread-right.png"
  fi
  echo "$spread"
done | sort -t- -k2,2n
