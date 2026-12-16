import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-16-patagonia-argentina"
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
im = scrim(photo(FOT + "perito-moreno-3.jpg", (1080, 1350), (0.5, 0.45)), bottom=0.6)
logo(im)
pill(im, "Destino na América do Sul")
yb, hb = text(im, (M, 1190), "El Calafate e El Chaltén cabem na mesma viagem. Veja como encaixar os dois.",
              size=42, fill=WHITE, maxw=920, anchor_bottom=True)
headline(im, (M, yb - 28), [("Patagônia argentina:", WHITE), ("gelo e montanha.", YELLOW)], size=92, anchor_bottom=True)
save(im, OUT + f"{SLUG}-01.png")

slides = [
    ("perito-moreno-2.jpg", (0.5, 0.55), 760, "Comece por El Calafate", "É a cidade com aeroporto e a porta de entrada do parque.",
     [("Perito Moreno", "a 80 km da cidade"), ("Passarelas", "vista de frente para o gelo"), ("Barco", "chega perto da geleira")],
     "Dá para ir até a geleira e voltar para a cidade no mesmo dia."),
    ("fitz-roy-2.jpg", (0.5, 0.42), 720, "Depois, El Chaltén", "A capital argentina do trekking, aos pés do Fitz Roy.",
     [("De El Calafate", "cerca de 215 km"), ("Trilhas", "muitas saem da cidade"), ("Guia", "não é obrigatório")],
     "Antes de sair, pergunte no centro de visitantes como estão as trilhas."),
    ("patagonia-trilha-3.jpg", (0.5, 0.35), 720, "As trilhas mais famosas", "As duas pedem o dia inteiro e boa disposição.",
     [("Laguna de los Tres", "cerca de 20 km ida e volta"), ("Laguna Torre", "de 18 a 20 km ida e volta"),
      ("Subida", "Los Tres tem trecho bem íngreme")],
     "Saia cedo e leve água e lanche para o dia todo."),
    ("patagonia-trilha-1.jpg", (0.5, 0.35), 680, "Quando ir", "O verão de lá é a melhor época para caminhar.",
     [("Dezembro a abril", "melhor época para as trilhas"), ("Inverno", "muito frio, neve nas trilhas"),
      ("Vento", "forte o ano todo"), ("Roupa", "em camadas, sempre")],
     "Num mesmo dia de verão pode fazer sol, chover e ventar."),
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
headline(im, (M, 200), [("Gelo e trilha,", NAVY), ("tudo no mesmo roteiro.", ORANGE)], size=74)
cx0, cy0, cx1 = M, 410, 1080 - M
rows = [("Dia 1", "chegada em El Calafate"), ("Dia 2", "Glaciar Perito Moreno"), ("Dia 3", "estrada até El Chaltén"),
        ("Dia 4", "Laguna de los Tres"), ("Dia 5", "Laguna Torre"), ("Dia 6", "volta a El Calafate")]
ph_h = 240
RH = 66
card(im, (cx0, cy0, cx1, cy0 + ph_h + len(rows) * RH + 24), radius=36)
ph = photo(FOT + "fitz-roy-1.jpg", (cx1 - cx0, ph_h), (0.5, 0.72))
grad = Image.new("RGBA", ph.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for yy in range(ph.height):
    a = int(210 * max(0, (yy - 60) / (ph.height - 60)))
    gd.line([(0, yy), (ph.width, yy)], fill=(5, 10, 30, a))
ph = Image.alpha_composite(ph, grad)
paste_round(im, ph, (cx0, cy0))
d = ImageDraw.Draw(im)
d.text((cx0 + 36, cy0 + 122), "Roteiro da viagem", font=font(800, 46), fill=WHITE)
d.text((cx0 + 36, cy0 + 204), "Patagônia · 6 dias · 2 pessoas", font=font(500, 30), fill=WHITE, anchor="lm")
for k, (a, b) in enumerate(rows):
    yy = cy0 + ph_h + 18 + k * RH
    d.text((cx0 + 36, yy + 28), a, font=font(800, 31), fill=NAVY, anchor="lm")
    d.text((cx1 - 36, yy + 28), b, font=font(500, 29), fill=MUTED, anchor="rm")
    if k < len(rows) - 1:
        d.line([(cx0 + 36, yy + RH - 6), (cx1 - 36, yy + RH - 6)], fill=LINE, width=2)
ly = cy0 + ph_h + len(rows) * RH + 24 + 40
yb, hb = text(im, (M, ly), "No destravel, cada dia fica no lugar certo e quem vai junto acompanha tudo pelo link.",
              weight=500, size=34, fill=MUTED, maxw=936, lh=1.3)
pill(im, "Comece grátis em destravel.app", right=False, y=yb + hb + 28, dark=True, fill=ORANGE + (255,), outline=False, size=32)
print("fim fechamento", yb + hb + 28 + 64)
save(im, OUT + f"{SLUG}-06.png")
