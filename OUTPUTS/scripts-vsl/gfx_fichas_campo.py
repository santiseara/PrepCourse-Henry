#!/usr/bin/env python3
"""Fichas de proyecto de PLANOS PARA TU CAMPO, dibujadas por codigo (clon de las hojas del ganador).

Cada ficha es 1080x1920 sobre lienzo 1.20x (regla del 5/11: el editor le mete zoom y un
grafico exacto pierde cabecera y pie).

Uso: python3 gfx_fichas_campo.py <dir_fotos> <dir_salida>
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FOTOS, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
FD = "/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/scripts-vsl/fonts"
W, H = 1080, 1920
VERDE = (20, 59, 25); AMB = (218, 154, 39); CREMA = (247, 243, 234)
TINTA = (46, 42, 36); GRIS = (120, 116, 108); ROJO = (150, 56, 40)

def fu(px, fam="BarlowCondensed-ExtraBold"):
    return ImageFont.truetype(os.path.join(FD, fam + ".ttf"), px)
def anc(d, t, f):
    b = d.textbbox((0, 0), t, font=f); return b[2]-b[0], b[3]-b[1]
def fit(d, t, mw, px0, fam="BarlowCondensed-ExtraBold"):
    px = px0
    while px > 6:
        f = fu(px, fam)
        if anc(d, t, f)[0] <= mw: return f
        px -= 1
    return fu(6, fam)
def cubrir(img, w, h):
    r = max(w/img.width, h/img.height)
    im2 = img.resize((max(1,int(img.width*r)), max(1,int(img.height*r))), Image.LANCZOS)
    x=(im2.width-w)//2; y=(im2.height-h)//2
    return im2.crop((x,y,x+w,y+h))

def cota(d, x0, y0, x1, y1, txt, f, vert=False):
    d.line([(x0,y0),(x1,y1)], fill=GRIS, width=3)
    if vert:
        d.line([(x0-10,y0),(x0+10,y0)], fill=GRIS, width=3)
        d.line([(x1-10,y1),(x1+10,y1)], fill=GRIS, width=3)
        d.text((x0+18,(y0+y1)/2-14), txt, font=f, fill=TINTA)
    else:
        d.line([(x0,y0-10),(x0,y0+10)], fill=GRIS, width=3)
        d.line([(x1,y1-10),(x1,y1+10)], fill=GRIS, width=3)
        tw = anc(d, txt, f)[0]
        d.text(((x0+x1)/2-tw/2, y0-44), txt, font=f, fill=TINTA)

def dibujo(d, box, tipo):
    """esquema tecnico simple dentro de box (x0,y0,x1,y1)"""
    x0,y0,x1,y1 = box
    w = x1-x0; h = y1-y0
    f = fu(26, "Montserrat-ExtraBold")
    if tipo == "galpon":
        bx0,bx1 = x0+70, x1-70; by1 = y1-70; by0 = by1-h*0.42
        d.rectangle([bx0,by0,bx1,by1], outline=TINTA, width=4)
        d.polygon([(bx0-18,by0),(bx1+18,by0),((bx0+bx1)/2,by0-h*0.20)], outline=TINTA, width=4)
        d.rectangle([(bx0+bx1)/2-46,by1-h*0.24,(bx0+bx1)/2+46,by1], outline=TINTA, width=4)
        for k in (0.25,0.75):
            cx = bx0+(bx1-bx0)*k
            d.rectangle([cx-34,by0+h*0.08,cx+34,by0+h*0.19], outline=TINTA, width=3)
        cota(d, bx0, by1+40, bx1, by1+40, "6,00 m", f)
        cota(d, bx1+42, by0-h*0.20, bx1+42, by1, "3,20 m", f, vert=True)
    elif tipo == "corral":
        cx, cy = (x0+x1)/2, (y0+y1)/2+10
        r = min(w,h)*0.33
        d.ellipse([cx-r,cy-r*0.72,cx+r,cy+r*0.72], outline=TINTA, width=4)
        for k in range(16):
            import math
            a = k*math.pi/8
            d.line([(cx+r*0.97*math.cos(a), cy+r*0.70*math.sin(a)),(cx+r*math.cos(a), cy+r*0.72*math.sin(a))], fill=TINTA, width=6)
        d.line([(cx-r, cy+r*0.72),(cx-r*0.45, cy+r*0.72)], fill=CREMA, width=10)
        cota(d, cx-r, cy+r*0.72+56, cx+r, cy+r*0.72+56, "15,00 m", f)
    elif tipo == "tanque":
        tx = (x0+x1)/2
        d.rectangle([tx-90, y0+h*0.12, tx+90, y0+h*0.46], outline=TINTA, width=4)
        d.ellipse([tx-90, y0+h*0.09, tx+90, y0+h*0.15], outline=TINTA, width=4)
        for k in (-60,0,60):
            d.line([(tx+k, y0+h*0.46),(tx+k, y1-90)], fill=TINTA, width=4)
        d.line([(tx-90, y1-90),(tx+90, y1-90)], fill=TINTA, width=4)
        d.line([(x0+60, y0+h*0.28),(tx-90, y0+h*0.28)], fill=GRIS, width=4)
        d.polygon([(x0+60,y0+h*0.18),(x0+200,y0+h*0.30),(x0+60,y0+h*0.30)], outline=TINTA, width=3)
        cota(d, tx-90, y1-40, tx+90, y1-40, "1,80 m", f)
    elif tipo == "invernadero":
        bx0,bx1 = x0+70, x1-70; by1 = y1-80
        d.arc([bx0, by1-h*0.62, bx1, by1+h*0.30], 180, 360, fill=TINTA, width=5)
        d.line([(bx0,by1),(bx1,by1)], fill=TINTA, width=4)
        for k in range(1,5):
            cx = bx0+(bx1-bx0)*k/5
            import math
            rr = (bx1-bx0)/2; cy0 = by1 - (h*0.46)*math.sqrt(max(0,1-((cx-(bx0+bx1)/2)/rr)**2))
            d.line([(cx, cy0),(cx, by1)], fill=GRIS, width=3)
        cota(d, bx0, by1+44, bx1, by1+44, "4,00 m", f)
    else:  # gallinero
        bx0,bx1 = x0+90, x1-180; by1 = y1-80; by0 = by1-h*0.40
        d.rectangle([bx0,by0,bx1,by1], outline=TINTA, width=4)
        d.polygon([(bx0-16,by0),(bx1+16,by0),(bx1+16,by0-h*0.16),(bx0-16,by0-h*0.10)], outline=TINTA, width=4)
        d.rectangle([bx1,by0+h*0.10,bx1+110,by0+h*0.26], outline=TINTA, width=4)
        d.rectangle([bx0+50,by1-h*0.16,bx0+120,by1], outline=TINTA, width=3)
        for k in (0,1):
            d.line([(bx0+40+k*120, by1),(bx0+40+k*120, by1+44)], fill=TINTA, width=5)
        d.line([(bx1-60, by1),(bx1-60, by1+44)], fill=TINTA, width=5)
        cota(d, bx0, by1+86, bx1, by1+86, "3,00 m", f)
        cota(d, bx1+136, by0-h*0.16, bx1+136, by1, "2,10 m", f, vert=True)

def ficha(o, path):
    im = Image.new("RGB", (W, H), CREMA); d = ImageDraw.Draw(im)
    # cabecera
    d.rectangle([0,0,W,118], fill=VERDE)
    d.text((W/2, 28), o["vol"], font=fit(d,o["vol"],960,44,"Montserrat-ExtraBold"), fill=(226,232,224), anchor="ma")
    # titulo
    t = o["titulo"]; f = fit(d, t, 960, 104)
    d.text((W/2, 150), t, font=f, fill=VERDE, anchor="ma")
    d.line([(60, 280),(W-60, 280)], fill=AMB, width=6)
    # bloques
    def cab(n, txt, x, y, w_):
        d.rounded_rectangle([x, y, x+46, y+46], radius=8, fill=AMB)
        d.text((x+23, y+6), n, font=fu(34,"Montserrat-ExtraBold"), fill=(30,26,18), anchor="ma")
        d.text((x+60, y+4), txt, font=fit(d,txt,w_-70,40), fill=VERDE)
    cab("1", "PLANO Y MEDIDAS", 60, 310, 500)
    d.rectangle([60, 372, 540, 900], outline=(210,204,190), width=3)
    dibujo(d, (60, 372, 540, 900), o["dibujo"])
    cab("2", "LISTA DE MATERIALES", 572, 310, 448)
    d.rectangle([572, 372, 1020, 900], outline=(210,204,190), width=3)
    fm = fu(24, "Montserrat-ExtraBold")
    d.rectangle([572, 372, 1020, 416], fill=(234,228,214))
    d.text((588, 382), "MATERIAL", font=fm, fill=VERDE)
    d.text((842, 382), "MEDIDA", font=fm, fill=VERDE)
    d.text((970, 382), "CANT", font=fm, fill=VERDE)
    fr = fu(22, "Montserrat-ExtraBold")
    for i,(a,b,c) in enumerate(o["materiales"][:10]):
        y = 424 + i*45
        if i % 2: d.rectangle([572, y-6, 1020, y+38], fill=(241,237,226))
        d.text((588, y), a, font=fit(d,a,246,22,"Montserrat-ExtraBold"), fill=TINTA)
        d.text((842, y), b, font=fit(d,b,120,22,"Montserrat-ExtraBold"), fill=GRIS)
        d.text((994, y), c, font=fit(d,c,56,22,"Montserrat-ExtraBold"), fill=TINTA, anchor="ma")
    cab("3", "COSTO ESTIMADO", 60, 950, 500)
    d.rectangle([60, 1012, 540, 1242], fill=(240,236,224), outline=(210,204,190), width=3)
    d.rounded_rectangle([92, 1058, 508, 1140], radius=10, fill=AMB)
    d.text((300, 1070), "ESTIMADO INCLUIDO", font=fit(d,"ESTIMADO INCLUIDO",392,52), fill=(30,26,18), anchor="ma")
    d.text((300, 1166), "materiales antes de comprar", font=fu(26,"Montserrat-ExtraBold"), fill=GRIS, anchor="ma")
    cab("4", "NOTAS DE ARMADO", 572, 950, 448)
    d.rectangle([572, 1012, 1020, 1242], outline=(210,204,190), width=3)
    for i, paso in enumerate(o["pasos"][:4]):
        y = 1032 + i*54
        d.ellipse([590, y+2, 620, y+32], fill=VERDE)
        d.text((605, y+6), str(i+1), font=fu(22,"Montserrat-ExtraBold"), fill=CREMA, anchor="ma")
        d.text((634, y+4), paso, font=fit(d,paso,374,24,"Montserrat-ExtraBold"), fill=TINTA)
    # foto
    ph = 520
    im.paste(cubrir(Image.open(os.path.join(FOTOS, o["foto"])).convert("RGB"), W-120, ph), (60, 1284))
    d.rectangle([60, 1284, W-60, 1284+ph], outline=(210,204,190), width=3)
    d.text((W/2, 1848), "PLANO • MATERIALES • COSTO • NOTAS DE ARMADO",
           font=fit(d,"PLANO • MATERIALES • COSTO • NOTAS DE ARMADO",900,34,"Montserrat-ExtraBold"), fill=VERDE, anchor="ma")
    # lienzo 1.20x con el sobrante desenfocado
    big = Image.new("RGB", (int(W*1.20)//2*2, int(H*1.20)//2*2))
    bgf = cubrir(im, big.width, big.height).filter(ImageFilter.GaussianBlur(26))
    big.paste(bgf, (0,0))
    big.paste(im, ((big.width-W)//2, (big.height-H)//2))
    big.save(path, quality=95)

FICHAS = [
 dict(key="gallinero", vol="PLANOS PARA TU CAMPO™  ·  VOLUMEN 1", titulo="GALLINERO — 20 AVES",
      dibujo="gallinero", foto="01_starter.png",
      materiales=[("Postes tratados 10x10","3,00 m","4"),("Tirantes 5x10","2,40 m","12"),
                  ("Tablas 2,5x15","3,00 m","18"),("Chapa acanalada","3,00 m","5"),
                  ("Malla hexagonal","1,20 m x 10 m","1"),("Bisagras reforzadas","-","4"),
                  ("Tornillos de exterior","6 cm","1 caja"),("Pintura protectora","4 L","1"),
                  ("Nidos de madera","30x30 cm","4"),("Chapa de piso","3,00 m","2")],
      pasos=["Piso sobre 4 patas de 60 cm","Paneles laterales y frente","Puerta de acceso y rampa","Tirantes y chapa con alero"]),
 dict(key="galpon", vol="PLANOS PARA TU CAMPO™  ·  VOLUMEN 2", titulo="GALPÓN PARA CABRAS",
      dibujo="galpon", foto="03_horse.png",
      materiales=[("Postes tratados 15x15","3,60 m","6"),("Tirantes 5x15","4,80 m","10"),
                  ("Tablas machihembradas","3,60 m","26"),("Chapa acanalada","4,80 m","8"),
                  ("Portón corredizo","1,20 m","2"),("Riel y herrajes","2,40 m","2"),
                  ("Hormigón para bases","Bolsa 40 kg","9"),("Tornillos tirafondo","10 cm","1 caja"),
                  ("Comederos de madera","1,20 m","2"),("Pintura protectora","10 L","1")],
      pasos=["Hormigona las seis bases","Estructura de techo a un agua","Cierra los tres laterales","Frente abierto hacia el norte"]),
 dict(key="corral", vol="PLANOS PARA TU CAMPO™  ·  VOLUMEN 3", titulo="CORRAL REDONDO 15 m",
      dibujo="corral", foto="03_horse.png",
      materiales=[("Postes tratados 12x12","2,40 m","24"),("Travesaños 5x15","3,00 m","48"),
                  ("Tranquera de 1,20 m","-","1"),("Hormigón para bases","Bolsa 40 kg","24"),
                  ("Tornillos tirafondo","12 cm","1 caja"),("Arena para piso","m³","6"),
                  ("Grava de base","m³","4"),("Pintura protectora","10 L","1"),
                  ("Herrajes de tranquera","-","1 juego"),("Alambre de atado","Rollo","1")],
      pasos=["Marca el círculo con cuerda","Postes cada 1,90 m","Tres travesaños por tramo","Monta la tranquera de 1,20"]),
 dict(key="deposito", vol="PLANOS PARA TU CAMPO™  ·  VOLUMEN 4", titulo="DEPÓSITO DE HERRAMIENTAS",
      dibujo="galpon", foto="06_workshop.png",
      materiales=[("Postes tratados 10x10","2,70 m","6"),("Tirantes 5x10","3,60 m","10"),
                  ("Tablas 2,5x15","2,40 m","34"),("Chapa acanalada","3,60 m","6"),
                  ("Puerta de madera","0,90 m","1"),("Ventana fija","60x60 cm","1"),
                  ("Hormigón para bases","Bolsa 40 kg","6"),("Estantes 2,5x30","2,40 m","6"),
                  ("Tornillos de exterior","6 cm","1 caja"),("Pintura protectora","10 L","1")],
      pasos=["Piso elevado sobre vigas","Paredes con hueco de puerta","Chapa con 10 cm de alero","Estantes contra el fondo"]),
 dict(key="agua", vol="PLANOS PARA TU CAMPO™  ·  VOLUMEN 5", titulo="RECOLECCIÓN DE AGUA DE LLUVIA",
      dibujo="tanque", foto="09_honey.png",
      materiales=[("Tanque de 1.100 L","-","1"),("Canaleta de chapa","3,00 m","4"),
                  ("Bajada de PVC","110 mm","3"),("Filtro de hojas","-","1"),
                  ("Base de bloques","40x20 cm","12"),("Canilla de bronce","3/4\"","1"),
                  ("Manguera reforzada","1/2\" x 20 m","1"),("Soportes de canaleta","-","10"),
                  ("Sellador de techos","1 kg","1"),("Teflón y uniones","-","1 juego")],
      pasos=["Canaleta con 1 cm de caída","Base nivelada de bloques","Bajada al filtro de hojas","Filtro conectado al tanque"]),
 dict(key="invernadero", vol="PLANOS PARA TU CAMPO™  ·  VOLUMEN 6", titulo="INVERNADERO TÚNEL 4 x 6 m",
      dibujo="invernadero", foto="01_starter.png",
      materiales=[("Caño galvanizado","1/2\" x 6 m","12"),("Caño de unión","1/2\" x 4 m","4"),
                  ("Film térmico 150 micrones","6 m x 10 m","1"),("Listones de madera","2,40 m","12"),
                  ("Grampas de sujeción","-","60"),("Varillas de anclaje","60 cm","12"),
                  ("Puerta de marco liviano","0,80 m","1"),("Malla antiáfidos","2 m x 4 m","1"),
                  ("Alambre tensor","Rollo","1"),("Tornillos autoperforantes","2,5 cm","1 caja")],
      pasos=["Varillas cada 1,00 m","Curva los caños de arco","Únelos en la cumbrera","Tensa y grampa el film"]),
]

for f_ in FICHAS:
    p = os.path.join(OUT, "ficha_%s.png" % f_["key"])
    ficha(f_, p); print("ok", p)
