import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-19-stories"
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




# 1. aviso do post novo (Santiago)
im = base("cajon-maipo-2.jpg", (0.5, 0.5))
pill(im, "Post novo", y=TOP + 4)
yb, hb = text(im, (M, 1560), "Valparaíso, Viña del Mar e Cajón del Maipo, voltando pra dormir na capital.",
              size=44, fill=WHITE, maxw=920, anchor_bottom=True)
headline(im, (M, yb - 28), [("Santiago:", WHITE), ("3 passeios de um dia.", YELLOW)], size=82, anchor_bottom=True)
pill(im, "Novo no feed", right=False, y=1610, dark=True, fill=ORANGE + (255,), outline=False, size=34)
save(im, OUT + f"{SLUG}-01.png")

# 2. destino no Brasil: Ilha Grande
im = base("ilha-grande-1.jpg", (0.5, 0.5), bottom=0.62)
pill(im, "Destino no Brasil", y=TOP + 4)
yb, hb = text(im, (M, 1600), "Na Ilha Grande, no Rio de Janeiro, carro não entra. O barco sai de Angra dos Reis ou de Conceição de Jacareí, e na ilha tudo se faz a pé, por trilha ou de barco.",
              size=40, fill=WHITE, maxw=930, anchor_bottom=True)
headline(im, (M, yb - 28), [("Uma ilha", WHITE), ("sem carros.", YELLOW)], size=96, anchor_bottom=True)
pill(im, "Guarde para o verão", right=False, y=1650, dark=True, fill=ORANGE + (255,), outline=False, size=34)
save(im, OUT + f"{SLUG}-02.png")

# 3. Europa: réveillon em Lisboa
im = topo_claro("lisboa-comercio-2.jpg", (0.5, 0.5))
pill(im, "Destino na Europa", y=TOP + 4, fill=(1, 15, 73, 150), outline=False)
headline(im, (M, 880), [("Réveillon em Lisboa,", NAVY), ("de graça.", ORANGE)], size=80)
cy0 = 1100
lista = [("Onde", "Praça do Comércio"), ("Entrada", "livre"), ("Começa", "21h30"), ("Antes da meia-noite", "300 drones"), ("Na virada", "fogos sobre o Tejo")]
RH = 72
cy1 = cy0 + 96 + len(lista) * RH + 20
card(im, (M, cy0, 1080 - M, cy1), radius=40, fill=WHITE)
d = ImageDraw.Draw(im)
d.text((M + 44, cy0 + 44), "31 DE DEZEMBRO", font=font(700, 28), fill=ORANGE)
for k, (a, b) in enumerate(lista):
    yy = cy0 + 96 + k * RH
    d.text((M + 44, yy + RH / 2), a, font=font(800, 38), fill=NAVY, anchor="lm")
    d.text((1080 - M - 44, yy + RH / 2), b, font=font(500, 36), fill=MUTED, anchor="rm")
yb, hb = text(im, (M, cy1 + 36), "A festa é ao ar livre, à beira do rio.", weight=600, size=38, fill=NAVY, maxw=936, lh=1.3)
print("fim 3", yb + hb)
save(im, OUT + f"{SLUG}-03.png")

# 4. dica: documentos no celular
im = topo_claro("mapa-viagem-3.jpg", (0.5, 0.5), shade=150)
pill(im, "Dica de viagem", y=TOP + 4, fill=(1, 15, 73, 150), outline=False)
headline(im, (M, 900), [("Antes de sair de casa,", NAVY), ("fotografe os documentos.", ORANGE)], size=74)
items = ["Passaporte ou RG, nas duas faces",
         "Uma cópia no celular e outra numa pasta online",
         "Se o documento sumir, os dados estão à mão"]
y = 1180
for s_ in items:
    d = ImageDraw.Draw(im)
    d.ellipse((M, y + 6, M + 40, y + 46), fill=ORANGE)
    d.line([(M + 11, y + 27), (M + 18, y + 34), (M + 30, y + 19)], fill=WHITE, width=5, joint="curve")
    yb, hb = text(im, (M + 68, y), s_, weight=600, size=42, fill=NAVY, maxw=936 - 68, lh=1.22)
    y = yb + hb + 40
pill(im, "Manda pra quem vai viajar", right=False, y=y + 20, dark=True, fill=ORANGE + (255,), outline=False, size=36)
print("fim 4", y + 20 + 70)
save(im, OUT + f"{SLUG}-04.png")

# 5. roteiro dia a dia no destravel
im = topo_claro("mapa-viagem-2.jpg", (0.5, 0.5), shade=150)
pill(im, "No destravel", y=TOP + 4, fill=(1, 15, 73, 150), outline=False)
headline(im, (M, 960), [("Cada dia da viagem", NAVY), ("com o seu plano.", ORANGE)], size=84)
items = ["O que fazer em cada dia, na ordem",
         "Os passeios que você já reservou no dia certo",
         "Quem vai junto acompanha pelo link"]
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
