"""Compare two page sheets (sheet_all.py output) pixel by pixel; print the share of differing pixels.
   python3 same_pages.py A.png B.png"""
import sys

from PIL import Image, ImageChops

a, b = (Image.open(p).convert("RGB") for p in sys.argv[1:3])
if a.size != b.size:
    print("DIFFERENT SIZE", a.size, b.size)
    sys.exit(1)
d = ImageChops.difference(a, b).convert("L").point(lambda v: 255 if v > 16 else 0)
n = sum(1 for v in d.getdata() if v)
print(f"{n} of {a.size[0] * a.size[1]} pixels differ ({n / (a.size[0] * a.size[1]):.5%})", d.getbbox())
