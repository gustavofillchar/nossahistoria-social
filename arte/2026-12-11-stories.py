import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-11-stories"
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


# 1. aviso do post novo (Europa no fim do ano)
im = base("londres-inverno-1.jpg", (0.5, 0.5))
pill(im, "Post novo", y=TOP + 4)
yb, hb = text(im, (M, 1560), "Transporte, museus, reservas e fogos: 5 avisos para pôr no roteiro. Vá ao feed e salve.",
              size=44, fill=WHITE, maxw=920, anchor_bottom=True)
headline(im, (M, yb - 28), [("Europa no", WHITE), ("fim do ano?", YELLOW)], size=110, anchor_bottom=True)
pill(im, "Veja no feed", right=False, y=1610, dark=True, fill=ORANGE + (255,), outline=False, size=34)
save(im, OUT + f"{SLUG}-01.png")

# 2. destino no Brasil: Natal Luz de Gramado
im = base("gramado-1.jpg", (0.5, 0.45), bottom=0.5)
reforco = Image.new("RGBA", (1080, H), (0, 0, 0, 0))
rd = ImageDraw.Draw(reforco)
for yy in range(1000, H):
    rd.line([(0, yy), (1080, yy)], fill=(5, 10, 30, int(130 * min(1, (yy - 1000) / 250))))
im = Image.alpha_composite(im, reforco)
pill(im, "Destino no Brasil", y=TOP + 4)
yb, hb = text(im, (M, 1560), "De graça: o Despertar das Luzes, todo dia às 20h, em frente ao Palácio dos Festivais.",
              size=44, fill=WHITE, maxw=920, anchor_bottom=True)
headline(im, (M, yb - 28), [("Natal Luz de Gramado", WHITE), ("vai até 17 de janeiro.", YELLOW)], size=88, anchor_bottom=True)
pill(im, "Mande para quem iria com você", right=False, y=1610, dark=True, fill=ORANGE + (255,), outline=False, size=34)
save(im, OUT + f"{SLUG}-02.png")

# 3. dica: foto da mala
im = topo_claro("mala-viagem-1.jpg", (0.5, 0.5))
pill(im, "Dica de viagem", y=TOP + 4, fill=(1, 15, 73, 150), outline=False)
headline(im, (M, 960), [("Tire uma foto", NAVY), ("da mala.", ORANGE)], size=96)
cy0, cy1 = 1210, 1480
card(im, (M, cy0, 1080 - M, cy1), radius=40, fill=WHITE)
d = ImageDraw.Draw(im)
d.text((M + 44, cy0 + 44), "ANTES DE DESPACHAR", font=font(700, 28), fill=ORANGE)
text(im, (M + 44, cy0 + 96), "Por fora e por dentro. Se a mala atrasar ou sumir, a foto ajuda a descrever como ela é e o que tinha nela.",
     weight=500, size=40, fill=NAVY, maxw=936 - 88, lh=1.3)
save(im, OUT + f"{SLUG}-03.png")

# 4. isso ou aquilo: Atacama ou Bariloche
im = canvas(H)
top = scrim(photo(FOT + "atacama-2.jpg", (1080, 960), (0.5, 0.45)), top=0.35, bottom=0.01, top_strength=0.55)
bot = photo(FOT + "bariloche-2.jpg", (1080, 960), (0.5, 0.5))
im.alpha_composite(top, (0, 0))
im.alpha_composite(bot, (0, 960))
logo(im, y=TOP)
pill(im, "Isso ou aquilo?", y=TOP + 4)
d = ImageDraw.Draw(im)
for (lbl, yy) in [("Deserto do Atacama", 780), ("Lagos de Bariloche", 1060)]:
    f = font(800, 56)
    tw = d.textlength(lbl, font=f)
    card(im, (M, yy, M + tw + 72, yy + 110), radius=55, fill=WHITE, shadow=True)
    d = ImageDraw.Draw(im)
    d.text((M + 36, yy + 55), lbl, font=f, fill=NAVY, anchor="lm")
cx = 1080 - M - 70
d.ellipse((cx - 70, 960 - 70, cx + 70, 960 + 70), fill=ORANGE)
d.text((cx, 960), "ou", font=font(800, 56), fill=WHITE, anchor="mm")
pill(im, "Vote no direct", right=False, y=1640, dark=True, fill=ORANGE + (255,), outline=False, size=34)
save(im, OUT + f"{SLUG}-04.png")

# 5. plano grátis: quanto vai custar
im = topo_claro("planejar-viagem-1.jpg", None, shade=140, box=(640, 300, 1600, 1189))
pill(im, "Grátis, sem cartão", y=TOP + 4)
headline(im, (M, 960), [("Quanto vai custar?", NAVY), ("Saiba antes de ir.", ORANGE)], size=96)
items = ["Monte a viagem do seu jeito, dia a dia",
         "Veja quanto a viagem vai custar",
         "Use a checklist para não esquecer nada",
         "Mande o link para quem vai junto"]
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
