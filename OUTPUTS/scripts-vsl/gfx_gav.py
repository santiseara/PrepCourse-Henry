# -*- coding: utf-8 -*-
"""Montaje de un ad de Gel de Arroz Violeta, calcado de la edicion de Dra. Hana Seo (4/12/2026).

  - subtitulos MAYUSCULA, Poppins ExtraBold blanco con borde negro, 3 palabras por placa,
    LA PALABRA CLAVE EN AMARILLO (como ellos).
  - placa de titular arriba, caja blanca redondeada con texto negro, los primeros segundos.
  - cierre: placa blanca redondeada "TOCA ABAJO" + flecha blanca, los ultimos segundos.
Uso: python3 gfx_gav.py <entrada.mp4> <salida.mp4> "<TITULAR>" [segundos_titular]
"""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

ENT, SAL = sys.argv[1], sys.argv[2]
TITULAR = sys.argv[3] if len(sys.argv) > 3 else ""
SEG_TIT = float(sys.argv[4]) if len(sys.argv) > 4 else 4.0
SEG_CTA = float(os.environ.get("SEG_CTA", "6.0"))
FUENTES = os.path.expanduser("~/.claude/skills/antes-despues-ia/fuentes")
NEGRA = FUENTES + "/Poppins-Black.ttf"
TMP = "/private/tmp/claude-501/s/446134576468/scratchpad/gav_build"
os.makedirs(TMP, exist_ok=True)
base = os.path.basename(SAL).replace(".mp4", "")

CLAVE = set("""violeta arroz coreano coreana corea gel miel botox receta gratis cara piel arrugas
colageno firme firmeza lisa cuello ojos frente lineas surco noche generaciones familia cremas
fortuna consultorio cincuenta anos mascarilla ritual espesa olla cucharada refrigerador""".split())

def run(c): subprocess.run(c, check=True)
def probe(f):
    # el ffprobe de esta Mac es un shim que solo da la duracion: el tamano se lee de ffmpeg -i
    e = subprocess.run(["ffmpeg","-hide_banner","-i",f], capture_output=True, text=True).stderr
    w, h = map(int, re.search(r"Video:.*?,\s(\d{2,5})x(\d{2,5})", e).groups())
    dur = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration",
                                "-of","default=nw=1:nk=1",f], capture_output=True, text=True).stdout.strip())
    return w, h, dur

W, H, DUR = probe(ENT)

# ---- 1. palabras con tiempos
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
segs, _ = m.transcribe(ENT, language="es", word_timestamps=True)
pal = [(w.start, w.end, w.word.strip()) for s in segs for w in (s.words or []) if w.word.strip()]

def limpia(p): return re.sub(r"[^a-záéíóúñ]", "", p.lower()).translate(str.maketrans("áéíóú","aeiou"))

# ---- 2. placas de 3 palabras
PPP = 3
placas = []
for i in range(0, len(pal), PPP):
    g = pal[i:i+PPP]
    a, b = g[0][0], g[-1][1]
    txt = []
    for _, _, p in g:
        up = p.upper()
        txt.append(("{\\c&H00D4FF&}%s{\\c&HFFFFFF&}" % up) if limpia(p) in CLAVE else up)
    placas.append((a, b, " ".join(txt)))
for j in range(len(placas)-1):
    placas[j] = (placas[j][0], min(placas[j][1], placas[j+1][0]), placas[j][2])

def ts(t):
    h = int(t//3600); mm = int(t%3600//60); s = t%60
    return f"{h}:{mm:02d}:{s:05.2f}"

ass = f"{TMP}/{base}.ass"
open(ass,"w").write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Poppins ExtraBold,{int(H/20)},&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,0,0,1,{int(H/230)},{int(H/700)},2,{int(W*0.07)},{int(W*0.07)},{int(H*0.315)},1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "".join(f"Dialogue: 0,{ts(a)},{ts(b)},S,,0,0,0,,{t}\n" for a,b,t in placas))

# ---- 3. placas PNG (titular arriba y cierre)
def caja(texto, ancho_max, alto_px, radio, color_fondo=(255,255,255,255), color_texto=(17,17,17,255), lineas=None):
    f = ImageFont.truetype(NEGRA, alto_px)
    ls = lineas or [texto]
    d0 = ImageDraw.Draw(Image.new("RGBA",(10,10)))
    anchos = [d0.textbbox((0,0), l, font=f)[2] for l in ls]
    pad_x, pad_y = int(alto_px*0.65), int(alto_px*0.42)
    w = max(anchos) + pad_x*2
    h = int(alto_px*1.32)*len(ls) + pad_y*2
    img = Image.new("RGBA",(w,h),(0,0,0,0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0,0,w-1,h-1], radius=radio, fill=color_fondo)
    y = pad_y
    for l,a in zip(ls,anchos):
        d.text(((w-a)//2, y), l, font=f, fill=color_texto); y += int(alto_px*1.32)
    return img

ov = []
filtros = []
idx = 1
if TITULAR:
    ls = TITULAR.upper().split("|")
    im = caja("", int(W*0.86), int(H*0.026), int(H*0.012), lineas=[l.strip() for l in ls])
    if im.width > W*0.9:
        r = (W*0.9)/im.width; im = im.resize((int(im.width*r), int(im.height*r)), Image.LANCZOS)
    p = f"{TMP}/{base}-tit.png"; im.save(p); ov.append(p)
    filtros.append(f"[v0][{idx}:v]overlay=x=(W-w)/2:y={int(H*0.085)}:enable='lt(t,{SEG_TIT})'[v{idx}]"); idx += 1

# cierre: caja TOCA ABAJO + flecha
alto = int(H*0.030)
im = caja("TOCA ABAJO", int(W*0.6), alto, int(alto*1.1), lineas=["TOCA ABAJO"])
fl = Image.new("RGBA",(int(alto*1.5), int(alto*1.6)),(0,0,0,0))
d = ImageDraw.Draw(fl)
w2,h2 = fl.size
d.rectangle([int(w2*0.36), 0, int(w2*0.64), int(h2*0.55)], fill=(255,255,255,255))
d.polygon([(int(w2*0.10), int(h2*0.45)), (int(w2*0.90), int(h2*0.45)), (w2//2, h2)], fill=(255,255,255,255))
comb = Image.new("RGBA",(max(im.width, fl.width), im.height + int(alto*0.35) + fl.height),(0,0,0,0))
comb.paste(im, ((comb.width-im.width)//2, 0), im)
comb.paste(fl, ((comb.width-fl.width)//2, im.height + int(alto*0.35)), fl)
p = f"{TMP}/{base}-cta.png"; comb.save(p); ov.append(p)
T_CTA = max(0.0, DUR - SEG_CTA)
filtros.append(f"[v{idx-1}][{idx}:v]overlay=x=(W-w)/2:y={int(H*0.755)}:enable='gte(t,{T_CTA:.2f})'[vf]")

# ---- 4. render
m2 = subprocess.run(["ffmpeg","-hide_banner","-i",ENT,"-af","loudnorm=I=-14:TP=-1.5:print_format=json","-f","null","-"],
                    capture_output=True, text=True).stderr
gdb = -14 - float(re.search(r'"input_i"\s*:\s*"([-\d.]+)"', m2).group(1))
cadena = f"[0:v]ass={ass}:fontsdir={FUENTES}[v0];" + ";".join(filtros)
cmd = ["ffmpeg","-v","error","-y","-i",ENT]
for p in ov: cmd += ["-i", p]
cmd += ["-filter_complex", cadena, "-map","[vf]","-map","0:a",
        "-af", f"volume={gdb:.2f}dB,alimiter=limit=0.89",
        "-c:v","libx264","-crf","20","-preset","medium","-pix_fmt","yuv420p",
        "-c:a","aac","-b:a","160k","-ar","48000","-movflags","+faststart", SAL]
run(cmd)
print(f"OK {SAL} · {DUR:.1f}s · {len(placas)} placas · titular {SEG_TIT}s · CTA desde {T_CTA:.1f}s · ganancia {gdb:+.1f} dB")
