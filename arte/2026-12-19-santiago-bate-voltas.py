import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-19-santiago-bate-voltas"
OUT = os.path.join(REPO, "posts", SLUG, "")
os.makedirs(OUT, exist_ok=True)
YELLOW = (255, 200, 87)


def topo(f, focus, fh=560):
    im = canvas()
    ph = photo(FOT + f, (1080, fh), focus)
    sh = Image.new("RGBA", ph.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    for yy in range(fh):
        a = int(150 * max(0, 1 - yy / 220))
        sd.line([(0, yy), (1080, yy)], fill=(5, 10, 30, a))
    im.alpha_composite(Image.alpha_composite(ph, sh), (0, 0))
    logo(im, white=True)
    return im


def linhas(im, y0, rows, RH=84):
    y1 = y0 + len(rows) * RH + 16
    card(im, (M, y0, 1080 - M, y1), radius=36, fill=WHITE)
    d = ImageDraw.Draw(im)
    for k, (a, b) in enumerate(rows):
        yy = y0 + 8 + k * RH
        mid = yy + RH / 2
        d.text((M + 36, mid), a, font=font(800, 31), fill=NAVY, anchor="lm")
        d.text((1080 - M - 36, mid), b, font=font(500, 29), fill=MUTED, anchor="rm")
        if k < len(rows) - 1:
            d.line([(M + 36, yy + RH), (1080 - M - 36, yy + RH)], fill=LINE, width=2)
    return y1



# 1. capa
im = scrim(photo(FOT + "santiago-andes-3.jpg", (1080, 1350), (0.5, 0.5)), bottom=0.62)
logo(im)
pill(im, "Destino na América do Sul")
yb, hb = text(im, (M, 1190), "Valparaíso, Viña del Mar e Cajón del Maipo, voltando pra dormir na capital.",
              size=42, fill=WHITE, maxw=920, anchor_bottom=True)
headline(im, (M, yb - 28), [("Santiago:", WHITE), ("3 passeios de um dia.", YELLOW)], size=88, anchor_bottom=True)
save(im, OUT + f"{SLUG}-01.png")

slides = [
    ("valparaiso-ascensor-1.jpg", (0.5, 0.62), 600, "Valparaíso", "Casas coloridas nos morros e vista pro Pacífico.",
     [("Distância", "120 km, cerca de 1h30 de carro"), ("De ônibus", "quase 2 horas"), ("Centro histórico", "UNESCO desde 2003"),
      ("Elevadores", "sobem os morros há mais de 100 anos")],
     "Vá de tênis: a cidade é feita de ladeiras."),
    ("vina-del-mar-2.jpg", (0.5, 0.55), 600, "Viña del Mar", "Vizinha de Valparaíso, dá pra juntar as duas no mesmo dia.",
     [("Praias", "Caleta Abarca, Reñaca, Las Salinas"), ("Água", "gelada o ano todo"), ("Por quê", "corrente de Humboldt"),
      ("Mais cheia", "janeiro e fevereiro")],
     "Vá pelo sol e pela orla. Banho de mar é para os corajosos."),
    ("cajon-maipo-1.jpg", (0.5, 0.5), 560, "Cajón del Maipo", "Um vale nos Andes com rio, trilhas e termas.",
     [("San José de Maipo", "cerca de 1 hora de carro"), ("Embalse El Yeso", "lago turquesa, 2 a 3 horas"),
      ("Estrada", "de montanha, parte sem asfalto"), ("No inverno", "pode ter neve")],
     "Sem carro 4x4, o passeio guiado é o caminho mais simples."),
]
n = len(slides)
for k, (f, focus, fh, titulo, sub, rows, pratica) in enumerate(slides, start=1):
    im = topo(f, focus, fh)
    pill(im, f"{k} de {n}")
    yb, hb = headline(im, (M, fh + 50), [(titulo, NAVY)], size=70, lh=1.05)
    yb, hb = text(im, (M, yb + hb + 18), sub, weight=500, size=34, fill=MUTED, maxw=936, lh=1.3)
    y1 = linhas(im, yb + hb + 30, rows)
    yb, hb = text(im, (M, y1 + 30), pratica, weight=600, size=32, fill=NAVY, maxw=936, lh=1.3)
    print(k, "fim", yb + hb)
    save(im, OUT + f"{SLUG}-{k + 1:02d}.png")
# fechamento
im = canvas()
logo(im, white=False)
pill(im, "Salve para a viagem", dark=False)
headline(im, (M, 200), [("Santiago em 5 dias,", NAVY), ("com os passeios no lugar.", ORANGE)], size=70)
cx0, cy0, cx1 = M, 410, 1080 - M
rows = [("Dia 1", "chegada e Cerro San Cristóbal"), ("Dia 2", "Valparaíso e Viña del Mar"), ("Dia 3", "Cajón del Maipo e El Yeso"),
        ("Dia 4", "centro histórico e mercados"), ("Dia 5", "volta para casa")]
ph_h = 260
RH = 70
card(im, (cx0, cy0, cx1, cy0 + ph_h + len(rows) * RH + 24), radius=36)
ph = photo(FOT + "santiago-andes-1.jpg", (cx1 - cx0, ph_h), (0.5, 0.56))
grad = Image.new("RGBA", ph.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for yy in range(ph.height):
    a = int(210 * max(0, (yy - 60) / (ph.height - 60)))
    gd.line([(0, yy), (ph.width, yy)], fill=(5, 10, 30, a))
ph = Image.alpha_composite(ph, grad)
paste_round(im, ph, (cx0, cy0))
d = ImageDraw.Draw(im)
d.text((cx0 + 36, cy0 + 142), "Roteiro da viagem", font=font(800, 46), fill=WHITE)
d.text((cx0 + 36, cy0 + 224), "Santiago · 5 dias · 2 pessoas", font=font(500, 30), fill=WHITE, anchor="lm")
for k, (a, b) in enumerate(rows):
    yy = cy0 + ph_h + 18 + k * RH
    d.text((cx0 + 36, yy + 30), a, font=font(800, 31), fill=NAVY, anchor="lm")
    d.text((cx1 - 36, yy + 30), b, font=font(500, 29), fill=MUTED, anchor="rm")
    if k < len(rows) - 1:
        d.line([(cx0 + 36, yy + RH - 6), (cx1 - 36, yy + RH - 6)], fill=LINE, width=2)
ly = cy0 + ph_h + len(rows) * RH + 24 + 40
yb, hb = text(im, (M, ly), "No destravel, cada passeio entra num dia do roteiro, com o custo previsto, e quem vai com você acompanha pelo link.",
              weight=500, size=34, fill=MUTED, maxw=936, lh=1.3)
pill(im, "Comece grátis em destravel.app", right=False, y=yb + hb + 28, dark=True, fill=ORANGE + (255,), outline=False, size=32)
print("fim fechamento", yb + hb + 28 + 64)
save(im, OUT + f"{SLUG}-05.png")
