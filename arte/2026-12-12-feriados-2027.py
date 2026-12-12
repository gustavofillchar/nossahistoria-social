import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-12-feriados-2027"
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


def lista(im, y0, rows):
    """Cartão branco com datas: (data, nome, dia da semana)."""
    RH = 92
    y1 = y0 + len(rows) * RH + 16
    card(im, (M, y0, 1080 - M, y1), radius=36, fill=WHITE)
    d = ImageDraw.Draw(im)
    for k, (data, nome, dia) in enumerate(rows):
        yy = y0 + 8 + k * RH
        mid = yy + RH / 2
        f = font(800, 30)
        tw = d.textlength(data, font=f)
        d.rounded_rectangle((M + 30, mid - 28, M + 30 + max(tw, 96) + 28, mid + 28), radius=28, fill=PEACH)
        d.text((M + 30 + (max(tw, 96) + 28) / 2, mid), data, font=f, fill=NAVY, anchor="mm")
        d.text((M + 190, mid), nome, font=font(600, 30), fill=NAVY, anchor="lm")
        d.text((1080 - M - 34, mid), dia, font=font(500, 28), fill=MUTED, anchor="rm")
        if k < len(rows) - 1:
            d.line([(M + 30, yy + RH), (1080 - M - 30, yy + RH)], fill=LINE, width=2)
    return y1


# 1. capa
im = scrim(photo(FOT + "praia-brasil-1.jpg", (1080, 1350), (0.5, 0.5)), bottom=0.6)
logo(im)
pill(im, "Calendário 2027")
yb, hb = text(im, (M, 1190), "Onde cai cada feriado nacional e onde dá para emendar. Salve e já marque as férias.",
              size=42, fill=WHITE, maxw=920, anchor_bottom=True)
headline(im, (M, yb - 28), [("Feriados", WHITE), ("de 2027.", YELLOW)], size=136, anchor_bottom=True)
save(im, OUT + f"{SLUG}-01.png")

slides = [
    ("praia-brasil-3.jpg", (0.5, 0.25), 650, "Fim de semana de 3 dias", "Já vêm prontos, sem precisar emendar.",
     [("1/1", "Ano-Novo", "sexta"), ("26/3", "Paixão de Cristo", "sexta"), ("15/11", "Proclamação da República", "segunda")],
     "Bom para uma viagem curta, de carro ou num voo de até 2 horas."),
    ("serra-brasil-2.jpg", (0.5, 0.55), 650, "Três terças-feiras", "Com folga na segunda, cada uma vira um feriadão de 4 dias.",
     [("7/9", "Independência", "terça"), ("12/10", "Nossa Sra. Aparecida", "terça"), ("2/11", "Finados", "terça")],
     "A folga da segunda não é automática: depende da empresa. Combine cedo."),
    ("carnaval-2.jpg", (0.5, 0.4), 740, "Carnaval e Corpus Christi", "São ponto facultativo: a folga depende da cidade e da empresa.",
     [("8 e 9/2", "Carnaval", "seg. e ter."), ("27/5", "Corpus Christi", "quinta")],
     "Corpus Christi cai numa quinta. Emendando a sexta, são 4 dias."),
    ("cachoeira-brasil-2.jpg", (0.5, 0.45), 560, "Os que não ajudam", "Caem no meio da semana ou no sábado.",
     [("21/4", "Tiradentes", "quarta"), ("1/5", "Dia do Trabalho", "sábado"), ("20/11", "Consciência Negra", "sábado"), ("25/12", "Natal", "sábado")],
     "Aqui, a dica é juntar o feriado com alguns dias de férias."),
]
for k, (f, focus, fh, titulo, sub, rows, pratica) in enumerate(slides, start=1):
    im = topo(f, focus, fh)
    pill(im, f"{k} de 4")
    yb, hb = headline(im, (M, fh + 50), [(titulo, NAVY)], size=70, lh=1.05)
    yb, hb = text(im, (M, yb + hb + 18), sub, weight=500, size=34, fill=MUTED, maxw=936, lh=1.3)
    y1 = lista(im, yb + hb + 30, rows)
    yb, hb = text(im, (M, y1 + 30), pratica, weight=600, size=32, fill=NAVY, maxw=936, lh=1.3)
    print(k, "fim", yb + hb)
    save(im, OUT + f"{SLUG}-{k + 1:02d}.png")

# 6. fechamento
im = canvas()
logo(im, white=False)
pill(im, "Salve para depois", dark=False)
headline(im, (M, 200), [("Feriadão bom", NAVY), ("começa no roteiro.", ORANGE)], size=84)
cx0, cy0, cx1 = M, 440, 1080 - M
rows = [("Dia 1 · Saída cedo", "Menos trânsito"),
        ("Dia 2 · Trilha e cachoeira", "Leve lanche"),
        ("Dia 4 · Volta depois do almoço", "Sem pressa")]
ph_h = 300
card(im, (cx0, cy0, cx1, cy0 + ph_h + len(rows) * 80 + 24), radius=36)
ph = photo(FOT + "serra-brasil-1.jpg", (cx1 - cx0, ph_h), (0.5, 0.78))
grad = Image.new("RGBA", ph.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for yy in range(ph.height):
    a = int(200 * max(0, (yy - 80) / (ph.height - 80)))
    gd.line([(0, yy), (ph.width, yy)], fill=(5, 10, 30, a))
ph = Image.alpha_composite(ph, grad)
paste_round(im, ph, (cx0, cy0))
d = ImageDraw.Draw(im)
d.text((cx0 + 36, cy0 + 168), "Feriadão de setembro", font=font(800, 52), fill=WHITE)
d.text((cx0 + 36, cy0 + 256), "Serra · 4 dias · 4 pessoas", font=font(500, 30), fill=WHITE, anchor="lm")
for k, (a, b) in enumerate(rows):
    yy = cy0 + ph_h + 22 + k * 80
    d.text((cx0 + 36, yy + 30), a, font=font(700, 32), fill=NAVY, anchor="lm")
    d.text((cx1 - 36, yy + 30), b, font=font(500, 30), fill=MUTED, anchor="rm")
    if k < len(rows) - 1:
        d.line([(cx0 + 36, yy + 68), (cx1 - 36, yy + 68)], fill=LINE, width=2)
ly = cy0 + ph_h + len(rows) * 80 + 24 + 44
yb, hb = text(im, (M, ly), "Monte o feriadão de graça, veja quanto vai custar e mande o link para quem vai junto.",
              weight=500, size=36, fill=MUTED, maxw=936, lh=1.3)
pill(im, "Comece grátis em destravel.app", right=False, y=yb + hb + 30, dark=True, fill=ORANGE + (255,), outline=False, size=32)
print("fim fechamento", yb + hb + 30 + 64)
save(im, OUT + f"{SLUG}-06.png")
