import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-17-fernando-de-noronha"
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
im = scrim(photo(FOT + "noronha-praia-2.jpg", (1080, 1350), (0.5, 0.4)), bottom=0.6)
logo(im)
pill(im, "Destino no Brasil")
yb, hb = text(im, (M, 1190), "Taxas, piscina do Atalaia e a melhor época: o que ajuda a planejar a viagem.",
              size=42, fill=WHITE, maxw=920, anchor_bottom=True)
headline(im, (M, yb - 28), [("Fernando de Noronha:", WHITE), ("o que saber antes.", YELLOW)], size=88, anchor_bottom=True)
save(im, OUT + f"{SLUG}-01.png")

slides = [
    ("noronha-praia-1.jpg", (0.5, 0.45), 700, "Só se chega de avião", "A ilha fica no meio do Atlântico, longe da costa.",
     [("Voos diretos", "de Recife e de Natal"), ("De Fortaleza", "voos em algumas épocas"), ("Outras cidades", "conexão em uma delas")],
     "Vale comprar a passagem com antecedência."),
    ("noronha-praia-3.jpg", (0.5, 0.5), 610, "Duas taxas para pagar", "Uma é da ilha. A outra é do parque nacional.",
     [("Taxa da ilha", "cobrada por dia de estadia"), ("Onde pagar", "no site da ilha ou no aeroporto"),
      ("Ingresso do parque", "vale 10 dias"), ("Brasileiro", "paga metade do valor")],
     "Sem o ingresso, você não entra na Baía do Sancho nem no Sueste."),
    ("noronha-praia-4.jpg", (0.5, 0.45), 640, "Piscina do Atalaia", "Tem limite de pessoas por dia, então agende antes.",
     [("Agendamento", "no site do parque"), ("Protetor solar", "não pode entrar na água"),
      ("Equipamento", "colete, máscara e snorkel"), ("Banho", "liberado no dia, conforme o mar")],
     "A trilha até a piscina é curta e não precisa de guia."),
    ("noronha-praia-6.jpg", (0.5, 0.45), 640, "Quando ir", "Faz calor o ano todo. O que muda é a chuva e o mar.",
     [("Agosto a fevereiro", "época mais seca"), ("Março a julho", "mais chance de chuva"),
      ("Agosto a outubro", "mar calmo para mergulhar"), ("Dezembro ao Carnaval", "alta temporada")],
     "Fique pelo menos 5 dias. Uma semana é o ideal."),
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
headline(im, (M, 200), [("Mar, trilha e pôr do sol", NAVY), ("no mesmo roteiro.", ORANGE)], size=74)
cx0, cy0, cx1 = M, 410, 1080 - M
rows = [("Dia 1", "chegada e pôr do sol"), ("Dia 2", "Baía do Sancho"), ("Dia 3", "piscina do Atalaia"),
        ("Dia 4", "passeio de barco"), ("Dia 5", "Praia do Leão e volta")]
ph_h = 260
RH = 70
card(im, (cx0, cy0, cx1, cy0 + ph_h + len(rows) * RH + 24), radius=36)
ph = photo(FOT + "noronha-praia-2.jpg", (cx1 - cx0, ph_h), (0.5, 0.4))
grad = Image.new("RGBA", ph.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for yy in range(ph.height):
    a = int(210 * max(0, (yy - 60) / (ph.height - 60)))
    gd.line([(0, yy), (ph.width, yy)], fill=(5, 10, 30, a))
ph = Image.alpha_composite(ph, grad)
paste_round(im, ph, (cx0, cy0))
d = ImageDraw.Draw(im)
d.text((cx0 + 36, cy0 + 142), "Roteiro da viagem", font=font(800, 46), fill=WHITE)
d.text((cx0 + 36, cy0 + 224), "Noronha · 5 dias · 2 pessoas", font=font(500, 30), fill=WHITE, anchor="lm")
for k, (a, b) in enumerate(rows):
    yy = cy0 + ph_h + 18 + k * RH
    d.text((cx0 + 36, yy + 30), a, font=font(800, 31), fill=NAVY, anchor="lm")
    d.text((cx1 - 36, yy + 30), b, font=font(500, 29), fill=MUTED, anchor="rm")
    if k < len(rows) - 1:
        d.line([(cx0 + 36, yy + RH - 6), (cx1 - 36, yy + RH - 6)], fill=LINE, width=2)
ly = cy0 + ph_h + len(rows) * RH + 24 + 40
yb, hb = text(im, (M, ly), "No destravel, o checklist e quanto a viagem vai custar ficam junto do roteiro, e quem vai com você vê tudo pelo link.",
              weight=500, size=34, fill=MUTED, maxw=936, lh=1.3)
pill(im, "Comece grátis em destravel.app", right=False, y=yb + hb + 28, dark=True, fill=ORANGE + (255,), outline=False, size=32)
print("fim fechamento", yb + hb + 28 + 64)
save(im, OUT + f"{SLUG}-06.png")
