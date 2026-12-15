import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-15-chapada-diamantina"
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
im = scrim(photo(FOT + "chapada-diamantina-4.jpg", (1080, 1350), (0.5, 0.4)), bottom=0.6)
logo(im)
pill(im, "Destino no Brasil")
yb, hb = text(im, (M, 1190), "Onde ficar, quanto tempo reservar e quais trilhas pedem guia.",
              size=42, fill=WHITE, maxw=920, anchor_bottom=True)
headline(im, (M, yb - 28), [("Chapada Diamantina:", WHITE), ("por onde começar.", YELLOW)], size=92, anchor_bottom=True)
save(im, OUT + f"{SLUG}-01.png")

slides = [
    ("chapada-diamantina-2.jpg", (0.5, 0.5), 560, "A base é Lençóis, na Bahia", "Não confunda com os Lençóis Maranhenses, que ficam no Maranhão.",
     [("Salvador até Lençóis", "cerca de 430 km"), ("De ônibus", "umas 7 horas"), ("Tempo ideal", "7 dias ou mais"),
      ("Carro", "ajuda, mas não é obrigatório")],
     "Sem carro, os passeios saem de Lençóis e levam você até as trilhas."),
    ("chapada-diamantina-3.jpg", (0.5, 0.5), 720, "Morro do Pai Inácio", "A trilha mais fácil para começar a viagem.",
     [("Trilha", "curta e fácil"), ("Guia", "dá para ir por conta"), ("Lá de cima", "vista dos paredões")],
     "Bom para o primeiro dia, enquanto você se acostuma com o calor e o sobe e desce."),
    ("chapada-diamantina-1.jpg", (0.5, 0.5), 590, "Cachoeiras e poços", "Cada lugar tem a sua regra. Vale saber antes de ir.",
     [("Cachoeira da Fumaça", "12 km ida e volta"), ("Poço Azul", "dá para flutuar"), ("Poço Encantado", "só para olhar"),
      ("Buracão", "guia e colete obrigatórios")],
     "Na Fumaça, os 2 primeiros km são os mais puxados. Saia cedo e leve bastante água."),
    ("chapada-diamantina-2.jpg", (0.5, 0.2), 640, "Quando ir e quanto ficar", "As duas épocas têm o seu lado bom.",
     [("Maio a setembro", "seco, trilha mais firme"), ("Novembro a março", "chuva e cachoeira cheia"),
      ("Vale do Pati", "3 dias ou mais, com guia")],
     "Na seca, algumas cachoeiras ficam com pouca água. A Fumaça é uma delas."),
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
headline(im, (M, 200), [("7 dias, um dia", NAVY), ("de cada vez.", ORANGE)], size=84)
cx0, cy0, cx1 = M, 440, 1080 - M
rows = [("Dia 1", "chegada em Lençóis"), ("Dia 2", "Morro do Pai Inácio"), ("Dia 3", "Cachoeira da Fumaça"),
        ("Dias 4 a 6", "Vale do Pati, com guia"), ("Dia 7", "Poço Azul e volta")]
ph_h = 260
RH = 70
card(im, (cx0, cy0, cx1, cy0 + ph_h + len(rows) * RH + 24), radius=36)
ph = photo(FOT + "chapada-diamantina-4.jpg", (cx1 - cx0, ph_h), (0.5, 0.55))
grad = Image.new("RGBA", ph.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for yy in range(ph.height):
    a = int(210 * max(0, (yy - 60) / (ph.height - 60)))
    gd.line([(0, yy), (ph.width, yy)], fill=(5, 10, 30, a))
ph = Image.alpha_composite(ph, grad)
paste_round(im, ph, (cx0, cy0))
d = ImageDraw.Draw(im)
d.text((cx0 + 36, cy0 + 140), "Roteiro da viagem", font=font(800, 46), fill=WHITE)
d.text((cx0 + 36, cy0 + 222), "Chapada Diamantina · 7 dias · 2 pessoas", font=font(500, 30), fill=WHITE, anchor="lm")
for k, (a, b) in enumerate(rows):
    yy = cy0 + ph_h + 18 + k * RH
    d.text((cx0 + 36, yy + 28), a, font=font(800, 31), fill=NAVY, anchor="lm")
    d.text((cx1 - 36, yy + 28), b, font=font(500, 29), fill=MUTED, anchor="rm")
    if k < len(rows) - 1:
        d.line([(cx0 + 36, yy + RH - 6), (cx1 - 36, yy + RH - 6)], fill=LINE, width=2)
ly = cy0 + ph_h + len(rows) * RH + 24 + 40
yb, hb = text(im, (M, ly), "No destravel, você monta os dias do seu jeito e guarda as reservas que já fez, tudo num lugar só.",
              weight=500, size=34, fill=MUTED, maxw=936, lh=1.3)
pill(im, "Comece grátis em destravel.app", right=False, y=yb + hb + 28, dark=True, fill=ORANGE + (255,), outline=False, size=32)
print("fim fechamento", yb + hb + 28 + 64)
save(im, OUT + f"{SLUG}-06.png")
