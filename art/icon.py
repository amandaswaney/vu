"""Launcher icon. Android shows the middle two thirds of an adaptive icon, which is where the D sits."""
import os
from PIL import Image
R = os.path.join(os.path.dirname(__file__), '..')
src = next(p for p in (f'{R}/build/r/icon.png', f'{R}/build/r/d_icon.png') if os.path.exists(p))
os.makedirs(f'{R}/app/src/main/res/drawable-nodpi', exist_ok=True)
Image.open(src).convert('RGB').resize((432, 432), Image.LANCZOS).save(f'{R}/app/src/main/res/drawable-nodpi/ic_bg.png'); print(src)
