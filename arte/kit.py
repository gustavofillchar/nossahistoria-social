"""Kit de arte do destravel (Pillow). Formatos: feed 1080x1350, story 1080x1920."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

import os
AQUI = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(AQUI, "fonts", "figtree-{}.ttf")
NAVY = (1, 15, 73)
ORANGE = (240, 79, 14)
LIGHT = (247, 246, 243)
MUTED = (91, 97, 119)
WHITE = (255, 255, 255)
PEACH = (255, 234, 223)
LINE = (231, 229, 224)
M = 72  # margem


def font(w, s):
    return ImageFont.truetype(F.format(w), s)


def canvas(h=1350, bg=LIGHT):
    return Image.new("RGBA", (1080, h), bg + (255,))


def photo(path, size, focus=(0.5, 0.5)):
    im = Image.open(path).convert("RGB")
    return ImageOps.fit(im, size, Image.LANCZOS, centering=focus).convert("RGBA")


def scrim(im, top=0.25, bottom=0.62, strength=0.88, top_strength=0.45):
    """Escurece topo (logo) e base (texto) como nos posts de referência."""
    w, h = im.size
    g = Image.new("L", (1, h))
    for y in range(h):
        t = y / h
        a = 0
        if t < top:
            a = top_strength * (1 - t / top)
        if t > 1 - bottom:
            a = max(a, strength * ((t - (1 - bottom)) / bottom) ** 1.3)
        g.putpixel((0, y), int(255 * a))
    g = g.resize((w, h))
    dark = Image.new("RGBA", (w, h), (12, 16, 40, 255))
    dark.putalpha(g)
    return Image.alpha_composite(im, dark)


BRAND = os.path.join(os.path.dirname(AQUI), "brand", "logo", "")


def logo(im, white=True, x=M, y=72, h=56):
    """Logo oficial (brand/logo/). white=True: versão dark (ícone colorido, texto branco),
    para foto ou fundo escuro. white=False: versão light (texto azul-marinho), para fundo claro."""
    import cairosvg, io
    nome = "destravel-logo-horizontal-" + ("dark" if white else "light") + ".svg"
    png = cairosvg.svg2png(url=BRAND + nome, output_height=h * 3)
    lg = Image.open(io.BytesIO(png)).convert("RGBA")
    lg = lg.resize((int(lg.width * h / lg.height), h), Image.LANCZOS)
    im.alpha_composite(lg, (x, y))


def pill(im, text, right=True, y=78, dark=True, x=None, size=30, fill=None, color=None, outline=True):
    d = ImageDraw.Draw(im)
    f = font(500, size)
    tw = d.textlength(text, font=f)
    pw, ph = tw + 48, size + 26
    if x is None:
        x = 1080 - M - pw if right else M
    if fill is None:
        fill = (255, 255, 255, 40) if dark else (255, 255, 255, 255)
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle((x, y, x + pw, y + ph), radius=ph // 2, fill=fill,
                         outline=((255, 255, 255, 140) if dark else LINE + (255,)) if outline else None, width=2)
    im.alpha_composite(layer)
    d = ImageDraw.Draw(im)
    d.text((x + 24, y + ph / 2), text, font=f, fill=color or (WHITE if dark else NAVY), anchor="lm")
    return pw, ph


def wrap(d, text, f, maxw):
    out = []
    for para in text.split("\n"):
        line = ""
        for w in para.split(" "):
            t = (line + " " + w).strip()
            if d.textlength(t, font=f) <= maxw or not line:
                line = t
            else:
                out.append(line)
                line = w
        out.append(line)
    return out


def text(im, xy, s, weight=500, size=40, fill=WHITE, maxw=936, lh=1.25, anchor_bottom=False):
    """Escreve texto com quebra. Retorna a altura usada. anchor_bottom: y é a base do bloco."""
    d = ImageDraw.Draw(im)
    f = font(weight, size)
    lines = wrap(d, s, f, maxw)
    step = int(size * lh)
    hgt = step * len(lines)
    x, y = xy
    if anchor_bottom:
        y = y - hgt
    for i, ln in enumerate(lines):
        d.text((x, y + i * step), ln, font=f, fill=fill)
    return y, hgt


def headline(im, xy, parts, size=112, maxw=936, lh=1.0, anchor_bottom=False):
    """parts: lista de (texto, cor); cada parte começa em linha nova."""
    d = ImageDraw.Draw(im)
    f = font(800, size)
    lines = []
    for s, c in parts:
        for ln in wrap(d, s, f, maxw):
            lines.append((ln, c))
    step = int(size * lh)
    hgt = step * len(lines)
    x, y = xy
    if anchor_bottom:
        y = y - hgt
    for i, (ln, c) in enumerate(lines):
        d.text((x, y + i * step), ln, font=f, fill=c)
    return y, hgt


def card(im, box, radius=36, fill=WHITE, shadow=True):
    x0, y0, x1, y1 = box
    if shadow:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 14, x1, y1 + 14), radius=radius, fill=(1, 15, 73, 40))
        sh = sh.filter(ImageFilter.GaussianBlur(24))
        im.alpha_composite(sh)
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).rounded_rectangle(box, radius=radius, fill=fill)
    im.alpha_composite(layer)


def paste_round(im, ph, xy, radius=36, corners=(True, True, False, False)):
    mask = Image.new("L", ph.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, ph.width, ph.height), radius=radius, fill=255, corners=corners)
    ph = ph.copy()
    ph.putalpha(mask)
    im.alpha_composite(ph, xy)


def dots(im, n, active, y=1290, dark=True):
    d = ImageDraw.Draw(im)
    x = 1080 - M - (n * 22)
    for i in range(n):
        c = (WHITE if dark else NAVY) if i == active else ((255, 255, 255, 110) if dark else (1, 15, 73, 60))
        d.ellipse((x + i * 22, y, x + i * 22 + 10, y + 10), fill=c)


def save(im, path):
    im.convert("RGB").save(path, "PNG", optimize=True)
