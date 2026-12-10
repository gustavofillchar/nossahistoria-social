import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-10-dirigir-nos-eua"
OUT = os.path.join(REPO, "posts", SLUG, "")
os.makedirs(OUT, exist_ok=True)
YELLOW = (255, 200, 87)


def topo(f, focus, fh=720):
    """Fundo claro com faixa de foto no topo (padrão light mode)."""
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


# 1. capa (foto cheia)
im = scrim(photo(FOT + "estrada-eua-1.jpg", (1080, 1350), (0.5, 0.5)), bottom=0.6)
logo(im)
pill(im, "Road trip nos EUA")
yb, hb = text(im, (M, 1190), "6 regras que pegam o brasileiro de surpresa. Salve antes de alugar o carro.",
              size=42, fill=WHITE, maxw=920, anchor_bottom=True)
headline(im, (M, yb - 28), [("Vai dirigir", WHITE), ("nos EUA?", YELLOW)], size=128, anchor_bottom=True)
save(im, OUT + f"{SLUG}-01.png")

dicas = [
    ("passaporte-2.jpg", (0.5, 0.55), "Leve a CNH física.",
     "A carteira brasileira válida, junto com o passaporte, costuma valer para quem vai a turismo. A versão digital não serve.",
     "A Permissão Internacional para Dirigir não é exigida em todo lugar, mas ajuda na locadora e numa abordagem."),
    ("placa-stop-1.jpg", (0.5, 0.3), "Direita no vermelho, pode.",
     "Na maioria das cidades, dá para virar à direita com o sinal vermelho, depois de parar por completo e ver se está livre.",
     "Viu a placa “No Turn on Red”? Aí não pode. Na cidade de Nova York, também não."),
    ("placa-stop-2.jpg", (0.5, 0.6), "Na placa de pare, pare mesmo.",
     "No cruzamento com placa de pare nos quatro lados, passa primeiro quem chegou primeiro.",
     "Chegaram juntos? Quem está à direita passa antes. E parar pela metade não vale."),
    ("onibus-escolar-1.jpg", (0.5, 0.4), "Ônibus escolar parado? Pare também.",
     "Quando o ônibus amarelo para e abre a plaquinha de pare na lateral, os carros param atrás dele e esperam.",
     "As crianças atravessam na frente do ônibus. Só siga quando a placa fechar."),
    ("pedagio-1.jpg", (0.5, 0.4), "A placa está em milhas.",
     "Os limites de velocidade são em milhas por hora. Um 65 na placa é cerca de 105 km/h.",
     "Deixe o GPS mostrando o limite da via. Ele muda bastante de uma estrada para outra."),
    ("pedagio-2.jpg", (0.5, 0.55), "Pedágio sem cabine.",
     "Em muitas estradas a cobrança é eletrônica, sem ninguém para receber. A placa é lida e a conta chega depois.",
     "Na retirada do carro, pergunte à locadora como ele paga o pedágio. Assim não tem surpresa na fatura."),
]
for k, (f, focus, titulo, corpo, pratica) in enumerate(dicas, start=1):
    im = topo(f, focus)
    pill(im, f"{k} de 6")
    yb, hb = headline(im, (M, 770), [(titulo, NAVY)], size=72, lh=1.05)
    yb, hb = text(im, (M, yb + hb + 26), corpo, weight=500, size=38, fill=MUTED, maxw=936, lh=1.3)
    cy0 = yb + hb + 40
    d = ImageDraw.Draw(im)
    f2 = font(500, 34)
    linhas = wrap(d, pratica, f2, 936 - 88)
    cy1 = cy0 + 96 + len(linhas) * 44 + 34
    card(im, (M, cy0, 1080 - M, cy1), radius=36, fill=WHITE)
    d = ImageDraw.Draw(im)
    d.text((M + 44, cy0 + 40), "NA PRÁTICA", font=font(700, 26), fill=ORANGE)
    text(im, (M + 44, cy0 + 88), pratica, weight=500, size=34, fill=NAVY, maxw=936 - 88, lh=1.3)
    print(k, "fim", cy1)
    save(im, OUT + f"{SLUG}-{k + 1:02d}.png")

# 8. fechamento: o roteiro da road trip
im = canvas()
logo(im, white=False)
pill(im, "Salve para depois", dark=False)
headline(im, (M, 200), [("Pegue a estrada", NAVY), ("com o roteiro pronto.", ORANGE)], size=84)
cx0, cy0, cx1 = M, 440, 1080 - M
rows = [("Dia 1 · Retirada do carro", "Pedágio e seguro"),
        ("Dia 3 · Trecho mais longo", "Saia cedo"),
        ("Dia 5 · Monument Valley", "Pôr do sol")]
ph_h = 300
card(im, (cx0, cy0, cx1, cy0 + ph_h + len(rows) * 80 + 24), radius=36)
ph = photo(FOT + "estrada-eua-2.jpg", (cx1 - cx0, ph_h), (0.5, 0.55))
grad = Image.new("RGBA", ph.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for yy in range(ph.height):
    a = int(190 * max(0, (yy - 90) / (ph.height - 90)))
    gd.line([(0, yy), (ph.width, yy)], fill=(5, 10, 30, a))
ph = Image.alpha_composite(ph, grad)
paste_round(im, ph, (cx0, cy0))
d = ImageDraw.Draw(im)
d.text((cx0 + 36, cy0 + 168), "Oeste dos EUA", font=font(800, 52), fill=WHITE)
d.text((cx0 + 36, cy0 + 256), "Road trip · 10 dias · 2 pessoas", font=font(500, 30), fill=WHITE, anchor="lm")
for k, (a, b) in enumerate(rows):
    yy = cy0 + ph_h + 22 + k * 80
    d.text((cx0 + 36, yy + 30), a, font=font(700, 32), fill=NAVY, anchor="lm")
    d.text((cx1 - 36, yy + 30), b, font=font(500, 30), fill=MUTED, anchor="rm")
    if k < len(rows) - 1:
        d.line([(cx0 + 36, yy + 68), (cx1 - 36, yy + 68)], fill=LINE, width=2)
ly = cy0 + ph_h + len(rows) * 80 + 24 + 44
yb, hb = text(im, (M, ly), "Monte cada dia da viagem de graça e mande o link para quem vai dirigir com você.",
              weight=500, size=36, fill=MUTED, maxw=936, lh=1.3)
pill(im, "Comece grátis em destravel.app", right=False, y=yb + hb + 30, dark=True, fill=ORANGE + (255,), outline=False, size=32)
save(im, OUT + f"{SLUG}-08.png")
print("ok")
