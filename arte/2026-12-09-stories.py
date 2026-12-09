import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-09-stories"
OUT = os.path.join(REPO, "posts", SLUG, "")
os.makedirs(OUT, exist_ok=True)
H = 1920
TOP = 210  # abaixo da barra do story


def base(f, focus=(0.5, 0.5), bottom=0.6):
    im = scrim(photo(FOT + f, (1080, H), focus), top=0.22, bottom=bottom, strength=0.9, top_strength=0.5)
    logo(im, y=TOP)
    return im


# 1. bom dia + destino do dia
im = base("el-calafate-3.jpg", (0.5, 0.5))
pill(im, "Destino do dia", y=TOP + 4)
yb, hb = text(im, (M, 1560), "Na Patagônia argentina, o gelo chega até a beira do lago. Você encararia o frio por essa vista?",
              size=44, fill=WHITE, maxw=920, anchor_bottom=True)
headline(im, (M, yb - 28), [("Bom dia!", (255, 200, 87)), ("Glaciar", WHITE), ("Perito Moreno.", WHITE)], size=104, anchor_bottom=True)
pill(im, "Responda: iria ou não iria?", right=False, y=1610, dark=True, fill=ORANGE + (255,), outline=False, size=34)
save(im, OUT + f"{SLUG}-01.png")

# 2. aviso do post novo
im = base("uyuni-2.jpg", (0.5, 0.5))
pill(im, "Post novo", y=TOP + 4)
yb, hb = text(im, (M, 1560), "Uyuni, El Calafate, Arequipa e Alicante. Vá ao feed e salve o seu favorito.",
              size=44, fill=WHITE, maxw=920, anchor_bottom=True)
headline(im, (M, yb - 28), [("4 destinos fora", WHITE), ("do óbvio para 2027.", WHITE)], size=96, anchor_bottom=True)
pill(im, "Veja no feed", right=False, y=1610, dark=True, fill=ORANGE + (255,), outline=False, size=34)
save(im, OUT + f"{SLUG}-02.png")

# 3. dica de roteiro
im = base("arequipa-2.jpg", (0.5, 0.5), bottom=0.7)
pill(im, "Dica de roteiro", y=TOP + 4)
cy0, cy1 = 1180, 1440
card(im, (M, cy0, 1080 - M, cy1), radius=40, fill=(255, 255, 255, 248), shadow=False)
d = ImageDraw.Draw(im)
d.text((M + 44, cy0 + 44), "PARA CIDADES NO ALTO", font=font(700, 28), fill=ORANGE)
text(im, (M + 44, cy0 + 96), "Deixe o primeiro dia leve: passeio curto, refeição leve e bastante água. Os passeios longos ficam para depois.",
     weight=500, size=40, fill=NAVY, maxw=936 - 88, lh=1.3)
headline(im, (M, cy0 - 40), [("Chegou lá no alto?", WHITE), ("Vá com calma.", (255, 200, 87))], size=92, anchor_bottom=True)
text(im, (M, 1480), "Na foto, o vulcão Misti, em Arequipa, no Peru.", size=32, fill=(230, 230, 236), maxw=920)
save(im, OUT + f"{SLUG}-03.png")

# 4. isso ou aquilo (tela dividida)
im = canvas(H, NAVY)
top = scrim(photo(FOT + "alicante-1.jpg", (1080, 960), (0.5, 0.55)), top=0.35, bottom=0.01, top_strength=0.55)
bot = photo(FOT + "el-calafate-1.jpg", (1080, 960), (0.5, 0.5))
im.alpha_composite(top, (0, 0))
im.alpha_composite(bot, (0, 960))
logo(im, y=TOP)
pill(im, "Isso ou aquilo?", y=TOP + 4)
d = ImageDraw.Draw(im)
for (lbl, yy) in [("Mar Mediterrâneo", 780), ("Gelo da Patagônia", 1060)]:
    f = font(800, 60)
    tw = d.textlength(lbl, font=f)
    card(im, (M, yy, M + tw + 72, yy + 110), radius=55, fill=WHITE, shadow=True)
    d = ImageDraw.Draw(im)
    d.text((M + 36, yy + 55), lbl, font=f, fill=NAVY, anchor="lm")
cx = 1080 - M - 70
d.ellipse((cx - 70, 960 - 70, cx + 70, 960 + 70), fill=ORANGE)
d.text((cx, 960), "ou", font=font(800, 56), fill=WHITE, anchor="mm")
pill(im, "Responda no direct", right=False, y=1640, dark=True, fill=ORANGE + (255,), outline=False, size=34)
save(im, OUT + f"{SLUG}-04.png")

# 5. plano grátis (fundo claro com foto no topo)
im = canvas(H)
FH = 1000
ph = photo(FOT + "jericoacoara-1.jpg", (1080, FH), (0.5, 0.5))
im.alpha_composite(ph, (0, 0))
fade = Image.new("RGBA", (1080, FH), (0, 0, 0, 0))
fd = ImageDraw.Draw(fade)
for yy in range(FH):
    a = int(255 * max(0, (yy - 600) / 400) ** 1.3)
    fd.line([(0, yy), (1080, yy)], fill=LIGHT + (a,))
for yy in range(340):
    a = int(140 * (1 - yy / 340))
    fd.line([(0, yy), (1080, yy)], fill=(5, 10, 30, max(a, 0)))
im.alpha_composite(fade, (0, 0))
logo(im, y=TOP)
pill(im, "Grátis, sem cartão", y=TOP + 4)
headline(im, (M, 960), [("Destrave sua", NAVY), ("viagem de graça.", ORANGE)], size=96)
items = ["Monte quantas viagens quiser, do seu jeito",
         "Use roteiros prontos e mude o que quiser",
         "Mande o link para quem vai junto",
         "Checklist e quanto a viagem vai custar"]
y = 1210
for s_ in items:
    d = ImageDraw.Draw(im)
    d.ellipse((M, y + 6, M + 40, y + 46), fill=ORANGE)
    d.line([(M + 11, y + 27), (M + 18, y + 34), (M + 30, y + 19)], fill=WHITE, width=5, joint="curve")
    yb, hb = text(im, (M + 68, y), s_, weight=600, size=42, fill=NAVY, maxw=936 - 68, lh=1.22)
    y = yb + hb + 40
pill(im, "Crie sua conta: link na bio", right=False, y=y + 20, dark=True, fill=ORANGE + (255,), outline=False, size=36)
save(im, OUT + f"{SLUG}-05.png")
print("ok")
