import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-13-machu-picchu"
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
im = scrim(photo(FOT + "machu-picchu-1.jpg", (1080, 1350), (0.5, 0.5)), bottom=0.6)
logo(im)
pill(im, "Destino no Peru")
yb, hb = text(im, (M, 1190), "Ingresso com rota e hora marcada, trem, altitude e a melhor época. Salve antes de montar a viagem.",
              size=42, fill=WHITE, maxw=920, anchor_bottom=True)
headline(im, (M, yb - 28), [("Machu Picchu", WHITE), ("sem susto.", YELLOW)], size=128, anchor_bottom=True)
save(im, OUT + f"{SLUG}-01.png")

slides = [
    ("machu-picchu-2.jpg", (0.5, 0.45), 620, "O ingresso tem rota e hora", "Você escolhe o circuito e a rota na hora da compra.",
     [("Circuitos", "3, com 10 rotas"), ("Rota", "escolhida na compra, sem troca"), ("Entrada", "hora marcada, das 6h às 16h"), ("Atraso", "tolerância de 30 minutos")],
     "Leve o mesmo documento que você usou para comprar o ingresso."),
    ("machu-picchu-3.jpg", (0.5, 0.4), 640, "As vagas acabam", "Existe um limite de pessoas por dia.",
     [("Por dia", "4.500 pessoas"), ("Datas de pico", "5.600 pessoas"), ("Onde comprar", "site oficial do governo do Peru"), ("Última hora", "cerca de 1.000 em Aguas Calientes")],
     "Os de última hora valem para o dia seguinte e acabam rápido."),
    ("trem-peru-1.jpg", (0.5, 0.8), 640, "Como se chega lá", "Trem de Ollantaytambo até Aguas Calientes, depois ônibus até a entrada.",
     [("Trem", "1h30 a 2h"), ("Ônibus", "25 a 30 min"), ("Saindo de Cusco", "5 a 6 horas, porta a porta")],
     "Dá para ir e voltar de Cusco no mesmo dia, mas é um dia bem longo."),
    ("cusco-1.jpg", (0.5, 0.4), 600, "Comece pelo mais baixo", "Machu Picchu fica abaixo de Cusco.",
     [("Cusco", "3.400 m"), ("Ollantaytambo", "2.800 m"), ("Machu Picchu", "2.430 m"), ("Aguas Calientes", "2.040 m")],
     "Muita gente passa os primeiros dias no Vale Sagrado e deixa Cusco para o fim."),
    ("trem-peru-2.jpg", (0.5, 0.72), 700, "Quando ir", "Cada época tem um lado bom.",
     [("Maio a setembro", "seco, mais cheio"), ("Novembro a março", "chuva, menos gente"), ("Fevereiro", "Trilha Inca fechada")],
     "Na época de chuva pode ter neblina, mas os preços costumam ser menores."),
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
pill(im, "Salve para depois", dark=False)
headline(im, (M, 200), [("Cada trecho", NAVY), ("no dia certo.", ORANGE)], size=84)
cx0, cy0, cx1 = M, 440, 1080 - M
rows = [("Dia 1 · Vale Sagrado", "Mais baixo"),
        ("Dia 3 · Trem para Aguas Calientes", "1h30 a 2h"),
        ("Dia 4 · Machu Picchu", "Entrada às 7h")]
ph_h = 300
card(im, (cx0, cy0, cx1, cy0 + ph_h + len(rows) * 80 + 24), radius=36)
ph = photo(FOT + "machu-picchu-1.jpg", (cx1 - cx0, ph_h), (0.5, 0.55))
grad = Image.new("RGBA", ph.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for yy in range(ph.height):
    a = int(200 * max(0, (yy - 80) / (ph.height - 80)))
    gd.line([(0, yy), (ph.width, yy)], fill=(5, 10, 30, a))
ph = Image.alpha_composite(ph, grad)
paste_round(im, ph, (cx0, cy0))
d = ImageDraw.Draw(im)
d.text((cx0 + 36, cy0 + 168), "Peru", font=font(800, 52), fill=WHITE)
d.text((cx0 + 36, cy0 + 256), "Cusco e Machu Picchu · 6 dias · 2 pessoas", font=font(500, 30), fill=WHITE, anchor="lm")
for k, (a, b) in enumerate(rows):
    yy = cy0 + ph_h + 22 + k * 80
    d.text((cx0 + 36, yy + 30), a, font=font(700, 32), fill=NAVY, anchor="lm")
    d.text((cx1 - 36, yy + 30), b, font=font(500, 30), fill=MUTED, anchor="rm")
    if k < len(rows) - 1:
        d.line([(cx0 + 36, yy + 68), (cx1 - 36, yy + 68)], fill=LINE, width=2)
ly = cy0 + ph_h + len(rows) * 80 + 24 + 44
yb, hb = text(im, (M, ly), "Monte a viagem de graça, ponha cada trem e cada entrada no dia certo e mande o link para quem vai junto.",
              weight=500, size=36, fill=MUTED, maxw=936, lh=1.3)
pill(im, "Comece grátis em destravel.app", right=False, y=yb + hb + 30, dark=True, fill=ORANGE + (255,), outline=False, size=32)
print("fim fechamento", yb + hb + 30 + 64)
save(im, OUT + f"{SLUG}-07.png")
