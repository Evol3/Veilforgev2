#!/usr/bin/env python3
"""Cuts the painted rarity frames off their green ground and saves them for the game.
   python3 tools/cardframes.py <folder with frame_r.png ... frame_lr.png>      writes dist/art/frames.js"""
import base64, io, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
OUT = Path(__file__).resolve().parent.parent / 'dist/art/frames.js'
pics = {}
for r in ['r', 'sr', 'ssr', 'ur', 'lr']:
    p = np.asarray(Image.open(Path(sys.argv[1]) / f'frame_{r}.png').convert('RGB')).astype(np.float32)
    # how green a pixel is beyond its red and blue says how much of the ground shows through
    clear = np.clip((p[..., 1] - np.maximum(p[..., 0], p[..., 2])) / 255, 0, 1)
    a = np.where(clear < .06, 1, np.clip(1 - clear, 0, 1))[..., None]
    c = np.clip((p - (1 - a) * np.array([0, 255, 0], np.float32)) / np.maximum(a, .02), 0, 255)
    img = Image.fromarray(np.dstack([c, a[..., 0] * 255]).astype(np.uint8), 'RGBA')
    b = io.BytesIO()
    img.resize((512, 768), Image.LANCZOS).save(b, 'WEBP', quality=88, method=6)
    pics[r.upper()] = 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()
OUT.write_text('ART.fr=' + json.dumps(pics))
print(OUT.stat().st_size // 1024, 'KB')
