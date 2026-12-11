import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-11-europa-fim-de-ano"
OUT = os.path.join(REPO, "posts", SLUG, "")
os.makedirs(OUT, exist_ok=True)
YELLOW = (255, 200, 87)


def topo(f, focus, fh=760):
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


# 1. capa
im = scrim(photo(FOT + "londres-inverno-2.jpg", (1080, 1350), (0.5, 0.45)), bottom=0.6)
logo(im)
pill(im, "Natal e Ano-Novo")
yb, hb = text(im, (M, 1190), "5 avisos para pôr no roteiro antes de embarcar. Salve para não esquecer.",
              size=42, fill=WHITE, maxw=920, anchor_bottom=True)
headline(im, (M, yb - 28), [("Europa no", WHITE), ("fim do ano?", YELLOW)], size=128, anchor_bottom=True)
save(im, OUT + f"{SLUG}-01.png")

dicas = [
    ("londres-inverno-3.jpg", (0.5, 0.62), "Em Londres, o dia 25 para.",
     "No Natal não tem metrô, ônibus nem Elizabeth line. Táxi existe, mas sai mais caro.",
     "Deixe o dia 25 para passear a pé perto de onde você vai ficar. No dia 26 o transporte volta, com horário reduzido."),
    ("louvre-2.jpg", (0.5, 0.6), "No Louvre, só com reserva.",
     "De 19 de dezembro a 4 de janeiro, todo visitante precisa reservar o horário de entrada.",
     "Reserve antes de embarcar e já coloque o horário no roteiro do dia."),
    ("paris-inverno-1.jpg", (0.5, 0.5), "O sol se põe cedo.",
     "No fim de dezembro, o sol se põe perto das 16h em Londres e perto das 17h em Paris.",
     "Faça os passeios ao ar livre de manhã. Museus, compras e jantar ficam para o fim da tarde."),
    ("louvre-1.jpg", (0.5, 0.45), "Museus fecham no Natal.",
     "Louvre, Orsay, British Museum, National Gallery, Prado e Museus do Vaticano não abrem no dia 25.",
     "Louvre, Prado e Vaticano também fecham em 1º de janeiro. Deixe os museus para os outros dias."),
    ("fogos-londres-1.jpg", (0.5, 0.45), "Fogos só com ingresso.",
     "Para ver os fogos do Ano-Novo em Londres, na beira do rio Tâmisa, é preciso ter ingresso comprado antes.",
     "Cada ingresso vale para uma área e um portão de entrada. Eles costumam esgotar rápido."),
]
for k, (f, focus, titulo, corpo, pratica) in enumerate(dicas, start=1):
    im = topo(f, focus)
    pill(im, f"{k} de 5")
    yb, hb = headline(im, (M, 810), [(titulo, NAVY)], size=72, lh=1.05)
    yb, hb = text(im, (M, yb + hb + 26), corpo, weight=500, size=38, fill=MUTED, maxw=936, lh=1.3)
    cy0 = yb + hb + 40
    d = ImageDraw.Draw(im)
    linhas = wrap(d, pratica, font(500, 34), 936 - 88)
    cy1 = cy0 + 96 + len(linhas) * 44 + 34
    card(im, (M, cy0, 1080 - M, cy1), radius=36, fill=WHITE)
    d = ImageDraw.Draw(im)
    d.text((M + 44, cy0 + 40), "NA PRÁTICA", font=font(700, 26), fill=ORANGE)
    text(im, (M + 44, cy0 + 88), pratica, weight=500, size=34, fill=NAVY, maxw=936 - 88, lh=1.3)
    print(k, "fim", cy1)
    save(im, OUT + f"{SLUG}-{k + 1:02d}.png")

# 7. fechamento
im = canvas()
logo(im, white=False)
pill(im, "Salve para depois", dark=False)
headline(im, (M, 200), [("Fim de ano na Europa", NAVY), ("com cada dia no lugar.", ORANGE)], size=80)
cx0, cy0, cx1 = M, 440, 1080 - M
rows = [("Dia 23 · Paris", "Louvre com hora marcada"),
        ("Dia 25 · Londres", "Passeio a pé, sem metrô"),
        ("Dia 31 · Londres", "Fogos com ingresso")]
ph_h = 300
card(im, (cx0, cy0, cx1, cy0 + ph_h + len(rows) * 80 + 24), radius=36)
ph = photo(FOT + "fogos-londres-2.jpg", (cx1 - cx0, ph_h), (0.5, 0.42))
grad = Image.new("RGBA", ph.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for yy in range(ph.height):
    a = int(200 * max(0, (yy - 80) / (ph.height - 80)))
    gd.line([(0, yy), (ph.width, yy)], fill=(5, 10, 30, a))
ph = Image.alpha_composite(ph, grad)
paste_round(im, ph, (cx0, cy0))
d = ImageDraw.Draw(im)
d.text((cx0 + 36, cy0 + 168), "Paris e Londres", font=font(800, 52), fill=WHITE)
d.text((cx0 + 36, cy0 + 256), "Natal e Ano-Novo · 10 dias · 2 pessoas", font=font(500, 30), fill=WHITE, anchor="lm")
for k, (a, b) in enumerate(rows):
    yy = cy0 + ph_h + 22 + k * 80
    d.text((cx0 + 36, yy + 30), a, font=font(700, 32), fill=NAVY, anchor="lm")
    d.text((cx1 - 36, yy + 30), b, font=font(500, 30), fill=MUTED, anchor="rm")
    if k < len(rows) - 1:
        d.line([(cx0 + 36, yy + 68), (cx1 - 36, yy + 68)], fill=LINE, width=2)
ly = cy0 + ph_h + len(rows) * 80 + 24 + 44
yb, hb = text(im, (M, ly), "Monte cada dia da viagem de graça e mande o link para quem vai com você.",
              weight=500, size=36, fill=MUTED, maxw=936, lh=1.3)
pill(im, "Comece grátis em destravel.app", right=False, y=yb + hb + 30, dark=True, fill=ORANGE + (255,), outline=False, size=32)
print("fim fechamento", yb + hb + 30 + 64)
save(im, OUT + f"{SLUG}-07.png")
