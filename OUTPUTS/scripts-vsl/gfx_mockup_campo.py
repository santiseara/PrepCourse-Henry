#!/usr/bin/env python3
"""Mockup de PLANOS PARA TU CAMPO, compuesto por codigo con fotos limpias (sin texto).

Uso: python3 gfx_mockup_campo.py <dir_fotos> <salida.png>
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FOTOS, OUT = sys.argv[1], sys.argv[2]
F = "/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/scripts-vsl/fonts"
W, H = 1448, 1086
AMB = (232, 163, 61); BLA = (255, 255, 255)

def fu(px, fam="BarlowCondensed-ExtraBold"):
    return ImageFont.truetype(os.path.join(F, fam + ".ttf"), px)
def anc(d, t, f):
    b = d.textbbox((0, 0), t, font=f); return b[2]-b[0], b[3]-b[1]
def fit(d, t, max_w, px0, fam="BarlowCondensed-ExtraBold"):
    px = px0
    while px > 6:
        f = fu(px, fam)
        if anc(d, t, f)[0] <= max_w: return f
        px -= 1
    return fu(6, fam)
def foto(n): return Image.open(os.path.join(FOTOS, n)).convert("RGB")
def cubrir(img, w, h):
    r = max(w/img.width, h/img.height)
    im2 = img.resize((max(1,int(img.width*r)), max(1,int(img.height*r))), Image.LANCZOS)
    x = (im2.width-w)//2; y = (im2.height-h)//2
    return im2.crop((x, y, x+w, y+h))
def sombra(base, box, blur=18, op=140):
    s = Image.new("RGBA", base.size, (0,0,0,0))
    ImageDraw.Draw(s).rectangle([box[0]+8, box[1]+12, box[2]+8, box[3]+12], fill=(0,0,0,op))
    base.alpha_composite(s.filter(ImageFilter.GaussianBlur(blur)))

# fondo
bg = cubrir(foto("03_horse.png"), W, H).filter(ImageFilter.GaussianBlur(8))
base = bg.convert("RGBA")
ov = Image.new("RGBA", (W, H), (0,0,0,0)); dv = ImageDraw.Draw(ov)
for y in range(H):
    dv.line([(0,y),(W,y)], fill=(16,38,18, min(int(160+80*(y/H)), 238)))
base.alpha_composite(ov)
d = ImageDraw.Draw(base)

# titulo
a, b = "PLANOS PARA ", "TU CAMPO"
f1 = fu(100); wa = anc(d,a,f1)[0]; wb = anc(d,b,f1)[0]; x = (W-wa-wb)/2
d.text((x, 54), a, font=f1, fill=BLA); d.text((x+wa, 54), b, font=f1, fill=AMB)
t2 = "120 PROYECTOS LISTOS PARA CONSTRUIR"
d.text((W/2, 178), t2, font=fit(d, t2, 980, 54), fill=BLA, anchor="ma")

# tapa
TX, TY, TW, TH = 310, 278, 330, 648
tapa = Image.new("RGBA", (TW, TH), (20, 46, 24, 255)); td = ImageDraw.Draw(tapa)
tapa.paste(cubrir(foto("06_workshop.png"), TW-28, 300), (14, 200))
td.text((TW/2, 34), "PLANOS PARA", font=fit(td,"PLANOS PARA",292,46), fill=BLA, anchor="ma")
td.text((TW/2, 92), "TU CAMPO", font=fit(td,"TU CAMPO",292,62), fill=AMB, anchor="ma")
td.text((TW/2, 160), "120 PROYECTOS LISTOS PARA CONSTRUIR",
        font=fit(td,"120 PROYECTOS LISTOS PARA CONSTRUIR",300,22,"Montserrat-ExtraBold"), fill=(226,232,224), anchor="ma")
td.rounded_rectangle([34, 566, TW-34, 610], radius=6, fill=(150, 112, 56))
td.text((TW/2, 574), "PLANO • MATERIALES • COSTO",
        font=fit(td,"PLANO • MATERIALES • COSTO",256,26,"Montserrat-ExtraBold"), fill=(255,248,232), anchor="ma")
td.rectangle([0,0,TW-1,TH-1], outline=(240,236,226), width=3)
sombra(base, (TX, TY, TX+TW, TY+TH)); base.alpha_composite(tapa, (TX, TY))

# lomos
LOMOS = [("1","AVES Y ANIMALES CHICOS",(44,92,52)),("2","GALPONES Y REFUGIOS",(36,70,112)),
         ("3","CORRALES Y CERCAS",(150,68,36)),("4","DEPÓSITO Y TALLER",(92,56,40)),
         ("5","AGUA EN EL CAMPO",(26,92,96)),("6","HUERTA, ABEJAS Y ALIMENTO",(72,98,44))]
lw, lh, lx = 48, TH, TX+TW+6
for i,(num,nom,col) in enumerate(LOMOS):
    lo = Image.new("RGBA",(lw,lh),col+(255,)); ld = ImageDraw.Draw(lo)
    ld.rectangle([0,0,lw-1,lh-1], outline=(238,234,224), width=2)
    ld.text((lw/2, 14), num, font=fu(40), fill=BLA, anchor="ma")
    ftx = fit(ld, nom, lh-150, 30, "Montserrat-ExtraBold")
    tw, th = anc(ld, nom, ftx)
    cap = Image.new("RGBA",(tw+10, th+18),(0,0,0,0))
    ImageDraw.Draw(cap).text((0,0), nom, font=ftx, fill=BLA)
    rot = cap.rotate(90, expand=True)
    lo.alpha_composite(rot, ((lw-rot.width)//2, 76))
    base.alpha_composite(lo, (lx+i*(lw+4), TY))

# tablet
TBX, TBY, TBW, TBH = 34, 340, 254, 440
tb = Image.new("RGBA",(TBW,TBH),(0,0,0,0)); bd = ImageDraw.Draw(tb)
bd.rounded_rectangle([0,0,TBW-1,TBH-1], radius=20, fill=(26,28,30))
pan = Image.new("RGBA",(TBW-24,TBH-28),(20,46,24,255)); pd = ImageDraw.Draw(pan)
pd.text((pan.width/2, 14), "UNA OBRA,", font=fit(pd,"UNA OBRA,",pan.width-34,40), fill=BLA, anchor="ma")
pd.text((pan.width/2, 52), "UNA HOJA", font=fit(pd,"UNA HOJA",pan.width-34,44), fill=AMB, anchor="ma")
pan.paste(cubrir(foto("01_starter.png"), pan.width-20, 112), (10, 104))
items = ["01  Plano y medidas","02  Lista de materiales","03  Costo estimado","04  Notas de armado"]
for i,it in enumerate(items):
    y = 234 + i*42
    pd.rounded_rectangle([10, y, pan.width-10, y+34], radius=6, fill=(246,243,234))
    pd.text((22, y+7), it, font=fit(pd, it, pan.width-46, 24, "Montserrat-ExtraBold"), fill=(40,40,36))
tb.alpha_composite(pan, (12, 14))
sombra(base, (TBX, TBY, TBX+TBW, TBY+TBH)); base.alpha_composite(tb, (TBX, TBY))

# bonos
BONOS = [("PRESUPUESTO","06_workshop.png"),("MUEBLES RÚSTICOS","09_honey.png"),
         ("HERRAMIENTAS","03_horse.png"),("RIEGO","01_starter.png"),("DISTRIBUCIÓN DEL CAMPO","09_honey.png")]
BX, BY, BW, BH = 980, 300, 116, 122
for i,(nom,f_) in enumerate(BONOS):
    w2 = BW*2+8 if i == 4 else BW
    cx = BX + (0 if i == 4 else (i % 2)*(BW+8))
    cy = BY + (i//2)*(BH+8)
    cel = Image.new("RGBA",(w2,BH),(30,30,28,255))
    cel.paste(cubrir(foto(f_), w2, BH), (0,0))
    cd = ImageDraw.Draw(cel)
    cd.rectangle([0,0,w2,28], fill=(16,38,18))
    cd.text((w2/2, 4), nom, font=fit(cd, nom, w2-10, 22, "Montserrat-ExtraBold"), fill=BLA, anchor="ma")
    cd.rectangle([0,0,w2-1,BH-1], outline=(226,222,212), width=2)
    base.alpha_composite(cel, (cx, cy))
d.text((BX+(BW*2+8)/2, BY-44), "5 BONOS DE REGALO",
       font=fit(d,"5 BONOS DE REGALO",BW*2+8,36), fill=AMB, anchor="ma")

# sellos
for i,(n,t) in enumerate([("120","PROYECTOS"),("6","VOLÚMENES"),("+5","BONOS")]):
    sx, cy, r = 1344, 352+i*146, 54
    d.ellipse([sx-r,cy-r,sx+r,cy+r], fill=(246,243,234))
    d.text((sx, cy-40), n, font=fit(d, n, 92, 56), fill=(28,52,28), anchor="ma")
    d.text((sx, cy+8), t, font=fit(d, t, 84, 17, "Montserrat-ExtraBold"), fill=(60,68,56), anchor="ma")

# barra de beneficios
BAR = H-116
d.rounded_rectangle([34, BAR, W-34, H-26], radius=10, fill=(14,34,17))
BEN = [("VE EL COSTO PRIMERO","Estimado antes de comprar"),("COMPRA EN UN VIAJE","Lista de materiales por obra"),
       ("CONSTRÚYELO TÚ MISMO","O dale el plano a quien te ayuda"),("CELULAR O IMPRESO","Ábrelo en plena obra")]
cw = (W-100)/4
for i,(aa,bb) in enumerate(BEN):
    cx = 50+cw*i+cw/2
    d.text((cx, BAR+22), aa, font=fit(d, aa, cw-26, 28, "Montserrat-ExtraBold"), fill=AMB, anchor="ma")
    d.text((cx, BAR+56), bb, font=fit(d, bb, cw-18, 20, "Montserrat-ExtraBold"), fill=(220,226,218), anchor="ma")
    if i: d.line([(50+cw*i, BAR+16),(50+cw*i, H-42)], fill=(60,86,58), width=2)

base.convert("RGB").save(OUT, quality=95)
print("ok", OUT)
