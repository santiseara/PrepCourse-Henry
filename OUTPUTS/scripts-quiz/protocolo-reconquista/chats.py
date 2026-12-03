# -*- coding: utf-8 -*-
"""Rehace las capturas de chat del quiz Protocolo de la Reconquista:
texto en voseo argentino, nitidez 2x, fotos recortadas de las originales."""
from PIL import Image, ImageDraw, ImageFont
import os

SRC = os.environ.get("SRC", "img")          # carpeta con las webp del original
OUT = os.environ.get("OUT", "nuevas")        # carpeta de salida
os.makedirs(OUT, exist_ok=True)

BG      = (11, 20, 26)
BUBBLE  = (32, 44, 51)
OUTB    = (93, 78, 255)      # burbuja saliente (DM de Instagram)
TXT     = (233, 237, 239)
TIME    = (134, 150, 160)
F_REG   = "/System/Library/Fonts/Helvetica.ttc"
EMOJI   = "/System/Library/Fonts/Apple Color Emoji.ttc"

tile = Image.open(os.path.join("build", "bg_tile.png")).convert("RGB")


def font(px):
    return ImageFont.truetype(F_REG, px)


def wrap(draw, text, fnt, maxw):
    out, line = [], ""
    for w in text.split(" "):
        t = (line + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw or not line:
            line = t
        else:
            out.append(line); line = w
    if line:
        out.append(line)
    return out


def background(w, h):
    """Fondo de WhatsApp con el patrón real del original, espejado para que no se vean costuras."""
    t = tile.resize((tile.width * 2, tile.height * 2), Image.LANCZOS)
    bg = Image.new("RGB", (w, h), BG)
    ty = 0; row = 0
    while ty < h:
        tx = 0; col = 0
        while tx < w:
            p = t
            if col % 2: p = p.transpose(Image.FLIP_LEFT_RIGHT)
            if row % 2: p = p.transpose(Image.FLIP_TOP_BOTTOM)
            bg.paste(p, (tx, ty)); tx += t.width; col += 1
        ty += t.height; row += 1
    return bg


def rounded(size, radius, color):
    im = Image.new("RGBA", size, (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], radius, fill=color)
    return im


def render(name, width, items, font_ratio=0.045, photo=None):
    """items: ('in'|'out', texto, hora) | ('photo', hora|None) | ('fwd', [(t,hora)], hora) | ('stamp', texto) | ('bar',)"""
    W = width * 2
    fs = int(W * font_ratio)
    f_t, f_h = font(fs), font(int(fs * 0.72))
    pad, gap, radius = int(W * 0.035), int(fs * 0.62), int(fs * 0.62)
    maxb = int(W * 0.78)
    inner = int(fs * 0.60)
    lh = int(fs * 1.34)

    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    blocks, H = [], pad

    for it in items:
        kind = it[0]
        if kind in ("in", "out"):
            lines = wrap(probe, it[1], f_t, maxb - inner * 2 - int(fs * 0.4))
            tw = max(probe.textlength(l, font=f_t) for l in lines)
            hw = probe.textlength(it[2] or "", font=f_h)
            bw = int(max(tw, 0) + inner * 2)
            if len(lines) == 1 and it[2]:
                bw = int(min(maxb, tw + inner * 2 + hw + int(fs * 0.8)))
            bw = max(bw, int(fs * 4))
            bh = lh * len(lines) + inner * 2 - int(fs * 0.25)
            if it[2] and (len(lines) > 1 or bw >= maxb - 4):
                bh += int(fs * 0.80)
            blocks.append((kind, lines, it[2], bw, bh))
            H += bh + gap
        elif kind == "photo":
            ph = photo.copy()
            pw = int(W * 0.70)
            ph = ph.resize((pw, int(ph.height * pw / ph.width)), Image.LANCZOS)
            blocks.append(("photo", ph, it[1], pw + int(fs * 0.5), ph.height + int(fs * 0.5)))
            H += ph.height + int(fs * 0.5) + gap
        elif kind == "fwd":
            sub = [wrap(probe, t, font(int(fs * 0.78)), int(W * 0.56)) for t, _ in it[1]]
            sh = sum(len(s) * int(fs * 1.06) + int(fs * 1.25) for s in sub) + int(fs * 1.7)
            blocks.append(("fwd", (it[1], sub), it[2], int(W * 0.72), sh))
            H += sh + gap
        elif kind == "stamp":
            blocks.append(("stamp", it[1], None, 0, int(fs * 1.9)))
            H += int(fs * 1.9) + gap
        elif kind == "bar":
            blocks.append(("bar", None, None, 0, int(fs * 3.1)))
            H += int(fs * 3.1)
    H += pad

    img = background(W, H)
    d = ImageDraw.Draw(img)
    y = pad
    for kind, a, hora, bw, bh in blocks:
        if kind in ("in", "out"):
            x = pad if kind == "in" else W - pad - bw
            col = BUBBLE if kind == "in" else OUTB
            img.paste(rounded((bw, bh), radius, col), (x, y), rounded((bw, bh), radius, col))
            ty = y + inner - int(fs * 0.12)
            for ln in a:
                d.text((x + inner, ty), ln, font=f_t, fill=TXT)
                ty += lh
            if hora:
                d.text((x + bw - inner * 0.6, y + bh - inner * 0.55), hora, font=f_h,
                       fill=TIME if kind == "in" else (225, 222, 255), anchor="rs")
        elif kind == "photo":
            pw, phh = a.size
            cont = rounded((pw + int(fs * 0.5), phh + int(fs * 0.5)), radius, BUBBLE)
            img.paste(cont, (pad, y), cont)
            m = rounded((pw, phh), int(radius * 0.8), (255, 255, 255, 255))
            img.paste(a, (pad + int(fs * 0.25), y + int(fs * 0.25)), m)
            if hora:
                d.text((pad + pw - int(fs * 0.3), y + phh - int(fs * 0.25)), hora, font=f_h,
                       fill=(255, 255, 255), anchor="rs",
                       stroke_width=max(1, int(fs * 0.06)), stroke_fill=(0, 0, 0))
        elif kind == "fwd":
            txts, sub = a
            card = rounded((bw, bh), radius, BUBBLE)
            img.paste(card, (pad, y), card)
            fsm = font(int(fs * 0.78)); fhm = font(int(fs * 0.60))
            yy = y + int(fs * 0.55)
            for (t, hh), lines in zip(txts, sub):
                wmax = max(ImageDraw.Draw(img).textlength(l, font=fsm) for l in lines)
                mw = int(wmax + fs * 1.0 + ImageDraw.Draw(img).textlength(hh, font=fhm))
                mw = min(mw, bw - int(fs * 0.9))
                mh = len(lines) * int(fs * 1.06) + int(fs * 0.75)
                mb = rounded((mw, mh), int(radius * 0.7), (42, 57, 66))
                img.paste(mb, (pad + int(fs * 0.45), yy), mb)
                ty = yy + int(fs * 0.28)
                for ln in lines:
                    d.text((pad + int(fs * 0.85), ty), ln, font=fsm, fill=TXT)
                    ty += int(fs * 1.06)
                d.text((pad + int(fs * 0.45) + mw - int(fs * 0.35), yy + mh - int(fs * 0.22)),
                       hh, font=fhm, fill=TIME, anchor="rs")
                yy += mh + int(fs * 0.5)
            if hora:
                d.text((pad + bw - int(fs * 0.5), y + bh - int(fs * 0.3)), hora, font=f_h, fill=TIME, anchor="rs")
        elif kind == "stamp":
            d.text((W // 2, y + int(fs * 0.5)), a, font=f_h, fill=TIME, anchor="ma")
        elif kind == "bar":
            bar = rounded((W - pad * 2, int(fs * 2.3)), int(fs * 1.15), (32, 44, 51))
            img.paste(bar, (pad, y + int(fs * 0.3)), bar)
            r = int(fs * 0.85)
            cx, cy = pad + int(fs * 1.35), y + int(fs * 1.45)
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(78, 96, 255))
            d.text((cx + int(fs * 1.6), cy), "Mensaje...", font=f_t, fill=TIME, anchor="lm")
        y += bh + gap

    img.save(os.path.join(OUT, name + ".png"))
    return img.size


def photo_of(src, box):
    return Image.open(os.path.join(SRC, src)).convert("RGB").crop(box)


SIZES = {}
# ───────────────────────── dep1 ─────────────────────────
SIZES["dep1"] = render("dep1", 560, [
    ("in", "no tenés idea de la confianza que siento ahora", "12:12"),
    ("in", "antes ella ni siquiera miraba mis mensajes", "12:12"),
    ("in", "hoy estamos juntos de nuevo y más felices que nunca", "12:12"),
    ("photo", None),
], photo=photo_of("dep1.webp", (20, 283, 380, 741)))

# ───────────────────────── dep2 ─────────────────────────
SIZES["dep2"] = render("dep2", 560, [
    ("in", "Renata, es increíble que recién ahora me dé cuenta de cuántos errores cometía antes", "10:07"),
    ("in", "Qué suerte que encontré tu protocolo antes de perderla para siempre", "10:07"),
    ("photo", None),
], photo=photo_of("dep2.webp", (22, 262, 382, 726)))

# ───────────────────────── dep3 ─────────────────────────
SIZES["dep3"] = render("dep3", 560, [
    ("photo", None),
    ("in", "Solo tu protocolo podía lograr esto, Renata", "21:14"),
    ("in", "Como ya te dije, me arrepentí mucho de lo que hice y no sabía cómo tener una segunda oportunidad con ella", "21:14"),
    ("in", "Y mirános acá juntos de nuevo", "21:15"),
], photo=photo_of("dep3.webp", (25, 8, 380, 440)))

# ───────────────────────── dep4 ─────────────────────────
SIZES["dep4"] = render("dep4", 500, [
    ("in", "Hoy la relación está mucho más liviana.", "19:08"),
    ("in", "Usé una de esas formas de pedir perdón que venían en el bono.", "19:40"),
    ("in", "Hablé de la manera correcta, sin drama.", "19:40"),
    ("in", "Ella se quedó como paralizada, con cara de quien recibió un choque emocional.", "19:40"),
    ("in", "Creo que realmente entró en su mente.", "19:41"),
    ("fwd", [("Esa forma en que me pediste disculpas ayer…", "19:34"),
             ("Me tocó de una manera que no estaba esperando", "19:34"),
             ("Fue sincero, ¿sabés? Tocó de verdad", "19:34")], "19:41"),
], font_ratio=0.042)

# ───────────────────────── dep5 ─────────────────────────
SIZES["dep5"] = render("dep5", 640, [
    ("in", "Perdón, solo quería decirte que extraño lo nuestro.", "18:32"),
    ("in", "Solo quería hablar con vos", "18:32"),
    ("in", "En cuanto puedas, llamame para que podamos charlar.", "18:33"),
    ("in", "Necesito hablar con vos urgente.", "18:34"),
    ("in", "Tengo muchas ganas de vos.", "18:35"),
], font_ratio=0.042)

# ───────────────────────── dep6 ─────────────────────────
SIZES["dep6"] = render("dep6", 640, [
    ("in", "Estaba escéptico cuando hice el diagnóstico, pensé que era una estafa más", "10:31"),
    ("in", "Recibí mi protocolo personalizado y lo puse en práctica", "10:31"),
    ("in", "Después de una semana, la mujer de la que estaba separado hacía 7 meses me mandó un mensaje queriendo verme", "10:32"),
    ("in", "Ya arreglamos nuestro reencuentro y estoy muy agradecido, Renata Camargo", "10:32"),
], font_ratio=0.042)

# ───────────────────────── dep6-pv ─────────────────────────
SIZES["dep6-pv"] = render("dep6-pv", 430, [
    ("in", "La parte del placer femenino es muy interesante", "20:03"),
    ("in", "La chica se quedó mirándome después de nuestra noche como pensando: “¿quién sos vos?”", "20:03"),
    ("in", "Cambió todo en la cama.", "20:03"),
    ("in", "Me faltaba eso y no lo sabía.", "20:03"),
    ("photo", None),
], font_ratio=0.044, photo=photo_of("dep6-pv.webp", (15, 222, 268, 505)))

# ───────────────────────── dep7-pv ─────────────────────────
SIZES["dep7-pv"] = render("dep7-pv", 430, [
    ("stamp", "18:55"),
    ("in", "Estoy viendo los anuncios de ustedes, pero yo ya probé el plan.", None),
    ("in", "Y muchas gracias, de verdad, me di cuenta de un montón de errores que estaba cometiendo.", None),
    ("in", "Estaba totalmente perdido", None),
    ("in", "Sin el plan no hubiera funcionado, y no tendría a mi esposa de vuelta… me equivoqué muy feo con ella.", None),
    ("out", "¡Me alegra un montón que hayas arreglado tu relación con ella, Martín!", None),
    ("bar",),
], font_ratio=0.044)

# ───────────────────────── dep8-pv ─────────────────────────
SIZES["dep8-pv"] = render("dep8-pv", 430, [
    ("in", "Buenas noches.", "23:05"),
    ("in", "Dra., mirá con quién vine a encontrarme hoy temprano", "23:05"),
    ("in", "Ella me dijo que no aguantaba más estar tanto tiempo sin verme, muchas gracias, gracias a Dios salió todo bien.", "23:05"),
    ("photo", None),
], font_ratio=0.044, photo=photo_of("dep8-pv.webp", (10, 222, 300, 415)))

# ───────────────────────── dep9-pv ─────────────────────────
SIZES["dep9-pv"] = render("dep9-pv", 430, [
    ("in", "Recién ahora entendí cuántas pavadas hacía antes.", "19:06"),
    ("in", "Casi la pierdo para siempre.", "19:06"),
    ("photo", None),
    ("in", "Hoy la relación está mucho más liviana.", "19:08"),
], font_ratio=0.044, photo=photo_of("dep9-pv.webp", (12, 188, 285, 468)))

for k, v in SIZES.items():
    print(k, v)
