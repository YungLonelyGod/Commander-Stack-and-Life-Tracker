# Generates the launcher icon artwork that @capacitor/assets turns into Android icons.
from PIL import Image, ImageDraw
import math, os
os.makedirs('assets', exist_ok=True)

def art(S, scale, bg):
    im = Image.new('RGBA', (S, S), bg); d = ImageDraw.Draw(im)
    w = int(S * scale); m = (S - w) // 2; g = int(S * 0.022); cw = (w - g) // 2; r = int(cw * 0.28)
    cols = ['#ffc400', '#ff0048', '#4150ff', '#f997ff']
    pos = [(m, m), (m + cw + g, m), (m + cw + g, m + cw + g), (m, m + cw + g)]
    for c, (x, y) in zip(cols, pos):
        d.rounded_rectangle([x, y, x + cw, y + cw], r, fill=c)
    cx = cy = S // 2; R = int(S * scale * 0.155)
    hexp = lambda k: [(cx + k * math.sin(math.radians(a)), cy - k * math.cos(math.radians(a))) for a in range(0, 360, 60)]
    d.polygon(hexp(R + 14), fill='#d9d2ff'); d.polygon(hexp(R), fill='#000000')
    bw, bh = int(R * 0.9), int(R * 0.12)
    for dy in (-int(R * .33), 0, int(R * .33)):
        d.rounded_rectangle([cx - bw // 2, cy + dy - bh // 2, cx + bw // 2, cy + dy + bh // 2], bh // 2, fill='#ffffff')
    return im

art(1024, 0.96, '#000000').save('assets/icon-only.png')
art(1024, 0.60, (0, 0, 0, 0)).save('assets/icon-foreground.png')
Image.new('RGBA', (1024, 1024), '#000000').save('assets/icon-background.png')
print('icons written')
