"""Render every page of a PDF (pdftoppm) and tile them 2 x 2 per sheet for the page check."""
import subprocess, sys
from pathlib import Path
from PIL import Image

pdf, out, tag = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
dpi = int(sys.argv[4]) if len(sys.argv) > 4 else 80
out.mkdir(parents=True, exist_ok=True)
subprocess.run(["pdftoppm", "-r", str(dpi), "-png", str(pdf), str(out / tag)], check=True)
pages = sorted(out.glob(f"{tag}-*.png"))
for i in range(0, len(pages), 4):
    ims = [Image.open(p) for p in pages[i:i + 4]]
    w, h = max(im.width for im in ims), max(im.height for im in ims)
    sheet = Image.new("RGB", (2 * w + 10, 2 * h + 10), "white")
    for j, im in enumerate(ims):
        sheet.paste(im, ((j % 2) * (w + 10), (j // 2) * (h + 10)))
    sheet.save(out / f"sheet_{tag}_{i // 4 + 1:02d}.png")
print(len(pages), "pages ->", (len(pages) + 3) // 4, "sheets")
