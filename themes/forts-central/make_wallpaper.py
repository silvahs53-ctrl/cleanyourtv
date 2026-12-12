"""Papel de parede "central de monitoramento" do tema forts-central: grade fina e radar dourado sobre azul-noite.

Uso: python3 -I themes/forts-central/make_wallpaper.py <logo circular transparente>
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

W, H = 1920, 1080
BG = (11, 14, 21)
GOLD = (245, 197, 24)


def main(logo_path):
    out = Path(__file__).with_name("wallpaper.jpg")
    img = Image.new("RGB", (W, H), BG)
    layer = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(layer)
    for x in range(0, W, 80):
        d.line((x, 0, x, H), fill=14)
    for y in range(0, H, 80):
        d.line((0, y, W, y), fill=14)
    cx, cy = 1540, 380
    for r in (120, 220, 320, 420, 520):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=40, width=2)
    d.line((cx - 560, cy, cx + 560, cy), fill=30, width=2)
    d.line((cx, cy - 560, cx, cy + 560), fill=30, width=2)
    sweep = Image.new("L", (W, H), 0)
    sd = ImageDraw.Draw(sweep)
    for i in range(60):
        sd.pieslice((cx - 520, cy - 520, cx + 520, cy + 520), 200 + i, 201 + i, fill=int(70 * i / 60))
    layer = Image.composite(Image.new("L", (W, H), 255), layer, sweep.filter(ImageFilter.GaussianBlur(3)))
    layer = layer.point(lambda v: min(v, 90))
    img = Image.composite(Image.new("RGB", (W, H), GOLD), img, layer)
    shade = Image.linear_gradient("L").resize((W, H)).point(lambda v: int(max(0, v - 120) * 1.4))
    img = Image.composite(Image.new("RGB", (W, H), BG), img, shade)
    logo = Image.open(logo_path).convert("RGBA")
    logo.thumbnail((260, 260), Image.LANCZOS)
    logo.putalpha(logo.split()[3].point(lambda v: int(v * 0.8)))
    img.paste(logo, (cx - logo.width // 2, cy - logo.height // 2), logo)
    img.save(out, "JPEG", quality=85, optimize=True, progressive=True)
    print(out, out.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main(sys.argv[1])
