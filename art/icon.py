"""Launcher icon. Android shows the middle two thirds of an adaptive icon, so the art shrinks to fit a round mask
and its brick edges are mirrored outward."""
import os
from PIL import Image, ImageOps
R = os.path.join(os.path.dirname(__file__), '..')
src = next(p for p in (f'{R}/build/r/icon.png', f'{R}/build/r/d_icon.png') if os.path.exists(p))
os.makedirs(f'{R}/app/src/main/res/drawable-nodpi', exist_ok=True)
im = Image.open(src).convert('RGB').resize((328, 328), Image.LANCZOS); out = Image.new('RGB', (432, 432)); q = 52
for x in (-1, 0, 1):
    for y in (-1, 0, 1):
        t = ImageOps.mirror(im) if x else im; out.paste(ImageOps.flip(t) if y else t, (q + x * 328, q + y * 328))
out.save(f'{R}/app/src/main/res/drawable-nodpi/ic_bg.png'); print(src)
