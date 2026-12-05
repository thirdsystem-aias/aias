#!/bin/zsh
# Builds PRE_REGISTRATION_v1_30.pdf from the locked markdown (pandoc + xelatex), as build_pdf_v1_26.sh does,
# and optionally renders each page to PNG for the page-by-page look. Usage: zsh build_pdf_v1_30.sh [png_dir]
set -e
cd "$(dirname "$0")"
SRC=PRE_REGISTRATION_v1_30.md
OUT=PRE_REGISTRATION_v1_30.pdf
# Layout only (pdf_prep_v1_30.py): escape "_" after a combining mark, and let table code spans wrap.
# The locked markdown is not changed; the PDF is built from a temporary copy.
TMP=$(mktemp "${TMPDIR:-/tmp}/v130_pdf_src.XXXXXX")
python3 pdf_prep_v1_30.py "$SRC" "$TMP"
pandoc "$TMP" -f markdown -o "$OUT" --pdf-engine=xelatex --resource-path=. \
  -V geometry:letterpaper,margin=0.9in -V fontsize=10pt \
  -V mainfont="STIXGeneral" -V sansfont="Inter" -V monofont="Menlo" -V monofontoptions="Scale=0.82" \
  -V colorlinks=true -V linkcolor=blue -V urlcolor=blue \
  -V header-includes='\renewcommand{\arraystretch}{1.15}\setlength{\emergencystretch}{3em}' \
  --columns=200
rm -f "$TMP"
echo "built $OUT ($(stat -f %z "$OUT") bytes)"
if [ -n "$1" ]; then
  mkdir -p "$1"; rm -f "$1"/p-*.png(N)
  pdftoppm -r 70 -png "$OUT" "$1/p"
  ls "$1" | wc -l
fi
