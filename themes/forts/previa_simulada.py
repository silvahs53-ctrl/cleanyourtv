import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1280, 720
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def f(s, b=False): return ImageFont.truetype(FB if b else F, s)
APPS = [("Netflix", (229, 9, 20)), ("YouTube", (255, 0, 0)), ("Globoplay", (250, 70, 22)), ("Prime", (0, 168, 225)), ("Câmeras", (245, 197, 24))]


def rr(d, box, r, fill=None, outline=None, width=1):
    x0, y0, x1, y1 = box
    if fill is not None:
        d.rectangle((x0 + r, y0, x1 - r, y1), fill=fill); d.rectangle((x0, y0 + r, x0 + r - 1, y1 - r), fill=fill); d.rectangle((x1 - r + 1, y0 + r, x1, y1 - r), fill=fill)
        for cx, cy, a in ((x0, y0, 180), (x1 - 2 * r, y0, 270), (x1 - 2 * r, y1 - 2 * r, 0), (x0, y1 - 2 * r, 90)):
            d.pieslice((cx, cy, cx + 2 * r, cy + 2 * r), a, a + 90, fill=fill)
    if outline is not None:
        d.line((x0 + r, y0, x1 - r, y0), fill=outline, width=width); d.line((x0 + r, y1, x1 - r, y1), fill=outline, width=width)
        d.line((x0, y0 + r, x0, y1 - r), fill=outline, width=width); d.line((x1, y0 + r, x1, y1 - r), fill=outline, width=width)
        for cx, cy, a in ((x0, y0, 180), (x1 - 2 * r, y0, 270), (x1 - 2 * r, y1 - 2 * r, 0), (x0, y1 - 2 * r, 90)):
            d.arc((cx, cy, cx + 2 * r, cy + 2 * r), a, a + 90, fill=outline, width=width)

def mock(wall, bg, out, *, greeting="BOA TARDE, FORTS", band=True, glass=True, rim_gold=False, cinema=False, stats=False, dim=0, title=True):
    img = Image.open(wall).convert("RGB").resize((W, H)) if wall else Image.new("RGB", (W, H), bg)
    if dim: img = Image.blend(img, Image.new("RGB", (W, H), (0, 0, 0)), dim / 100)
    if cinema:
        top = Image.new("RGB", (W, 380), APPS[0][1]); g = Image.linear_gradient("L").resize((W, 380)).point(lambda v: 255 - int(v * .9))
        img.paste(Image.composite(top, img.crop((0, 0, W, 380)), g.point(lambda v: int(v * .45))), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    if greeting: d.text((60, 40), greeting, font=f(16, True), fill=(200, 200, 200))
    d.text((60, 62), "14:30", font=f(54), fill="white")
    d.text((240, 88), "qui., 11 dez.", font=f(18), fill=(170, 170, 170))
    if stats: d.text((60, 130), "CPU 12%  ·  RAM 1,1 GB livre  ·  9 GB livres", font=f(14), fill=(160, 160, 160))
    for i in range(3):
        x = W - 70 - i * 56; d.ellipse((x - 20, 52, x + 20, 92), fill=(255, 255, 255, 40), outline=(255, 255, 255, 90))
    if title: d.text((60, 400 if not cinema else 300), "Netflix", font=f(44, True), fill="white")
    y0 = 480; tw, th, gap = 190, 107, 26; x0 = (W - (5 * tw + 4 * gap)) // 2
    if band:
        rr(d, (x0 - 24, y0 - 20, x0 + 5 * tw + 4 * gap + 24, y0 + th + 20), 28, fill=(255, 255, 255, 28 if glass else 0), outline=(255, 255, 255, 50))
    for i, (n, c) in enumerate(APPS):
        x = x0 + i * (tw + gap)
        rr(d, (x, y0, x + tw, y0 + th), 16, fill=c + (255,))
        d.text((x + tw // 2, y0 + th // 2), n, font=f(22, True), fill="white" if n != "Câmeras" else (26, 20, 6), anchor="mm")
    x = x0
    rr(d, (x - 6, y0 - 6, x + tw + 6, y0 + th + 6), 20, outline=(245, 197, 24) if rim_gold else (255, 255, 255), width=4)
    for r in range(2):
        for i in range(5):
            xx = x0 + i * (tw + gap); yy = y0 + th + 50 + r * (th + 26)
            rr(d, (xx, yy, xx + tw, yy + th), 16, fill=(60, 66, 80, 200))
    img.save(out, quality=84)

S = "/tmp/claude-1000/s/666135038187/scratchpad/"
mock("forts/wallpaper.jpg", None, "forts/screenshot.jpg", rim_gold=False)
mock("forts-central/wallpaper.jpg", None, "forts-central/screenshot.jpg", greeting="BOA TARDE, CENTRAL FORTS", glass=False, rim_gold=False, stats=True)
mock(None, (0, 0, 0), "forts-oled/screenshot.jpg", greeting=None, band=False, title=False)
mock("forts-cinema/wallpaper.jpg", None, "forts-cinema/screenshot.jpg", cinema=True, dim=35)
sheet = Image.new("RGB", (1280 * 2 + 30, 720 * 2 + 150), (11, 14, 21)); d = ImageDraw.Draw(sheet)
for k, (t, name) in enumerate([("forts", "1. Escudo Forts"), ("forts-central", "2. Central de monitoramento"), ("forts-cinema", "3. Cinema dourado"), ("forts-oled", "4. Preto OLED discreto")]):
    x, y = (k % 2) * 1310, (k // 2) * 795
    sheet.paste(Image.open(f"{t}/screenshot.jpg"), (x, y + 70)); d.text((x + 10, y + 15), name, font=f(40, True), fill=(245, 197, 24))
sheet.resize((sheet.width // 2, sheet.height // 2), Image.LANCZOS).save(S + "opcoes-forts.jpg", quality=85)
