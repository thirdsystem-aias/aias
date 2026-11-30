import sys
from pathlib import Path
from PIL import Image
src, dst, per = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 2
dst.mkdir(parents=True, exist_ok=True)
pngs = sorted(src.glob("*.png"))
for i in range(0, len(pngs), per):
    ims = [Image.open(p).convert("RGB") for p in pngs[i:i + per]]
    w = sum(im.width for im in ims) + 10 * (len(ims) - 1); h = max(im.height for im in ims)
    sheet = Image.new("RGB", (w, h), (120, 120, 120)); x = 0
    for im in ims:
        sheet.paste(im, (x, 0)); x += im.width + 10
    out = dst / f"sheet_{i // per + 1:02d}.png"; sheet.save(out); print(out, sheet.size)
