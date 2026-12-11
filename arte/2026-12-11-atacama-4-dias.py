import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-11-atacama-4-dias"
OUT = os.path.join(REPO, "posts", SLUG, "")
os.makedirs(OUT, exist_ok=True)

im = canvas()
FH = 580
ph = photo(FOT + "atacama-3.jpg", (1080, FH), (0.5, 0.28))
fade = Image.new("RGBA", ph.size, (0, 0, 0, 0))
fd = ImageDraw.Draw(fade)
for yy in range(FH):
    a = int(140 * max(0, 1 - yy / 240))
    fd.line([(0, yy), (1080, yy)], fill=(5, 10, 30, a))
    b = int(255 * max(0, (yy - 400) / 180) ** 1.4)
    if b:
        fd.line([(0, yy), (1080, yy)], fill=LIGHT + (b,))
im.alpha_composite(Image.alpha_composite(ph, fade), (0, 0))
logo(im, white=True)
pill(im, "Deserto do Atacama")
yb, hb = headline(im, (M, 455), [("Atacama em 4 dias,", NAVY), ("na ordem certa.", ORANGE)], size=72, lh=1.06)
yb, hb = text(im, (M, yb + hb + 18), "Comece pelo mais baixo e suba aos poucos. A altitude agradece.",
              weight=500, size=34, fill=MUTED, maxw=936, lh=1.3)

dias = [("Dia 1", "Chegada e Vale da Lua no fim da tarde", "2.500 m"),
        ("Dia 2", "Laguna Cejar e pôr do sol na Tebinquiche", "2.400 m"),
        ("Dia 3", "Lagunas Altiplânicas e Piedras Rojas", "4.200 m"),
        ("Dia 4", "Gêiseres del Tatio ao nascer do sol", "4.300 m")]
cy0 = yb + hb + 32
RH = 88
cy1 = cy0 + len(dias) * RH + 16
card(im, (M, cy0, 1080 - M, cy1), radius=36, fill=WHITE)
d = ImageDraw.Draw(im)
for k, (dia, oque, alt) in enumerate(dias):
    yy = cy0 + 8 + k * RH
    mid = yy + RH / 2
    d.text((M + 36, mid), dia, font=font(800, 32), fill=ORANGE, anchor="lm")
    d.text((M + 160, mid), oque, font=font(600, 29), fill=NAVY, anchor="lm")
    alta = alt.startswith("4")
    f = font(700, 24)
    tw = d.textlength(alt, font=f)
    x1 = 1080 - M - 30
    d.rounded_rectangle((x1 - tw - 28, mid - 22, x1, mid + 22), radius=22, fill=PEACH if alta else LIGHT)
    d.text((x1 - 14, mid), alt, font=f, fill=NAVY, anchor="rm")
    if k < len(dias) - 1:
        d.line([(M + 36, yy + RH), (1080 - M - 36, yy + RH)], fill=LINE, width=2)
fy = cy1 + 30
yb, hb = text(im, (M, fy), "Gêiseres: saída entre 4h e 5h da manhã, com muito frio. San Pedro fica a 1h30 do aeroporto de Calama.",
              weight=500, size=30, fill=MUTED, maxw=936, lh=1.3)
pill(im, "Salve para a sua viagem", right=False, y=yb + hb + 24, dark=True, fill=ORANGE + (255,), outline=False, size=30)
print("fim", yb + hb + 24 + 60)
save(im, OUT + f"{SLUG}-01.png")
