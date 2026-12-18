import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-18-europa-entrada"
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
im = scrim(photo(FOT + "alfama-lisboa-2.jpg", (1080, 1350), (0.5, 0.45)), bottom=0.62)
logo(im)
pill(im, "Destino na Europa")
yb, hb = text(im, (M, 1190), "Foto e digitais na fronteira, a conta dos 90 dias e a autorização para Londres.",
              size=42, fill=WHITE, maxw=920, anchor_bottom=True)
headline(im, (M, yb - 28), [("Europa:", WHITE), ("o que mudou na entrada.", YELLOW)], size=88, anchor_bottom=True)
save(im, OUT + f"{SLUG}-01.png")

slides = [
    ("madrid-centro-4.jpg", (0.5, 0.5), 640, "Adeus, carimbo", "Desde abril de 2026, a entrada e a saída ficam registradas num sistema.",
     [("Onde vale", "29 países da Europa"), ("Custo", "nenhum"), ("Pedido antes", "não precisa")],
     "O passaporte continua sendo o documento da viagem."),
    ("cidade-europa-2.jpg", (0.5, 0.5), 640, "Foto e digitais", "Na primeira entrada, o registro é feito na fronteira.",
     [("Primeira entrada", "foto do rosto e digitais"), ("Menos de 12 anos", "não deixa digital"), ("Tempo", "alguns minutos a mais")],
     "Vai fazer conexão na Europa? Escolha uma com folga."),
    ("toledo-espanha-2.jpg", (0.5, 0.5), 640, "A conta dos 90 dias", "Você pode ficar até 90 dias a cada 180, somando todos os países.",
     [("Lisboa, Madri, Paris", "tudo na mesma conta"), ("Quem conta", "o próprio sistema"), ("Passou do prazo", "fica registrado")],
     "Dá para conferir os dias que sobram no site oficial da União Europeia."),
    ("alfama-lisboa-4.jpg", (0.5, 0.5), 640, "Guarde o embarque da volta", "Às vezes a saída não fica registrada, e os dias seguem contando.",
     [("Cartão de embarque", "guarde o da saída"), ("Trem ou ônibus", "o bilhete também vale"), ("Se der erro", "ele é a sua prova")],
     "Uma foto no celular já resolve."),
    ("londres-inverno-1.jpg", (0.5, 0.4), 560, "Londres é à parte", "O Reino Unido não entra nesse sistema. Lá, o brasileiro precisa da ETA.",
     [("O que é", "autorização pedida online"), ("Custo", "20 libras"), ("Conexão em Londres", "se passar pela imigração"),
      ("Resposta", "quase sempre em minutos")],
     "Peça no app ou no site oficial do governo, pelo menos 3 dias úteis antes."),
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
headline(im, (M, 200), [("Lisboa e Madri", NAVY), ("no mesmo roteiro.", ORANGE)], size=74)
cx0, cy0, cx1 = M, 410, 1080 - M
rows = [("Dia 1", "Alfama e mirantes"), ("Dia 2", "bate-volta a Sintra"), ("Dia 3", "voo para Madri"),
        ("Dia 4", "Plaza Mayor e Retiro"), ("Dia 5", "bate-volta a Toledo")]
ph_h = 260
RH = 70
card(im, (cx0, cy0, cx1, cy0 + ph_h + len(rows) * RH + 24), radius=36)
ph = photo(FOT + "toledo-espanha-1.jpg", (cx1 - cx0, ph_h), (0.5, 0.45))
grad = Image.new("RGBA", ph.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for yy in range(ph.height):
    a = int(210 * max(0, (yy - 60) / (ph.height - 60)))
    gd.line([(0, yy), (ph.width, yy)], fill=(5, 10, 30, a))
ph = Image.alpha_composite(ph, grad)
paste_round(im, ph, (cx0, cy0))
d = ImageDraw.Draw(im)
d.text((cx0 + 36, cy0 + 142), "Roteiro da viagem", font=font(800, 46), fill=WHITE)
d.text((cx0 + 36, cy0 + 224), "Lisboa e Madri · 5 dias · 2 pessoas", font=font(500, 30), fill=WHITE, anchor="lm")
for k, (a, b) in enumerate(rows):
    yy = cy0 + ph_h + 18 + k * RH
    d.text((cx0 + 36, yy + 30), a, font=font(800, 31), fill=NAVY, anchor="lm")
    d.text((cx1 - 36, yy + 30), b, font=font(500, 29), fill=MUTED, anchor="rm")
    if k < len(rows) - 1:
        d.line([(cx0 + 36, yy + RH - 6), (cx1 - 36, yy + RH - 6)], fill=LINE, width=2)
ly = cy0 + ph_h + len(rows) * RH + 24 + 40
yb, hb = text(im, (M, ly), "No destravel, os documentos de cada país ficam no checklist, e quem vai com você vê tudo pelo link.",
              weight=500, size=34, fill=MUTED, maxw=936, lh=1.3)
pill(im, "Comece grátis em destravel.app", right=False, y=yb + hb + 28, dark=True, fill=ORANGE + (255,), outline=False, size=32)
print("fim fechamento", yb + hb + 28 + 64)
save(im, OUT + f"{SLUG}-07.png")
