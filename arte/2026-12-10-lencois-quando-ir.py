import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-10-lencois-quando-ir"
OUT = os.path.join(REPO, "posts", SLUG, "")
os.makedirs(OUT, exist_ok=True)
CHUVA = (214, 230, 245)
SECA = (231, 226, 214)

im = canvas()
FH = 720
ph = photo(FOT + "lencois-maranhenses-1.jpg", (1080, FH), (0.5, 0.62))
fade = Image.new("RGBA", ph.size, (0, 0, 0, 0))
fd = ImageDraw.Draw(fade)
for yy in range(FH):
    a = int(140 * max(0, 1 - yy / 240))
    fd.line([(0, yy), (1080, yy)], fill=(5, 10, 30, a))
    b = int(255 * max(0, (yy - 520) / 200) ** 1.4)
    if b:
        fd.line([(0, yy), (1080, yy)], fill=LIGHT + (b,))
im.alpha_composite(Image.alpha_composite(ph, fade), (0, 0))
logo(im, white=True)
pill(im, "Lençóis Maranhenses")
yb, hb = headline(im, (M, 600), [("Quer ver as lagoas cheias?", NAVY), ("Vá de junho a agosto.", ORANGE)], size=68, lh=1.08)

# calendário de 12 meses
meses = "JFMAMJJASOND"
cor = [CHUVA] * 5 + [ORANGE] * 3 + [PEACH] + [SECA] * 3
y0 = yb + hb + 36
w, g = 70, 8
d = ImageDraw.Draw(im)
for i, m in enumerate(meses):
    x = M + i * (w + g)
    d.rounded_rectangle((x, y0, x + w, y0 + 96), radius=20, fill=cor[i])
    d.text((x + w / 2, y0 + 48), m, font=font(800, 38), fill=WHITE if cor[i] == ORANGE else NAVY, anchor="mm")
leg = [(CHUVA, "Janeiro a maio: época de chuva, as lagoas enchem"), (ORANGE, "Junho a agosto: lagoas cheias e dias de sol"),
       (PEACH, "Setembro: a água começa a baixar"), (SECA, "Outubro a dezembro: a maioria fica seca")]
ly = y0 + 124
for k, (c, s) in enumerate(leg):
    x = M
    yy = ly + k * 50
    d.rounded_rectangle((x, yy + 4, x + 30, yy + 34), radius=8, fill=c)
    d.text((x + 46, yy + 19), s, font=font(500, 29), fill=NAVY, anchor="lm")
fy = ly + 4 * 50 + 26
text(im, (M, fy), "Barreirinhas é a base com mais estrutura. Reserve uns 4 dias.", weight=600, size=32, fill=MUTED, maxw=936)
pill(im, "Salve para planejar 2027", right=False, y=fy + 62, dark=True, fill=ORANGE + (255,), outline=False, size=30)
print("fim", fy + 62 + 62)
save(im, OUT + f"{SLUG}-01.png")
