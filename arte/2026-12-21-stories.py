import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-21-stories"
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




# 1. aviso do post novo (Buenos Aires)
im = base("la-boca-3.jpg", (1.0, 0.5))
pill(im, "Post novo", y=TOP + 4)
yb, hb = text(im, (M, 1560), "Caminito, Recoleta e a feira de San Telmo, que só acontece aos domingos.",
              size=44, fill=WHITE, maxw=920, anchor_bottom=True)
headline(im, (M, yb - 28), [("Buenos Aires:", WHITE), ("3 programas clássicos.", YELLOW)], size=80, anchor_bottom=True)
pill(im, "Novo no feed", right=False, y=1610, dark=True, fill=ORANGE + (255,), outline=False, size=34)
save(im, OUT + f"{SLUG}-01.png")

# 2. EUA: réveillon na Times Square
im = topo_claro("liberty-harbor-2.jpg", (0.5, 0.3))
pill(im, "Destino nos EUA", y=TOP + 4, fill=(1, 15, 73, 150), outline=False)
headline(im, (M, 880), [("Réveillon na", NAVY), ("Times Square.", ORANGE)], size=80)
cy0 = 1100
lista = [("Ingresso", "não precisa, é grátis"), ("Área aberta", "a partir das 15h"), ("Banheiro", "não tem"), ("Mochila", "não entra"), ("Se sair", "perde o lugar")]
RH = 72
cy1 = cy0 + 96 + len(lista) * RH + 20
card(im, (M, cy0, 1080 - M, cy1), radius=40, fill=WHITE)
d = ImageDraw.Draw(im)
d.text((M + 44, cy0 + 44), "31 DE DEZEMBRO, NOVA YORK", font=font(700, 28), fill=ORANGE)
for k, (a, b) in enumerate(lista):
    yy = cy0 + 96 + k * RH
    d.text((M + 44, yy + RH / 2), a, font=font(800, 38), fill=NAVY, anchor="lm")
    d.text((1080 - M - 44, yy + RH / 2), b, font=font(500, 36), fill=MUTED, anchor="rm")
yb, hb = text(im, (M, cy1 + 36), "Coma antes e vá ao banheiro antes de chegar.", weight=600, size=38, fill=NAVY, maxw=936, lh=1.3)
print("fim 2", yb + hb)
save(im, OUT + f"{SLUG}-02.png")

# 3. dica: mapa offline
im = topo_claro("mapa-celular-1.jpg", (0.5, 0.5), shade=150)
pill(im, "Dica de viagem", y=TOP + 4, fill=(1, 15, 73, 150), outline=False)
headline(im, (M, 900), [("Baixe o mapa", NAVY), ("antes de sair do hotel.", ORANGE)], size=76)
items = ["Com o mapa salvo no celular, ele funciona sem internet",
         "Ajuda quando o sinal cai ou o pacote de dados acaba",
         "Salve os endereços dos passeios do dia"]
y = 1180
for s_ in items:
    d = ImageDraw.Draw(im)
    d.ellipse((M, y + 6, M + 40, y + 46), fill=ORANGE)
    d.line([(M + 11, y + 27), (M + 18, y + 34), (M + 30, y + 19)], fill=WHITE, width=5, joint="curve")
    yb, hb = text(im, (M + 68, y), s_, weight=600, size=42, fill=NAVY, maxw=936 - 68, lh=1.22)
    y = yb + hb + 40
pill(im, "Manda pra quem vai viajar", right=False, y=y + 20, dark=True, fill=ORANGE + (255,), outline=False, size=36)
print("fim 3", y + 20 + 70)
save(im, OUT + f"{SLUG}-03.png")

# 4. isso ou aquilo: réveillon na praia ou na cidade
im = canvas(H)
top = scrim(photo(FOT + "miami-praia-2.jpg", (1080, 960), (0.5, 0.5)), top=0.35, bottom=0.01, top_strength=0.55)
bot = photo(FOT + "madrid-centro-2.jpg", (1080, 960), (0.5, 0.55))
im.alpha_composite(top, (0, 0))
im.alpha_composite(bot, (0, 960))
logo(im, y=TOP)
pill(im, "Réveillon: isso ou aquilo?", y=TOP + 4)
d = ImageDraw.Draw(im)
for (lbl, yy) in [("Na praia", 780), ("Na cidade", 1060)]:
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

# 5. viagem em grupo no destravel
im = topo_claro("amigos-viagem-1.jpg", (0.5, 0.45), shade=150)
pill(im, "No destravel", y=TOP + 4, fill=(1, 15, 73, 150), outline=False)
headline(im, (M, 960), [("Viagem em grupo", NAVY), ("sem mil mensagens.", ORANGE)], size=84)
items = ["Um roteiro só, com todos os dias da viagem",
         "Quem vai junto abre pelo link e vê tudo",
         "Mudou um passeio? Todo mundo vê na hora"]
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
