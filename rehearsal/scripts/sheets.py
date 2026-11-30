#!/usr/bin/env python3
"""sheets.py -- page PNGs of a PDF side by side (N per sheet) for the page-by-page visual check.
  python3 rehearsal/scripts/sheets.py PDF OUTDIR TAG [DPI] [PER_SHEET]"""
import subprocess
import sys
from pathlib import Path

from PIL import Image

pdf, out, tag = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
dpi = int(sys.argv[4]) if len(sys.argv) > 4 else 70
per = int(sys.argv[5]) if len(sys.argv) > 5 else 2
out.mkdir(parents=True, exist_ok=True)
for p in out.glob(f"{tag}-*.png"):
    p.unlink()
subprocess.run(["pdftoppm", "-r", str(dpi), "-png", str(pdf), str(out / tag)], check=True)
pages = sorted(out.glob(f"{tag}-*.png"))
for i in range(0, len(pages), per):
    ims = [Image.open(p) for p in pages[i:i + per]]
    w, h = sum(im.width for im in ims) + 10 * (len(ims) - 1), max(im.height for im in ims)
    sheet = Image.new("RGB", (w, h), "white")
    x = 0
    for im in ims:
        sheet.paste(im, (x, 0))
        x += im.width + 10
    sheet.save(out / f"sheet_{tag}_{i // per + 1:02d}.png")
print(len(pages), "pages ->", out)
