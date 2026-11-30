"""Render every page of a PDF (pdftoppm) onto one sheet, 5 across, for the page-by-page check of a whole PDF.
   python3 sheet_all.py PDF OUT_PNG [DPI]"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

pdf, out = Path(sys.argv[1]), Path(sys.argv[2])
dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 45
with tempfile.TemporaryDirectory() as td:
    subprocess.run(["pdftoppm", "-r", str(dpi), "-png", str(pdf), f"{td}/p"], check=True)
    ims = [Image.open(p) for p in sorted(Path(td).glob("p-*.png"))]
    w, h = max(i.width for i in ims), max(i.height for i in ims)
    cols = 5
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (w + 8), rows * (h + 8)), "white")
    for k, im in enumerate(ims):
        sheet.paste(im, ((k % cols) * (w + 8), (k // cols) * (h + 8)))
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out)
print(len(ims), "pages ->", out)
