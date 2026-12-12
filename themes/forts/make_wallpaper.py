"""Desenha o papel de parede do tema Forts (1920x1080) com as cores do fortssistemas.com.br.

Uso: python3 -I themes/forts/make_wallpaper.py <logo.png transparente>
Gera wallpaper.jpg ao lado deste arquivo.
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

W, H = 1920, 1080
BG = (11, 14, 21)          # --bg  #0b0e15
SURFACE = (20, 26, 38)     # --surface #141a26
GOLD = (245, 197, 24)      # --gold #f5c518
GOLD_DEEP = (217, 151, 11) # --gold-deep #d9970b


def main(logo_path: str) -> None:
    out = Path(__file__).with_name("wallpaper.jpg")
    img = Image.new("RGB", (W, H), BG)

    # Gradiente vertical: um pouco mais claro no meio, escuro em cima (relógio) e embaixo (dock).
    px = img.load()
    for y in range(H):
        t = math.sin(math.pi * y / H) ** 2
        c = tuple(int(BG[i] + (SURFACE[i] - BG[i]) * t * 0.9) for i in range(3))
        for x in range(W):
            px[x, y] = c

    # Brilho dourado suave atrás do escudo.
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse((1180, 80, 1940, 780), fill=70)
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    img = Image.composite(Image.new("RGB", (W, H), GOLD_DEEP), img, glow)

    # Linha do horizonte dourada, fina, acima do dock.
    line = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(line)
    for i, a in enumerate((90, 40, 15)):
        d.line((0, 640 + i, W, 640 + i), fill=a)
    fade = Image.linear_gradient("L").rotate(90, expand=True).resize((W, H))
    mask = Image.new("L", (W, H), 0)
    mask.paste(line, (0, 0), Image.eval(fade, lambda v: int(255 * math.sin(math.pi * v / 255))))
    img = Image.composite(Image.new("RGB", (W, H), GOLD), img, mask)

    # Escudo da Forts à direita, entre o relógio e o dock, semitransparente.
    logo = Image.open(logo_path).convert("RGBA")
    logo.thumbnail((470, 470), Image.LANCZOS)
    r, g, b, a = logo.split()
    a = a.point(lambda v: int(v * 0.55))
    logo.putalpha(a)
    img.paste(logo, (1560 - logo.width // 2, 360 - logo.height // 2), logo)

    img.save(out, "JPEG", quality=85, optimize=True, progressive=True)
    print(out, out.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main(sys.argv[1])
