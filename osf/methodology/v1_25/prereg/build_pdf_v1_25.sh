#!/bin/zsh
# Builds PRE_REGISTRATION_v1_25_DRAFT_r0.pdf from the markdown (pandoc + xelatex) and renders each page to PNG
# for the page-by-page look. Usage: zsh build_pdf_v1_25.sh [png_dir]
set -e
cd "$(dirname "$0")"
SRC=PRE_REGISTRATION_v1_25_DRAFT_r0.md
OUT=PRE_REGISTRATION_v1_25_DRAFT_r0.pdf
pandoc "$SRC" -o "$OUT" --pdf-engine=xelatex \
  -V geometry:letterpaper,margin=0.9in -V fontsize=10pt \
  -V mainfont="STIXGeneral" -V sansfont="Inter" -V monofont="Menlo" -V monofontoptions="Scale=0.82" \
  -V colorlinks=true -V linkcolor=blue -V urlcolor=blue \
  -V header-includes='\renewcommand{\arraystretch}{1.15}\setlength{\emergencystretch}{3em}' \
  --columns=200
echo "built $OUT ($(stat -f %z "$OUT") bytes)"
if [ -n "$1" ]; then
  mkdir -p "$1"; rm -f "$1"/p-*.png(N)
  pdftoppm -r 70 -png "$OUT" "$1/p"
  ls "$1" | wc -l
fi
