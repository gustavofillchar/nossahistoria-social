import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-18-stories"
OUT = os.path.join(REPO, "posts", SLUG, "")
os.makedirs(OUT, exist_ok=True)
H = 1920
TOP = 210
YELLOW = (255, 200, 87)


def base(f, focus=(0.5, 0.5), bottom=0.6):
    im = scrim(photo(FOT + f, (1080, H), focus), top=0.22, bottom=bottom, strength=0.9, top_strength=0.5)
    logo(im, y=TOP)
    return im



def topo_claro(f, focus, FH=1000, shade=190, box=None):
    im = canvas(H)
    if box:
        ph = Image.open(FOT + f).convert("RGBA").crop(box).resize((1080, FH), Image.LANCZOS)
    else:
        ph = photo(FOT + f, (1080, FH), focus)
    fade = Image.new("RGBA", (1080, FH), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fade)
    for yy in range(FH):
        a_ = int(255 * max(0, (yy - 600) / 400) ** 1.3)
        fd.line([(0, yy), (1080, yy)], fill=LIGHT + (a_,))
    for yy in range(380):
        fd.line([(0, yy), (1080, yy)], fill=(5, 10, 30, max(int(shade * (1 - yy / 380)), 0)))
    im.alpha_composite(Image.alpha_composite(ph, fade), (0, 0))
    logo(im, y=TOP)
    return im




# 1. aviso do post novo (Europa)
im = base("madrid-centro-3.jpg", (0.5, 0.5))
pill(im, "Post novo", y=TOP + 4)
yb, hb = text(im, (M, 1560), "Foto e digitais na fronteira, a conta dos 90 dias e a autorização para Londres.",
              size=44, fill=WHITE, maxw=920, anchor_bottom=True)
headline(im, (M, yb - 28), [("Europa:", WHITE), ("o que mudou na entrada.", YELLOW)], size=82, anchor_bottom=True)
pill(im, "Novo no feed", right=False, y=1610, dark=True, fill=ORANGE + (255,), outline=False, size=34)
save(im, OUT + f"{SLUG}-01.png")

# 2. destino na Europa: Toledo
im = base("toledo-espanha-2.jpg", (0.5, 0.5), bottom=0.62)
pill(im, "Destino na Europa", y=TOP + 4)
yb, hb = text(im, (M, 1600), "De Madri, o trem rápido leva cerca de meia hora. A cidade antiga fica no alto, com o rio Tejo em volta.",
              size=42, fill=WHITE, maxw=930, anchor_bottom=True)
headline(im, (M, yb - 28), [("Toledo cabe", WHITE), ("num dia.", YELLOW)], size=96, anchor_bottom=True)
pill(im, "Guarde para Madri", right=False, y=1650, dark=True, fill=ORANGE + (255,), outline=False, size=34)
save(im, OUT + f"{SLUG}-02.png")

# 3. dica: moedas na Europa
im = topo_claro("cidade-europa-3.jpg", (0.5, 0.5))
pill(im, "Dica de viagem", y=TOP + 4, fill=(1, 15, 73, 150), outline=False)
headline(im, (M, 880), [("Nem toda a Europa", NAVY), ("usa euro.", ORANGE)], size=80)
cy0 = 1100
lista = [("Reino Unido", "libra"), ("Suíça", "franco"), ("República Tcheca", "coroa"), ("Hungria", "forint"), ("Dinamarca", "coroa")]
RH = 72
cy1 = cy0 + 96 + len(lista) * RH + 20
card(im, (M, cy0, 1080 - M, cy1), radius=40, fill=WHITE)
d = ImageDraw.Draw(im)
d.text((M + 44, cy0 + 44), "MOEDA PRÓPRIA", font=font(700, 28), fill=ORANGE)
for k, (a, b) in enumerate(lista):
    yy = cy0 + 96 + k * RH
    d.text((M + 44, yy + RH / 2), a, font=font(800, 38), fill=NAVY, anchor="lm")
    d.text((1080 - M - 44, yy + RH / 2), b, font=font(500, 36), fill=MUTED, anchor="rm")
yb, hb = text(im, (M, cy1 + 36), "A Bulgária passou a usar o euro em 2026.", weight=600, size=38, fill=NAVY, maxw=936, lh=1.3)
print("fim 3", yb + hb)
save(im, OUT + f"{SLUG}-03.png")

# 4. isso ou aquilo: Lisboa ou Madri
im = canvas(H)
top = scrim(photo(FOT + "alfama-lisboa-1.jpg", (1080, 960), (0.5, 0.5)), top=0.35, bottom=0.01, top_strength=0.55)
bot = photo(FOT + "madrid-centro-2.jpg", (1080, 960), (0.5, 0.55))
im.alpha_composite(top, (0, 0))
im.alpha_composite(bot, (0, 960))
logo(im, y=TOP)
pill(im, "Isso ou aquilo?", y=TOP + 4)
d = ImageDraw.Draw(im)
for (lbl, yy) in [("Lisboa", 780), ("Madri", 1060)]:
    f = font(800, 56)
    tw = d.textlength(lbl, font=f)
    card(im, (M, yy, M + tw + 72, yy + 110), radius=55, fill=WHITE, shadow=True)
    d = ImageDraw.Draw(im)
    d.text((M + 36, yy + 55), lbl, font=f, fill=NAVY, anchor="lm")
cx = 1080 - M - 70
d.ellipse((cx - 70, 960 - 70, cx + 70, 960 + 70), fill=ORANGE)
d.text((cx, 960), "ou", font=font(800, 56), fill=WHITE, anchor="mm")
pill(im, "Responde no direct", right=False, y=1640, dark=True, fill=ORANGE + (255,), outline=False, size=34)
save(im, OUT + f"{SLUG}-04.png")

# 5. custo da viagem no destravel
im = topo_claro("aviao-janela-1.jpg", (0.5, 0.5), shade=150)
pill(im, "No destravel", y=TOP + 4, fill=(1, 15, 73, 150), outline=False)
headline(im, (M, 960), [("Antes de embarcar,", NAVY), ("a conta da viagem.", ORANGE)], size=84)
items = ["Passagem, hospedagem e passeios no mesmo lugar",
         "O total da viagem antes de ir",
         "Quem vai junto vê tudo pelo link"]
y = 1210
for s_ in items:
    d = ImageDraw.Draw(im)
    d.ellipse((M, y + 6, M + 40, y + 46), fill=ORANGE)
    d.line([(M + 11, y + 27), (M + 18, y + 34), (M + 30, y + 19)], fill=WHITE, width=5, joint="curve")
    yb, hb = text(im, (M + 68, y), s_, weight=600, size=42, fill=NAVY, maxw=936 - 68, lh=1.22)
    y = yb + hb + 40
pill(im, "Comece grátis: link na bio", right=False, y=y + 20, dark=True, fill=ORANGE + (255,), outline=False, size=36)
print("fim 5", y + 20 + 70)
save(im, OUT + f"{SLUG}-05.png")
print("ok")
