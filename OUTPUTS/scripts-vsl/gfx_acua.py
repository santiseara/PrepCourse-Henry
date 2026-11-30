# -*- coding: utf-8 -*-
"""Hojas de referencia del producto ATELIER BOTANICO (acuarela de flores, AR 2026-11-30).

Clona la hoja que el ganador (Clara Hayes / floralsketch.com) mete a mitad de sus videos:
pagina crema flotando sobre el fondo desenfocado, titulo serif enorme en carmin, bajada en
italica, parrafo, Materiales y Colores sugeridos con seis muestras, pastilla "PUNTOS CLAVE"
con la lista numerada, y a la derecha la flor terminada mas la grilla de pasos.

Las fotos de flor salen del b-roll (fuente 2 de la regla de las imagenes), recortadas.
Uso: python3 gfx_acua.py <workdir>
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W = sys.argv[1]
SRC = os.path.join(W, 'gfx', 'src')
OUT = os.path.join(W, 'gfx'); os.makedirs(OUT, exist_ok=True)

LIENZO = (1080, 1920)
PW, PH = 900, 1300                      # la hoja
CARMIN = (167, 24, 48)
TINTA = (46, 40, 38)
GRIS = (104, 96, 92)
CREMA = (253, 251, 247)

F_TIT = '/System/Library/Fonts/Supplemental/Bodoni 72.ttc'
F_SER = '/System/Library/Fonts/Supplemental/Baskerville.ttc'
F_GEO = '/System/Library/Fonts/Supplemental/Georgia.ttf'
F_GEOB = '/System/Library/Fonts/Supplemental/Georgia Bold.ttf'
F_GEOI = '/System/Library/Fonts/Supplemental/Georgia Italic.ttf'


def f(path, size, idx=0):
    try:
        return ImageFont.truetype(path, size, index=idx)
    except Exception:
        return ImageFont.truetype(F_GEO, size)


def parrafo(d, txt, x, y, ancho, fnt, fill, interlinea):
    """Escribe txt justificado a la izquierda dentro de <ancho>. Devuelve la y final."""
    pal, linea = txt.split(), ''
    for p in pal:
        t = (linea + ' ' + p).strip()
        if d.textlength(t, font=fnt) > ancho and linea:
            d.text((x, y), linea, font=fnt, fill=fill); y += interlinea; linea = p
        else:
            linea = t
    if linea:
        d.text((x, y), linea, font=fnt, fill=fill); y += interlinea
    return y


def etiquetado(d, lab, txt, x, y, ancho, fnt, inter, fl=None, color=None):
    fl = fl or f(F_GEOB, 19)
    color = color or TINTA
    d.text((x, y), lab, font=fl, fill=color)
    x0 = x + d.textlength(lab + ' ', font=fl)
    pal, linea, primera = txt.split(), '', True
    while pal:
        xx = x0 if primera else x
        aa = ancho - (x0 - x) if primera else ancho
        linea = ''
        while pal:
            t = (linea + ' ' + pal[0]).strip()
            if d.textlength(t, font=fnt) > aa and linea:
                break
            linea = t; pal.pop(0)
        d.text((xx, y), linea, font=fnt, fill=color)
        y += inter; primera = False
    return y


def recorte(nombre, box, destino):
    im = Image.open(os.path.join(SRC, nombre)).convert('RGB').crop(box)
    return im.resize(destino, Image.LANCZOS)


def ornamento(d, cx, y, w=120):
    d.line((cx - w, y, cx - 18, y), fill=CARMIN, width=2)
    d.line((cx + 18, y, cx + w, y), fill=CARMIN, width=2)
    for s in (-1, 1):
        d.ellipse((cx + s * 10 - 4, y - 4, cx + s * 10 + 4, y + 4), fill=CARMIN)


def hoja(cfg, destino):
    pg = Image.new('RGB', (PW, PH), CREMA)
    d = ImageDraw.Draw(pg)
    MX = 46
    COL = 392                       # ancho de la columna izquierda
    RX = MX + COL + 34              # arranque de la columna derecha
    RW = PW - RX - MX

    # --- cabecera
    y = 34
    fh = f(F_GEO, 19)
    t = cfg['proyecto']
    tw = d.textlength(t, font=fh)
    d.text(((PW - tw) / 2, y), t, font=fh, fill=CARMIN)
    ornamento(d, int((PW - tw) / 2 - 70), y + 11, 56)
    ornamento(d, int((PW + tw) / 2 + 70), y + 11, 56)
    d.line((MX, y + 34, PW - MX, y + 34), fill=(222, 208, 200), width=1)

    # --- columna derecha: flor terminada
    ry = 92
    alto_hero = 1.26 if cfg.get('sin_pasos') else 0.86
    hero = recorte(cfg['hero'][0], cfg['hero'][1], (RW, int(RW * alto_hero)))
    pg.paste(hero, (RX, ry))
    ry += hero.height + 14

    gw = (RW - 10) // 2
    gh = int(gw * 0.78)
    if cfg.get('sin_pasos'):
        # pagina de apertura del proyecto: en vez de la grilla de pasos, otras cuatro del cuaderno
        d.text((RX, ry), 'Otras flores de este bloque', font=f(F_GEOI, 18), fill=GRIS)
        ry += 26
        for i, (nm, bx) in enumerate(cfg['otras']):
            pg.paste(recorte(nm, bx, (gw, gh)), (RX + (i % 2) * (gw + 10), ry + (i // 2) * (gh + 10)))
        ry += 2 * (gh + 10) + 6
    else:
        # --- grilla de pasos 2x3
        for i, (nm, bx) in enumerate(cfg['pasos']):
            px = RX + (i % 2) * (gw + 10)
            py = ry + (i // 2) * (gh + 10)
            pg.paste(recorte(nm, bx, (gw, gh)), (px, py))
            d2 = ImageDraw.Draw(pg)
            d2.ellipse((px + 8, py + 8, px + 38, py + 38), fill=CARMIN)
            n = str(i + 1)
            fn = f(F_GEOB, 18)
            d2.text((px + 23 - d2.textlength(n, font=fn) / 2, py + 14), n, font=fn, fill=(255, 255, 255))
        ry += 3 * (gh + 10) + 6

    # --- nota de taller
    nota = Image.new('RGBA', (RW, 118), (0, 0, 0, 0))
    dn = ImageDraw.Draw(nota)
    dn.rounded_rectangle((0, 0, RW, 118), 56, fill=(250, 226, 229, 255))
    pg.paste(nota, (RX, ry), nota)
    d.text((RX + 26, ry + 18), 'Nota de taller:', font=f(F_GEOB, 19), fill=CARMIN)
    parrafo(d, cfg['nota'], RX + 26, ry + 44, RW - 52, f(F_GEOI, 18), TINTA, 24)

    # --- columna izquierda
    y = 108
    ft = f(F_TIT, 92)
    d.text((MX, y), cfg['flor'], font=ft, fill=CARMIN)
    y += 110
    fi = f(F_GEOI, 23)
    for ln in cfg['bajada']:
        d.text((MX + (COL - d.textlength(ln, font=fi)) / 2, y), ln, font=fi, fill=GRIS)
        y += 31
    y += 14
    fb = f(F_SER, 19)
    y = parrafo(d, cfg['intro'], MX, y, COL, fb, TINTA, 24)
    y += 14
    y = etiquetado(d, 'Materiales:', cfg['materiales'], MX, y, COL, fb, 25)
    y += 6
    y = etiquetado(d, 'Colores sugeridos:', cfg['colores_txt'], MX, y, COL, fb, 25)
    y += 10
    # muestras
    sw, sh = 72, 42
    for i, (col, nom) in enumerate(cfg['muestras']):
        sx = MX + (i % 3) * (sw + 46)
        sy = y + (i // 3) * (sh + 48)
        d.rounded_rectangle((sx, sy, sx + sw, sy + sh), 10, fill=col)
        fn = f(F_GEO, 15)
        for j, ln in enumerate(nom.split('|')):
            d.text((sx + (sw - d.textlength(ln, font=fn)) / 2, sy + sh + 5 + j * 17), ln, font=fn, fill=GRIS)
    y += 2 * (sh + 48) + 2
    y = parrafo(d, cfg['cuerpo2'], MX, y, COL, fb, TINTA, 24)
    y += 16

    # --- puntos clave
    caja_y0 = y
    y += 50
    for i, (tit, txt) in enumerate(cfg['puntos']):
        d.ellipse((MX + 16, y + 2, MX + 40, y + 26), fill=CARMIN)
        fn = f(F_GEOB, 15)
        d.text((MX + 28 - d.textlength(str(i + 1), font=fn) / 2, y + 6), str(i + 1), font=fn, fill=(255, 255, 255))
        y = etiquetado(d, tit + ':', txt, MX + 50, y + 2, COL - 80, f(F_SER, 17), 21, fl=f(F_GEOB, 17))
        y += 6
    d.rounded_rectangle((MX, caja_y0 + 18, MX + COL, max(y, caja_y0 + 60)), 14, outline=(226, 212, 204), width=2)
    pill = 'PUNTOS CLAVE'
    fp = f(F_GEOB, 19)
    pw = d.textlength(pill, font=fp) + 40
    d.rounded_rectangle((MX + 14, caja_y0, MX + 14 + pw, caja_y0 + 36), 18, fill=CARMIN)
    d.text((MX + 34, caja_y0 + 7), pill, font=fp, fill=(255, 255, 255))
    if y > PH - 80:
        print('  AVISO: la columna izquierda se pasa %d px' % (y - (PH - 80)))

    # --- pie
    pie = cfg['pie']
    fpie = f(F_GEOI, 19)
    pw2 = d.textlength(pie, font=fpie)
    d.line((MX, PH - 62, PW - MX, PH - 62), fill=(222, 208, 200), width=1)
    d.text(((PW - pw2) / 2, PH - 52), pie, font=fpie, fill=CARMIN)

    # --- fondo: el mismo plano desenfocado, como el ganador
    bg = Image.open(os.path.join(SRC, cfg['fondo'])).convert('RGB')
    bg = bg.resize(LIENZO, Image.LANCZOS).filter(ImageFilter.GaussianBlur(26))
    bg = Image.blend(bg, Image.new('RGB', LIENZO, (214, 206, 194)), 0.25)
    sombra = Image.new('RGBA', LIENZO, (0, 0, 0, 0))
    ds = ImageDraw.Draw(sombra)
    px, py = (LIENZO[0] - PW) // 2, (LIENZO[1] - PH) // 2
    ds.rectangle((px + 10, py + 16, px + PW + 10, py + PH + 16), fill=(0, 0, 0, 90))
    bg = Image.alpha_composite(bg.convert('RGBA'), sombra.filter(ImageFilter.GaussianBlur(18))).convert('RGB')
    bg.paste(pg, (px, py))
    bg.save(destino, quality=94)
    print(destino, bg.size)


HOJAS = {
    'hoja_hibisco.jpg': dict(
        proyecto='Proyecto 14 · Florales tropicales', flor='Hibisco',
        bajada=['Pintá pétalos abiertos y translúcidos', 'con un centro intenso y los bordes', 'apenas desflecados.'],
        intro='El hibisco es ideal para practicar aguadas amplias. Los pétalos son finos y se abren casi planos, '
              'así que conviene mojar la hoja y dejar que el color corra solo. Lo que hace a esta flor es el '
              'contraste: naranjas luminosos contra un corazón fucsia saturado.',
        materiales='pincel redondo del 6 o del 8, pincel de detalle del 1, papel de acuarela, agua limpia, lápiz, goma y paleta.',
        colores_txt='naranja cálido, durazno, fucsia, carmín profundo, verde savia y ocre.',
        muestras=[((247, 168, 108), 'Naranja|cálido'), ((250, 203, 176), 'Durazno'), ((203, 42, 110), 'Fucsia'),
                  ((158, 22, 56), 'Carmín|profundo'), ((138, 155, 92), 'Verde|savia'), ((186, 139, 62), 'Ocre')],
        cuerpo2='Empezá con un contorno suave a lápiz: cinco pétalos abiertos alrededor de un centro chico, dejando '
                'que alguno se superponga. Evitá la simetría perfecta.',
        puntos=[('Mojá la hoja', 'pasá agua limpia sobre el pétalo entero antes del primer color.'),
                ('Primera aguada', 'durazno bien diluido de afuera hacia el centro.'),
                ('Centro fucsia', 'con el papel todavía húmedo, soltá el fucsia en el medio.'),
                ('Venas', 'ya seco, líneas finas de carmín desde el centro hacia la punta.')],
        nota='Si el naranja se te va al marrón, levantá color con un pincel limpio y apenas húmedo mientras todavía brilla.',
        pie='Atelier Botánico · Página 29',
        hero=('C_46.jpg', (96, 376, 648, 830)), fondo='C_30.jpg',
        pasos=[('C_18.jpg', (150, 430, 620, 800)), ('C_20.jpg', (150, 430, 620, 800)),
               ('C_22.jpg', (150, 430, 620, 800)), ('C_24.jpg', (150, 430, 620, 800)),
               ('C_26.jpg', (150, 430, 620, 800)), ('C_28.jpg', (150, 430, 620, 800))]),
    'hoja_amapola.jpg': dict(
        proyecto='Proyecto 7 · Florales expresivas', flor='Amapola', sin_pasos=True,
        bajada=['Pintá pétalos sueltos y translúcidos,', 'con pliegues dramáticos y un centro', 'oscuro bien marcado.'],
        intro='La amapola es perfecta para practicar movimiento. Los pétalos son finos, arrugados y nunca del todo '
              'prolijos, así que te conviene dejar el dibujo suelto y las aguadas transparentes. Lo lindo de esta flor '
              'es el contraste entre el rojo luminoso y el centro oscuro, casi de tinta.',
        materiales='pincel redondo del 6 o del 8, pincel de detalle del 1 o del 2, papel de acuarela, agua limpia, lápiz, goma y paleta.',
        colores_txt='rojo cálido, rojo frío, carmín profundo, siena tostada, verde savia y negro marfil.',
        muestras=[((226, 90, 86), 'Rojo|cálido'), ((196, 44, 72), 'Rojo|frío'), ((150, 20, 52), 'Carmín|profundo'),
                  ((158, 78, 36), 'Siena|tostada'), ((138, 155, 92), 'Verde|savia'), ((56, 52, 50), 'Negro|marfil')],
        cuerpo2='Arrancá con un contorno liviano a lápiz: cuatro o cinco pétalos sueltos alrededor de un centro '
                'chico, algunos superpuestos y doblados hacia adentro.',
        puntos=[('Pétalos sueltos', 'líneas curvas y desparejas, con algún pliegue insinuado.'),
                ('Aguada transparente', 'un pétalo por vez, mojado sobre mojado.'),
                ('Pliegues', 'con la aguada todavía húmeda, tocá carmín cerca de la base.'),
                ('Centro negro', 'ya seco, un óvalo oscuro chico y estambres cortos alrededor.')],
        nota='Si el rojo se te carga de más, levantá color mientras está húmedo con un pincel limpio y sediento. La amapola tiene que brillar, no aplanarse.',
        pie='Atelier Botánico · Página 12',
        hero=('C_44.jpg', (44, 418, 706, 834)), fondo='C_44.jpg',
        otras=[('C_46.jpg', (120, 392, 648, 830)), ('C_37.jpg', (176, 452, 648, 828)),
               ('D_36.jpg', (120, 380, 640, 790)), ('C_50.jpg', (60, 300, 700, 816))],
        pasos=[('C_18.jpg', (150, 430, 620, 800)), ('C_20.jpg', (150, 430, 620, 800)),
               ('C_22.jpg', (150, 430, 620, 800)), ('C_24.jpg', (150, 430, 620, 800)),
               ('C_26.jpg', (150, 430, 620, 800)), ('C_28.jpg', (150, 430, 620, 800))]),
    'hoja_magnolia.jpg': dict(
        proyecto='Proyecto 21 · Flores de rama', flor='Magnolia',
        bajada=['Pintá pétalos anchos y carnosos,', 'con una sola capa de color y la luz', 'reservada en el papel.'],
        intro='La magnolia enseña algo que sirve para todas: dónde NO poner color. Los pétalos son anchos y lisos, '
              'así que la luz queda en el blanco del papel desde la primera aguada. Si la tapás, no vuelve.',
        materiales='pincel redondo del 8, pincel de detalle del 2, papel de acuarela de grano fino, agua limpia, lápiz y paleta.',
        colores_txt='rosa viejo, magenta, vino, gris cálido, verde oliva y siena.',
        muestras=[((224, 150, 166), 'Rosa|viejo'), ((190, 62, 108), 'Magenta'), ((132, 34, 62), 'Vino'),
                  ((164, 152, 142), 'Gris|cálido'), ((136, 142, 90), 'Verde|oliva'), ((158, 110, 64), 'Siena')],
        cuerpo2='Dibujá tres pétalos grandes al frente y dos atrás, apenas asomando. La rama entra en diagonal desde '
                'abajo: es lo que le da peso a la composición.',
        puntos=[('Reservá la luz', 'marcá a lápiz dónde va el blanco antes de mojar nada.'),
                ('Aguada pareja', 'rosa viejo bien diluido de borde a borde, sin cortes.'),
                ('Volumen', 'magenta en la sombra de cada pétalo, con el papel húmedo.'),
                ('Pliegue central', 'una línea de vino finita, seca sobre seca.')],
        nota='Trabajá un pétalo por vez y dejalo secar antes de pisar el de al lado: si se tocan húmedos se funden y perdés el borde.',
        pie='Atelier Botánico · Página 44',
        hero=('D_36.jpg', (70, 330, 700, 870)), fondo='D_32.jpg',
        pasos=[('D_20.jpg', (120, 380, 640, 790)), ('D_24.jpg', (120, 380, 640, 790)),
               ('D_28.jpg', (120, 380, 640, 790)), ('D_32.jpg', (120, 380, 640, 790)),
               ('D_34.jpg', (120, 380, 640, 790)), ('D_36.jpg', (120, 380, 640, 790))]),
}

for nombre, cfg in HOJAS.items():
    hoja(cfg, os.path.join(OUT, nombre))
