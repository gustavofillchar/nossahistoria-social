import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kit import *

FOT = os.path.join(REPO, "fotos", "")
SLUG = "2026-12-09-grupo-da-viagem"
OUT = os.path.join(REPO, "posts", SLUG, "")
os.makedirs(OUT, exist_ok=True)

# 1. capa com foto
im = scrim(photo(FOT + "amigos-viagem-1.jpg", (1080, 1350), (0.5, 0.35)), bottom=0.55, strength=0.9)
logo(im)
pill(im, "Viagem em grupo")
y, h = headline(im, (M, 1110), [("Viajar em grupo", WHITE), ("é ótimo.", WHITE), ("Organizar, nem tanto.", (255, 200, 87))],
                size=92, anchor_bottom=True)
text(im, (M, 1140), "Arraste e veja se o seu grupo também é assim.", size=40, fill=WHITE, maxw=900)
save(im, OUT + f"{SLUG}-01.png")

# 2. as perguntas do grupo (fundo claro, balões de conversa)
im = canvas()
logo(im, white=False)
pill(im, "Grupo da viagem", dark=False)
headline(im, (M, 200), [("As 3 perguntas que", NAVY), ("todo grupo repete.", ORANGE)], size=86)
d = ImageDraw.Draw(im)
bubbles = [("Ju", "Gente, que horas é o voo mesmo?", "07:12"),
           ("Rafa", "Alguém salvou o endereço da pousada?", "07:15"),
           ("Bia", "E no fim, quanto vai dar pra cada um?", "07:19")]
y = 470
for k, (who, msg, hr) in enumerate(bubbles):
    f = font(500, 38)
    tw = d.textlength(msg, font=f)
    bw = max(tw, 200) + 72
    x0 = M if k % 2 == 0 else 1080 - M - bw
    card(im, (x0, y, x0 + bw, y + 150), radius=34, fill=WHITE)
    d = ImageDraw.Draw(im)
    d.text((x0 + 36, y + 28), who, font=font(700, 28), fill=ORANGE)
    d.text((x0 + 36, y + 70), msg, font=f, fill=NAVY)
    d.text((x0 + bw - 36, y + 34), hr, font=font(500, 24), fill=MUTED, anchor="ra")
    y += 190
# contador de não lidas
pw, ph = pill(im, "248 mensagens não lidas", right=False, y=y + 10, dark=True, fill=NAVY + (255,), outline=False, size=32)
d = ImageDraw.Draw(im)
text(im, (M, 1210), "Marque aqui quem sempre faz essas perguntas.", weight=600, size=38, fill=MUTED, maxw=936)
save(im, OUT + f"{SLUG}-02.png")

# 3. a resposta: o link da viagem
im = canvas()
logo(im, white=False)
pill(im, "A resposta", dark=False)
headline(im, (M, 200), [("Responda com", NAVY), ("um link só.", ORANGE)], size=96)
cx0, cy0, cx1 = M, 450, 1080 - M
rows = [("Voo para Fortaleza", "Sexta · 07h40"),
        ("Transfer até Jeri", "Cerca de 5h"),
        ("Pousada", "Check-in 14h"),
        ("Quanto fica", "Valor por pessoa")]
ph_h = 280
card(im, (cx0, cy0, cx1, cy0 + ph_h + len(rows) * 80 + 24), radius=36)
ph = photo(FOT + "jericoacoara-3.jpg", (cx1 - cx0, ph_h), (0.5, 0.55))
grad = Image.new("RGBA", ph.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for yy in range(ph.height):
    a = int(185 * max(0, (yy - 90) / (ph.height - 90)))
    gd.line([(0, yy), (ph.width, yy)], fill=(5, 10, 30, a))
ph = Image.alpha_composite(ph, grad)
paste_round(im, ph, (cx0, cy0))
d = ImageDraw.Draw(im)
d.text((cx0 + 36, cy0 + 150), "Jeri com a turma", font=font(800, 52), fill=WHITE)
d.text((cx0 + 36, cy0 + 238), "Jericoacoara · 5 dias · 4 pessoas", font=font(500, 30), fill=WHITE, anchor="lm")
for k, (a, b) in enumerate(rows):
    yy = cy0 + ph_h + 22 + k * 80
    d.text((cx0 + 36, yy + 30), a, font=font(700, 32), fill=NAVY, anchor="lm")
    d.text((cx1 - 36, yy + 30), b, font=font(500, 30), fill=MUTED, anchor="rm")
    if k < len(rows) - 1:
        d.line([(cx0 + 36, yy + 68), (cx1 - 36, yy + 68)], fill=LINE, width=2)
ly = cy0 + ph_h + len(rows) * 80 + 24 + 56
pill(im, "viagens.destravel.app/jeri-com-a-turma", right=False, y=ly, dark=True, fill=NAVY + (255,), outline=False, size=30)
save(im, OUT + f"{SLUG}-03.png")

# 4. benefícios + comece grátis (fundo claro com foto no topo)
im = canvas()
FH = 460
ph = photo(FOT + "amigos-viagem-3.jpg", (1080, FH), (0.5, 0.47))
sh = Image.new("RGBA", ph.size, (0, 0, 0, 0))
sd = ImageDraw.Draw(sh)
for yy in range(FH):
    a = int(150 * max(0, 1 - yy / 200))
    sd.line([(0, yy), (1080, yy)], fill=(5, 10, 30, a))
im.alpha_composite(Image.alpha_composite(ph, sh), (0, 0))
logo(im, white=True)
pill(im, "No plano grátis")
headline(im, (M, FH + 44), [("Combine antes.", NAVY), ("Curta durante.", ORANGE)], size=92)
items = [("Todo mundo vê o mesmo roteiro", "Voos, hospedagem e o que fazer em cada dia, num link que abre no celular."),
         ("O custo fica claro antes", "Quanto a viagem vai custar, sem conta de padaria no grupo."),
         ("Quem vai junto não paga", "Seus amigos abrem o roteiro pelo link, direto no celular.")]
y = FH + 260
for a, b in items:
    d = ImageDraw.Draw(im)
    d.ellipse((M, y + 6, M + 34, y + 40), fill=ORANGE)
    d.line([(M + 9, y + 24), (M + 15, y + 30), (M + 25, y + 18)], fill=WHITE, width=5, joint="curve")
    d.text((M + 60, y), a, font=font(700, 40), fill=NAVY)
    yb, hb = text(im, (M + 60, y + 54), b, weight=500, size=32, fill=MUTED, maxw=936 - 60, lh=1.28)
    y = yb + hb + 36
text(im, (M, y + 4), "Envie para o grupo da próxima viagem.", weight=700, size=38, fill=NAVY, maxw=936)
pill(im, "Crie sua conta grátis em destravel.app", right=False, y=y + 70, dark=True, fill=ORANGE + (255,), outline=False, size=32)
print("fim do slide 4 em", y + 70 + 66)
save(im, OUT + f"{SLUG}-04.png")
print("ok")
