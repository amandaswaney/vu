"""PNG renders to WebP. Falls back to a draft when the final isn't there yet."""
from PIL import Image; from pathlib import Path
R = Path('/home/user/vu/build/r'); O = Path('/home/user/vu/web/img'); miss = []
import sys; sys.path.insert(0, str(Path(__file__).parent))
ks = ['suitcase_','mirror','kitchen','dinner','cafe','grocery','condo','hallway','painting','museum','cables','snowstreet','storm','newspaper','attic','voicemail','neon','icon'] + ['o_'+x for x in 'lamp typewriter skates clock vase bear camera cane'.split()] + ['p_'+x for x in 'L I T B P S G D R N J C F2 M2 M3 F3 M4 F4 M5'.split()] + [f'b{i}' for i in range(11)]
for k in ks:
    f = R / f'{k}.png'
    if not f.exists(): miss.append(k); f = R / f'd_{k}.png'
    if not f.exists(): continue
    im = Image.open(f).convert('RGB'); w, h = im.size
    if k[:2] == 'o_': im = im.crop((w // 20, 0, w - w // 20, h - h // 10))  # drop the dark strip under the turntable
    im.save(O / f'{k}.webp', quality=88, method=6)
print('missing finals:', *miss)
