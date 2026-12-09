import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-09-destinos-fora-do-obvio-2027"
OUT = os.path.join(REPO, "posts", SLUG, "")
os.makedirs(OUT, exist_ok=True)

# 1. capa
im = scrim(photo(FOT + "uyuni-2.jpg", (1080, 1350), (0.5, 0.45)), bottom=0.6)
logo(im)
pill(im, "Destinos 2027")
y, h = headline(im, (M, 1040), [("4 destinos fora", WHITE), ("do óbvio para 2027.", WHITE)], size=96, anchor_bottom=True)
text(im, (M, 1070), "Eles estão entre os que mais cresceram nas buscas de brasileiros. Arraste para ver.",
     size=40, fill=WHITE, maxw=900)
save(im, OUT + f"{SLUG}-01.png")

dest = [
    ("uyuni-3.jpg", (0.5, 0.5), "Bolívia", "Salar de Uyuni",
     "O maior deserto de sal do mundo. Na época das chuvas, o chão vira espelho.",
     "No roteiro", "A cidade fica a cerca de 3.650 m. Chegue com calma e deixe o primeiro dia leve."),
    ("el-calafate-2.jpg", (0.5, 0.5), "Argentina", "El Calafate",
     "A porta de entrada do Glaciar Perito Moreno, na Patagônia argentina.",
     "No roteiro", "As passarelas do parque deixam o glaciar bem à sua frente. Reserve um dia inteiro para ele."),
    ("arequipa-1.jpg", (0.5, 0.5), "Peru", "Arequipa",
     "A cidade branca, feita de pedra vulcânica. Na foto, o Mosteiro de Santa Catalina.",
     "No roteiro", "Boa parada antes de Cusco ou do Cânion do Colca, para o corpo ir se acostumando com a altitude."),
    ("alicante-1.jpg", (0.5, 0.6), "Espanha", "Alicante",
     "Mar Mediterrâneo, praia dentro da cidade e o sol da Costa Blanca.",
     "No roteiro", "Combina com Valência: dá para ir de trem e juntar as duas na mesma viagem."),
]
for i, (f, focus, pais, nome, desc, lab, dica) in enumerate(dest, start=2):
    im = scrim(photo(FOT + f, (1080, 1350), focus), bottom=0.66, strength=0.92)
    logo(im)
    pill(im, f"{i - 1} de 4 · {pais}")
    # cartão de dica (ancorado na base)
    cy0, cy1 = 1068, 1278
    card(im, (M, cy0, 1080 - M, cy1), radius=32, fill=(255, 255, 255, 245), shadow=False)
    d = ImageDraw.Draw(im)
    d.text((M + 36, cy0 + 34), lab.upper(), font=font(700, 24), fill=ORANGE)
    text(im, (M + 36, cy0 + 76), dica, weight=500, size=34, fill=NAVY, maxw=936 - 72, lh=1.28)
    yb, hb = text(im, (M, cy0 - 40), desc, size=40, fill=WHITE, maxw=900, anchor_bottom=True)
    headline(im, (M, yb - 24), [(nome + ".", WHITE)], size=104, anchor_bottom=True)
    save(im, OUT + f"{SLUG}-{i:02d}.png")

# 6. fechamento (fundo claro, como "página da viagem")
im = canvas()
logo(im, white=False)
pill(im, "Salve para depois", dark=False)
headline(im, (M, 200), [("Qual deles você", NAVY), ("vai destravar?", ORANGE)], size=92)
# mini cartão de viagem
cx0, cy0, cx1 = M, 470, 1080 - M
ph = photo(FOT + "uyuni-2.jpg", (cx1 - cx0, 300), (0.5, 0.62))
card(im, (cx0, cy0, cx1, cy0 + 300 + 3 * 82 + 20), radius=36)
grad = Image.new("RGBA", ph.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for yy in range(ph.height):
    a = int(170 * max(0, (yy - 120) / (ph.height - 120)))
    gd.line([(0, yy), (ph.width, yy)], fill=(5, 10, 30, a))
ph = Image.alpha_composite(ph, grad)
paste_round(im, ph, (cx0, cy0))
d = ImageDraw.Draw(im)
d.text((cx0 + 36, cy0 + 168), "Bolívia e Peru", font=font(800, 52), fill=WHITE)
d.text((cx0 + 36, cy0 + 256), "Uyuni e Arequipa · 10 dias · 2 pessoas", font=font(500, 30), fill=WHITE, anchor="lm")
rows = [("Dia 1 · Arequipa", "Dia leve para a altitude"),
        ("Dia 6 · Uyuni", "Salar o dia inteiro"),
        ("Dia 7 · Uyuni", "Pôr do sol no espelho")]
for k, (a, b) in enumerate(rows):
    yy = cy0 + 300 + 20 + k * 82
    d.text((cx0 + 36, yy + 30), a, font=font(700, 32), fill=NAVY, anchor="lm")
    d.text((cx1 - 36, yy + 30), b, font=font(500, 30), fill=MUTED, anchor="rm")
    if k < 2:
        d.line([(cx0 + 36, yy + 70), (cx1 - 36, yy + 70)], fill=LINE, width=2)
text(im, (M, 1100), "Monte o roteiro de graça: crie sua conta e organize a viagem do seu jeito.",
     weight=500, size=38, fill=MUTED, maxw=880)
pw, phh = pill(im, "Comece grátis em destravel.app", right=False, y=1222, dark=True, fill=ORANGE + (255,), outline=False, size=32)
save(im, OUT + f"{SLUG}-06.png")
print("ok")
