import sys
from pathlib import Path
from PIL import Image
src, w, seg = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
im = Image.open(src).convert("RGB")
im = im.resize((w, int(im.height * w / im.width)))
n = 0
for y in range(0, im.height, seg):
    n += 1
    im.crop((0, y, w, min(im.height, y + seg))).save(src.with_name(f"{src.stem}_part{n}.png"))
print(src.name, im.size, n, "parts")
