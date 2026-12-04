# -*- coding: utf-8 -*-
"""Montaje de un ad de Gel de Arroz Violeta, calcado de la edicion de Dra. Hana Seo (4/12/2026).

Medido sobre sus 10 creativos mas duplicados y replicado aca:
  - CORTE DE ENCUADRE cada ~5 s (ellos: 50 cortes en 3:06, 34 en 0:31) siempre en el limite de una
    frase, alternando abierto / medio / cerrado. Sin esto el ad es un plano fijo y grita IA.
  - subtitulos MAYUSCULA, Poppins ExtraBold blanco con borde negro, 3 palabras por placa,
    LA PALABRA CLAVE EN AMARILLO (como ellos).
  - placa de titular arriba, caja blanca redondeada con texto negro, los primeros segundos.
  - cierre: placa blanca redondeada "TOCA ABAJO" + flecha blanca, los ultimos segundos.
  - SIN SILENCIOS: los huecos de mas de HUECO s se recortan y el corte cae en un cambio de encuadre,
    asi el salto no se ve. Despues todo se acelera x VEL (imagen y audio juntos: no rompe el lipsync).
  - CAMA MUSICAL de las pistas de Santiago ([[guiones-y-anuncios]] 26/11), preparada con cama_acm.py
    y con ducking real contra la voz. Render en dos pasos (regla de [[infinity-3d]]).
Uso: python3 gfx_gav.py <entrada.mp4> <salida.mp4> "<TITULAR con | de salto>" [segundos_titular]
Env: VEL=1.10  HUECO=0.26  CORTE=4.8  SEG_CTA=6.0  MUSICA=<mp3>  MUS_DB=-9  DUCK=8
"""
import os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

ENT, SAL = sys.argv[1], sys.argv[2]
TITULAR = sys.argv[3] if len(sys.argv) > 3 else ""
SEG_TIT = float(sys.argv[4]) if len(sys.argv) > 4 else 4.0
SEG_CTA = float(os.environ.get("SEG_CTA", "6.0"))
CORTE   = float(os.environ.get("CORTE", "4.8"))
VEL     = float(os.environ.get("VEL", "1.10"))
HUECO   = float(os.environ.get("HUECO", "0.26"))
MUSICA  = os.environ.get("MUSICA", os.path.expanduser(
    "~/Desktop/gel-arroz-violeta/anuncios/musica/nastelbom-advertising-424209.mp3"))
# la cama NO se fija en dB a ciegas: se mide el habla real y se la deja MUS_BAJO dB por debajo
# (regla de [[mini-plaster-studio]] 25/11: el music_db del plan no es la distancia que uno escucha)
MUS_BAJO = float(os.environ.get("MUS_BAJO", "16"))   # objetivo MEDIDO en el mix final
# insertos: fotos que tapan la imagen (el audio sigue corriendo), con paneo lento para que no sean estaticas.
# formato "ruta.png:inicio:fin,otra.png:inicio:fin", tiempos del video ya recortado y antes de acelerar.
INSERTOS = [x for x in os.environ.get("INSERTOS", "").split(",") if x.strip()]
FUENTES = os.path.expanduser("~/.claude/skills/antes-despues-ia/fuentes")
NEGRA   = FUENTES + "/Poppins-Black.ttf"
CAMA    = os.path.expanduser("~/PrepCourse-Henry/OUTPUTS/scripts-vsl/cama_acm.py")
TMP = "/private/tmp/claude-501/s/446134576468/scratchpad/gav_build"
os.makedirs(TMP, exist_ok=True)
base = os.path.basename(SAL).replace(".mp4", "")

CLAVE = set("""violeta arroz coreano coreana corea gel miel botox receta gratis cara piel arrugas
colageno firme firmeza lisa cuello ojos frente lineas surco noche generaciones familia cremas
fortuna consultorio cincuenta anos mascarilla ritual espesa olla cucharada refrigerador vidrio
porcelana manchas elasticidad""".split())

def run(c): subprocess.run(c, check=True)
def probe(f):
    # el ffprobe de esta Mac es un shim que solo da la duracion: el tamano se lee de ffmpeg -i
    e = subprocess.run(["ffmpeg","-hide_banner","-i",f], capture_output=True, text=True).stderr
    w, h = map(int, re.search(r"Video:.*?,\s(\d{2,5})x(\d{2,5})", e).groups())
    fps = float(re.search(r"([\d.]+) fps", e).group(1))
    dur = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration",
                                "-of","default=nw=1:nk=1",f], capture_output=True, text=True).stdout.strip())
    return w, h, fps, dur

W, H, FPS, DUR0 = probe(ENT)
q = lambda x: round(round(x*FPS)/FPS, 4)

# ---- 1. palabras con tiempos
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
segs, _ = m.transcribe(ENT, language="es", word_timestamps=True)
pal = [(w.start, w.end, w.word.strip()) for s in segs for w in (s.words or []) if w.word.strip()]

# ---- 1b. tramos a conservar: fuera los silencios
lo = q(max(0.0, pal[0][0] - 0.22)); hi = q(min(DUR0, pal[-1][1] + 0.38))
ints = [[lo, hi]]
for (a1,b1,_), (a2,_,_) in zip(pal, pal[1:]):
    if a2 - b1 > HUECO and lo < a2 < hi:
        ints[-1][1] = q(b1 + 0.10); ints.append([q(a2 - 0.10), hi])
ints = [[a,b] for a,b in ints if b-a > 0.08]
def mapa(x):
    acc = 0.0
    for a,b in ints:
        if x <= b: return acc + max(0.0, x-a)
        acc += b-a
    return acc
DUR = sum(b-a for a,b in ints)
quitado = DUR0 - DUR

rec = f"{TMP}/{base}-rec.mov"
fc, cat = [], ""
for k,(a,b) in enumerate(ints):
    fd = min(0.012, (b-a)/4)
    fc.append(f"[0:v]trim=start={a}:end={b},setpts=PTS-STARTPTS[v{k}]")
    fc.append(f"[0:a]atrim=start={a}:end={b},asetpts=PTS-STARTPTS,aresample=48000,"
              f"afade=t=in:d={fd},afade=t=out:st={b-a-fd:.4f}:d={fd}[a{k}]")
    cat += f"[v{k}][a{k}]"
fc.append(f"{cat}concat=n={len(ints)}:v=1:a=1[v][a]")
run(["ffmpeg","-v","error","-y","-i",ENT,"-filter_complex",";".join(fc),"-map","[v]","-map","[a]",
     "-r",str(FPS),"-c:v","libx264","-crf","16","-preset","fast","-c:a","pcm_s16le","-ar","48000",rec])

# ---- 2. placas de 3 palabras, en tiempos ya recortados
def limpia(p): return re.sub(r"[^a-záéíóúñ]","",p.lower()).translate(str.maketrans("áéíóú","aeiou"))
PPP, placas = 3, []
for i in range(0, len(pal), PPP):
    g = pal[i:i+PPP]
    a, b = mapa(g[0][0]), mapa(g[-1][1])
    if b <= a: continue
    txt = [("{\\c&H00D4FF&}%s{\\c&HFFFFFF&}" % p.upper()) if limpia(p) in CLAVE else p.upper()
           for _,_,p in g]
    placas.append((a, b, " ".join(txt)))
for j in range(len(placas)-1):
    placas[j] = (placas[j][0], min(placas[j][1], placas[j+1][0]), placas[j][2])

def ts(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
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

# ---- 2b. cortes de encuadre: cada CORTE s, en el limite de una placa.
# Los puntos donde se quito silencio son cortes OBLIGADOS: ahi el salto queda tapado.
oblig = []
acc = 0.0
for a,b in ints[:-1]:
    acc += b-a; oblig.append(round(acc,3))
ZOOM = [1.0, 1.13, 1.27, 1.13]
tramos, ult, niv = [], 0.0, 0
for a,b,_ in placas:
    if a - ult >= CORTE or any(abs(a-o) < 0.45 for o in oblig):
        if a - ult >= 1.6:
            tramos.append((ult, a, niv)); ult = a; niv = (niv+1) % len(ZOOM)
tramos.append((ult, DUR+1, niv))
por_nivel = {}
for a,b,n in tramos:
    if n: por_nivel.setdefault(n, []).append((a,b))

pre, FUENTE_V = [], "[0:v]"
if por_nivel:
    pre.append(f"[0:v]split={1+len(por_nivel)}" + "".join(f"[b{k}]" for k in range(1+len(por_nivel))) + ";")
    ent = "[b0]"
    for k,n in enumerate(sorted(por_nivel), start=1):
        z = ZOOM[n]; zw, zh = (int(W*z)//2)*2, (int(H*z)//2)*2
        dx, dy = (zw-W)//2, int((zh-H)*0.30)   # al cerrar, el cuadro sube hacia la cara
        pre.append(f"[b{k}]scale={zw}:{zh},crop={W}:{H}:{dx}:{dy},setsar=1[z{k}];")
        en = "+".join(f"between(t,{a:.2f},{b:.2f})" for a,b in por_nivel[n])
        sal_ = f"[o{k}]" if k < len(por_nivel) else "[vz]"
        pre.append(f"{ent}[z{k}]overlay=0:0:enable='{en}'{sal_};")
        ent = sal_
    FUENTE_V = "[vz]"

# ---- 2c. insertos de foto (el "antes", la consulta, la foto de las dos)
ins_in = []
if INSERTOS:
    ent = FUENTE_V
    for k, spec in enumerate(INSERTOS):
        ruta, a_, b_ = spec.rsplit(":", 2)
        # los tiempos se dan sobre el CRUDO y se mapean al video ya recortado
        a_, b_ = mapa(float(a_)), mapa(float(b_))
        dur_i = max(0.25, b_ - a_)
        zw, zh = (int(W*1.14)//2)*2, (int(H*1.14)//2)*2
        dx, dy = (zw-W)/2, (zh-H)/2
        x = f"-{dx:.0f}+{dx*0.55:.0f}*sin(t*0.45)"
        y = f"-{dy:.0f}-{dy*0.45:.0f}*cos(t*0.35)"
        # REGLA 4/12: el paneo se renderiza APARTE, finito y ya a tamano final.
        # Meter el PNG con -loop 1 y overlay por expresion dentro del grafo grande
        # hacia que ffmpeg girara horas y escribiera un intermedio de 700 MB.
        clip = f"{TMP}/{base}-ins{k}.mov"
        run(["ffmpeg","-v","error","-y","-loop","1","-framerate",str(FPS),
             "-t",f"{dur_i:.3f}","-i",os.path.expanduser(ruta.strip()),
             "-filter_complex",
             f"[0:v]scale={zw}:{zh}:force_original_aspect_ratio=increase,crop={zw}:{zh},setsar=1[z];"
             f"color=c=black:s={W}x{H}:r={FPS}:d={dur_i:.3f}[bg];"
             f"[bg][z]overlay=x='{x}':y='{y}'[o]",
             "-map","[o]","-r",str(FPS),"-c:v","libx264","-crf","18","-preset","veryfast",
             "-pix_fmt","yuv420p", clip])
        ins_in.append(clip)
        # se corre al momento justo con tpad (negro antes, que nunca se ve por el enable)
        pre.append(f"[ins{k}]tpad=start_duration={a_:.3f}:start_mode=add:color=black,setsar=1[ip{k}];")
        sal_ = f"[oi{k}]" if k < len(INSERTOS)-1 else "[vi]"
        pre.append(f"{ent}[ip{k}]overlay=x=0:y=0:eof_action=pass:"
                   f"enable='between(t,{a_:.2f},{b_:.2f})'{sal_};")
        ent = sal_
    FUENTE_V = "[vi]"

# ---- 3. placas PNG (titular arriba y cierre)
def caja(alto_px, radio, lineas):
    f = ImageFont.truetype(NEGRA, alto_px)
    d0 = ImageDraw.Draw(Image.new("RGBA",(10,10)))
    anchos = [d0.textbbox((0,0), l, font=f)[2] for l in lineas]
    px, py = int(alto_px*0.65), int(alto_px*0.42)
    w = max(anchos)+px*2; h = int(alto_px*1.32)*len(lineas)+py*2
    img = Image.new("RGBA",(w,h),(0,0,0,0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0,0,w-1,h-1], radius=radio, fill=(255,255,255,255))
    y = py
    for l,a in zip(lineas,anchos):
        d.text(((w-a)//2, y), l, font=f, fill=(17,17,17,255)); y += int(alto_px*1.32)
    return img

ov, filtros, idx = [], [], 1 + len(ins_in)
if TITULAR:
    im = caja(int(H*0.026), int(H*0.012), [l.strip() for l in TITULAR.upper().split("|")])
    if im.width > W*0.9:
        r = (W*0.9)/im.width; im = im.resize((int(im.width*r), int(im.height*r)), Image.LANCZOS)
    p = f"{TMP}/{base}-tit.png"; im.save(p); ov.append(p)
    filtros.append(f"[v0][{idx}:v]overlay=x=(W-w)/2:y={int(H*0.085)}:enable='lt(t,{SEG_TIT*VEL:.2f})'[v{idx}]"); idx += 1

alto = int(H*0.030)
im = caja(alto, int(alto*1.1), ["TOCA ABAJO"])
fl = Image.new("RGBA",(int(alto*1.5), int(alto*1.6)),(0,0,0,0))
d = ImageDraw.Draw(fl); w2,h2 = fl.size
d.rectangle([int(w2*0.36), 0, int(w2*0.64), int(h2*0.55)], fill=(255,255,255,255))
d.polygon([(int(w2*0.10),int(h2*0.45)),(int(w2*0.90),int(h2*0.45)),(w2//2,h2)], fill=(255,255,255,255))
comb = Image.new("RGBA",(max(im.width,fl.width), im.height+int(alto*0.35)+fl.height),(0,0,0,0))
comb.paste(im, ((comb.width-im.width)//2, 0), im)
comb.paste(fl, ((comb.width-fl.width)//2, im.height+int(alto*0.35)), fl)
p = f"{TMP}/{base}-cta.png"; comb.save(p); ov.append(p)
T_CTA = max(0.0, DUR - SEG_CTA*VEL)
filtros.append(f"[v{idx-1}][{idx}:v]overlay=x=(W-w)/2:y={int(H*0.755)}:enable='gte(t,{T_CTA:.2f})'[vo]")

# ---- 4. paso 1: video con grafica, acelerado
m2 = subprocess.run(["ffmpeg","-hide_banner","-i",rec,"-af","loudnorm=I=-14:TP=-1.5:print_format=json",
                     "-f","null","-"], capture_output=True, text=True).stderr
gdb = -14 - float(re.search(r'"input_i"\s*:\s*"([-\d.]+)"', m2).group(1))
paso1 = f"{TMP}/{base}-p1.mp4"
etq = "".join(f"[{k+1}:v]null[ins{k}];" for k in range(len(ins_in)))
cadena = (etq + "".join(pre) + f"{FUENTE_V}ass={ass}:fontsdir={FUENTES}[v0];" + ";".join(filtros)
          + f";[vo]setpts=PTS/{VEL}[vf]")
cmd = ["ffmpeg","-v","error","-y","-i",rec]
for p_ in ins_in: cmd += ["-i", p_]
for p_ in ov: cmd += ["-i", p_]
cmd += ["-filter_complex", cadena, "-map","[vf]","-map","0:a",
        "-af", f"volume={gdb:.2f}dB,atempo={VEL},alimiter=limit=0.89",
        "-r", str(FPS), "-c:v","libx264","-crf","19","-preset","medium","-pix_fmt","yuv420p",
        "-c:a","pcm_s16le","-ar","48000", paso1.replace(".mp4",".mov")]
run(cmd); paso1 = paso1.replace(".mp4",".mov")
DURF = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration",
                             "-of","default=nw=1:nk=1",paso1], capture_output=True, text=True).stdout.strip())

# ---- 5. paso 2: cama musical con ducking, y union sin recomprimir el video
cama = f"{TMP}/{base}-cama.wav"
run(["python3", CAMA, MUSICA, cama, f"{DURF+0.5:.2f}"])

import numpy as np
def nivel(f, pct):
    d = subprocess.run(["ffmpeg","-v","error","-i",f,"-vn","-ac","1","-ar","16000","-f","s16le","-"],
                       capture_output=True).stdout
    a = np.frombuffer(d, dtype="<i2").astype(np.float32)/32768.0
    w = 800; n = len(a)//w
    e = np.array([np.sqrt((a[i*w:(i+1)*w]**2).mean()) for i in range(n)])
    return float(20*np.log10(max(np.percentile(e, pct), 1e-9)))
hab = nivel(paso1, 70)      # el habla real, no el RMS de toda la pista
mus = nivel(cama, 50)
gm  = hab - MUS_BAJO - mus
mix = f"{TMP}/{base}-mix.wav"
def mezclar(g):
    run(["ffmpeg","-v","error","-y","-i",paso1,"-i",cama,"-filter_complex",
         f"[0:a]asplit=2[voz][llave];"
         f"[1:a]volume={g:.2f}dB,atrim=0:{DURF:.3f},asetpts=PTS-STARTPTS[mus];"
         f"[mus][llave]sidechaincompress=threshold=0.03:ratio=3:attack=15:release=420:makeup=1[duck];"
         f"[voz][duck]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,"
         f"alimiter=limit=0.92[a]", "-map","[a]","-c:a","pcm_s16le", mix])
# el ducking y el limitador se comen parte de la ganancia: se MIDE el mix y se corrige
for _ in range(4):
    mezclar(gm)
    real = nivel(mix, 70) - nivel(mix, 5)
    if abs(real - MUS_BAJO) <= 1.5: break
    gm += (real - MUS_BAJO) * 0.85
run(["ffmpeg","-v","error","-y","-i",paso1,"-i",mix,"-map","0:v","-map","1:a","-c:v","copy",
     "-c:a","aac","-b:a","160k","-ar","48000","-movflags","+faststart", SAL])

print(f"OK {SAL} · {DURF:.1f}s (crudo {DUR0:.1f}, -{quitado:.1f}s de silencio, x{VEL}) · "
      f"{len(placas)} placas · {len(tramos)} encuadres · {len(ins_in)} insertos · cama {real:.1f} dB bajo el habla · voz {gdb:+.1f} dB")
