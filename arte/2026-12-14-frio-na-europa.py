import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-14-frio-na-europa"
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
im = scrim(photo(FOT + "europa-frio-3.jpg", (1080, 1350), (0.5, 0.35)), bottom=0.6)
logo(im)
pill(im, "Inverno na Europa")
yb, hb = text(im, (M, 1190), "O segredo é vestir em camadas. Veja quanto faz em janeiro e o que levar em cada uma.",
              size=42, fill=WHITE, maxw=920, anchor_bottom=True)
headline(im, (M, yb - 28), [("Frio na Europa", WHITE), ("sem mala gigante.", YELLOW)], size=96, anchor_bottom=True)
save(im, OUT + f"{SLUG}-01.png")

slides = [
    ("praga-inverno-2.jpg", (0.5, 0.45), 600, "Quanto faz em janeiro", "Média das mínimas e das máximas do mês.",
     [("Lisboa", "de 8 a 15 °C"), ("Londres", "de 3 a 8 °C"), ("Paris", "de 2 a 7 °C"), ("Praga", "de -5 a 2 °C")],
     "Lisboa pede casaco leve. Praga pede o kit completo, com gorro e luva."),
    ("praga-inverno-1.jpg", (0.5, 0.35), 700, "Camada 1: colada no corpo", "É ela que segura o calor sem pesar na mala.",
     [("Blusa térmica fina", "2 ou 3"), ("Calça térmica", "para dias abaixo de zero"), ("Meia grossa", "uma por dia de rua")],
     "Ocupa pouco espaço e seca rápido se você lavar no hotel."),
    ("europa-frio-2.jpg", (0.5, 0.35), 740, "Camada 2: a que aquece", "Suéter, moletom ou fleece por cima da térmica.",
     [("Quantas", "2 ou 3, para revezar"), ("Melhor tipo", "fácil de tirar e pôr")],
     "Museu, metrô e restaurante são aquecidos. Você vai tirar e pôr o dia todo."),
    ("europa-frio-1.jpg", (0.5, 0.5), 620, "Camada 3: vento e chuva", "Um casaco só, que corte o vento e aguente garoa.",
     [("Casaco", "1, impermeável"), ("Gorro e cachecol", "fazem muita diferença"), ("Luva", "fina, que deixa usar o celular")],
     "Vá com o casaco no corpo no voo e ganhe espaço na mala."),
    ("lisboa-inverno-2.jpg", (0.5, 0.3), 640, "Pé seco salva o dia", "Você vai andar muito, e no inverno chove com frequência.",
     [("Bota", "impermeável e já amaciada"), ("Sapato novo", "deixe em casa"), ("Dia curto", "em Londres, escurece às 16h")],
     "Com o dia curto, deixe os passeios ao ar livre para a manhã."),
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
headline(im, (M, 200), [("A mala pronta", NAVY), ("sem esquecer nada.", ORANGE)], size=84)
cx0, cy0, cx1 = M, 440, 1080 - M
rows = [("Blusa e calça térmicas", "✓"), ("Suéter ou fleece", "✓"),
        ("Casaco impermeável", "✓"), ("Gorro, cachecol e luva", "✓"), ("Bota já amaciada", "✓")]
ph_h = 260
RH = 70
card(im, (cx0, cy0, cx1, cy0 + ph_h + len(rows) * RH + 24), radius=36)
ph = photo(FOT + "praga-inverno-2.jpg", (cx1 - cx0, ph_h), (0.5, 0.62))
grad = Image.new("RGBA", ph.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for yy in range(ph.height):
    a = int(210 * max(0, (yy - 60) / (ph.height - 60)))
    gd.line([(0, yy), (ph.width, yy)], fill=(5, 10, 30, a))
ph = Image.alpha_composite(ph, grad)
paste_round(im, ph, (cx0, cy0))
d = ImageDraw.Draw(im)
d.text((cx0 + 36, cy0 + 140), "Checklist da viagem", font=font(800, 46), fill=WHITE)
d.text((cx0 + 36, cy0 + 222), "Lisboa e Praga · 8 dias · 2 pessoas", font=font(500, 30), fill=WHITE, anchor="lm")
for k, (a, b) in enumerate(rows):
    yy = cy0 + ph_h + 18 + k * RH
    d.text((cx0 + 36, yy + 28), a, font=font(700, 31), fill=NAVY, anchor="lm")
    d.ellipse((cx1 - 36 - 40, yy + 8, cx1 - 36, yy + 48), fill=ORANGE)
    cx = cx1 - 56; cyy = yy + 28
    d.line([(cx - 9, cyy), (cx - 2, cyy + 8), (cx + 10, cyy - 8)], fill=WHITE, width=5, joint="curve")
    if k < len(rows) - 1:
        d.line([(cx0 + 36, yy + RH - 6), (cx1 - 36, yy + RH - 6)], fill=LINE, width=2)
ly = cy0 + ph_h + len(rows) * RH + 24 + 40
yb, hb = text(im, (M, ly), "No plano grátis do destravel, a checklist fica junto com o roteiro e quem vai com você vê tudo pelo link.",
              weight=500, size=34, fill=MUTED, maxw=936, lh=1.3)
pill(im, "Comece grátis em destravel.app", right=False, y=yb + hb + 28, dark=True, fill=ORANGE + (255,), outline=False, size=32)
print("fim fechamento", yb + hb + 28 + 64)
save(im, OUT + f"{SLUG}-07.png")
