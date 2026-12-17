import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-17-parques-eua-taxa"
OUT = os.path.join(REPO, "posts", SLUG, "")
os.makedirs(OUT, exist_ok=True)

im = canvas()
FH = 540
ph = photo(FOT + "yosemite-vale-1.jpg", (1080, FH), (0.5, 0.25))
fade = Image.new("RGBA", ph.size, (0, 0, 0, 0))
fd = ImageDraw.Draw(fade)
for yy in range(FH):
    a = int(140 * max(0, 1 - yy / 240))
    fd.line([(0, yy), (1080, yy)], fill=(5, 10, 30, a))
    b = int(255 * min(1, max(0, (yy - (FH - 260)) / 150)) ** 1.4)
    if b:
        fd.line([(0, yy), (1080, yy)], fill=LIGHT + (b,))
im.alpha_composite(Image.alpha_composite(ph, fade), (0, 0))
logo(im, white=True)
pill(im, "Destino nos EUA")
yb, hb = headline(im, (M, FH - 120), [("Parques dos EUA:", NAVY), ("estrangeiro paga mais.", ORANGE)], size=70, lh=1.06)
yb, hb = text(im, (M, yb + hb + 16), "Desde janeiro de 2026, quem não mora nos EUA paga uma taxa extra em 11 parques nacionais, além da entrada.",
              weight=500, size=32, fill=MUTED, maxw=936, lh=1.3)

rows = [("Taxa extra", "US$ 100 por pessoa"),
        ("Quem paga", "turista a partir de 16 anos"),
        ("Passe anual", "US$ 250, já cobre a taxa"),
        ("Dias grátis", "só para quem mora lá"),
        ("A partir de 2027", "excursão também paga a taxa")]
cy0 = yb + hb + 28
RH = 70
cy1 = cy0 + len(rows) * RH + 14
card(im, (M, cy0, 1080 - M, cy1), radius=36, fill=WHITE)
d = ImageDraw.Draw(im)
for k, (a, b) in enumerate(rows):
    yy = cy0 + 7 + k * RH
    mid = yy + RH / 2
    d.text((M + 36, mid), a, font=font(800, 31), fill=NAVY, anchor="lm")
    d.text((1080 - M - 36, mid), b, font=font(500, 29), fill=MUTED, anchor="rm")
    if k < len(rows) - 1:
        d.line([(M + 36, yy + RH), (1080 - M - 36, yy + RH)], fill=LINE, width=2)
yb, hb = text(im, (M, cy1 + 28), "Os 11: Yellowstone, Yosemite, Grand Canyon, Zion, Bryce Canyon, Glacier, Grand Teton, Rocky Mountain, Acadia, Everglades e Sequoia e Kings Canyon.",
              weight=600, size=30, fill=NAVY, maxw=936, lh=1.3)
pill(im, "Manda pra quem sonha com road trip nos EUA", right=False, y=yb + hb + 22, dark=True, fill=ORANGE + (255,), outline=False, size=30)
print("fim", yb + hb + 22 + 60)
save(im, OUT + f"{SLUG}-01.png")
