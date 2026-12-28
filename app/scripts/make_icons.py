# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(__file__), '..', 'icons')
os.makedirs(OUT, exist_ok=True)

for size in (192, 512):
    img = Image.new('RGBA', (size, size), (15, 61, 62, 255))
    d = ImageDraw.Draw(img)
    # faixa inferior sutil
    d.rectangle([0, int(size * 0.78), size, size], fill=(20, 89, 90, 255))
    # círculo de destaque
    r = int(size * 0.28)
    cx, cy = size // 2, int(size * 0.46)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 178, 103, 255))
    # check
    w = max(6, int(size * 0.055))
    p1 = (cx - int(r * 0.48), cy + int(r * 0.02))
    p2 = (cx - int(r * 0.12), cy + int(r * 0.36))
    p3 = (cx + int(r * 0.55), cy - int(r * 0.34))
    d.line([p1, p2, p3], fill=(15, 61, 62, 255), width=w, joint='curve')
    # texto
    try:
        font = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', int(size * 0.14))
    except Exception:
        font = ImageFont.load_default()
    d.text((cx, int(size * 0.86)), 'PCTO', fill=(255, 255, 255, 235), anchor='mm', font=font)
    img.save(os.path.join(OUT, f'icon-{size}.png'))

svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
  <rect width="512" height="512" rx="96" fill="#0f3d3e"/>
  <rect y="400" width="512" height="112" fill="#14595a"/>
  <circle cx="256" cy="236" r="144" fill="#f7b267"/>
  <path d="M186 240 L236 290 L336 180" fill="none" stroke="#0f3d3e" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="256" y="452" font-family="Arial, sans-serif" font-size="72" font-weight="700" fill="#ffffff" text-anchor="middle">PCTO</text>
</svg>'''
open(os.path.join(OUT, 'icon.svg'), 'w', encoding='utf-8').write(svg)
print('icons gerados em', OUT)
