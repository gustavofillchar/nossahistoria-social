import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-18-maragogi-mare"
OUT = os.path.join(REPO, "posts", SLUG, "")
os.makedirs(OUT, exist_ok=True)

im = canvas()
FH = 540
ph = photo(FOT + "maragogi-gales-3.jpg", (1080, FH), (0.5, 0.45))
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
pill(im, "Destino no Brasil")
yb, hb = headline(im, (M, FH - 120), [("Maragogi:", NAVY), ("a maré decide o passeio.", ORANGE)], size=70, lh=1.06)
yb, hb = text(im, (M, yb + hb + 16), "As piscinas naturais aparecem na maré baixa, a cerca de 6 km da costa de Alagoas.",
              weight=500, size=32, fill=MUTED, maxw=936, lh=1.3)

rows = [("Saída do barco", "na maré baixa, muda todo dia"),
        ("Galés", "até 28 barcos por dia"),
        ("Corais", "não pise nem toque"),
        ("Peixes", "não dê comida"),
        ("Melhor época", "dezembro a fevereiro")]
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
yb, hb = text(im, (M, cy1 + 28), "Fica a cerca de 130 km de Maceió e 140 km do Recife, umas 2h30 de carro.",
              weight=600, size=30, fill=NAVY, maxw=936, lh=1.3)
pill(im, "Manda pra quem vai pro Nordeste", right=False, y=yb + hb + 22, dark=True, fill=ORANGE + (255,), outline=False, size=30)
print("fim", yb + hb + 22 + 60)
save(im, OUT + f"{SLUG}-01.png")
