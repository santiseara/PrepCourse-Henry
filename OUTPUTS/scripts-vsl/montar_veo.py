#!/usr/bin/env python3
"""Montaje de un ad de Veo (formato mini-novela) con TODAS las correcciones de Caminata Japonesa (28/11/2026):
  - cero silencios: cada linea se corta al ras (colchon 0,08 s antes y 0,15 s despues) y los huecos internos de
    mas de 0,22 s se recortan; nunca se corta antes de 0,4 s de una toma (el morph desde la foto).
  - VEL 1,25 (imagen y sonido juntos: no rompe el lipsync).
  - sin desfase acumulado: los bordes se redondean al cuadro de la toma, cada toma se corta con trim/atrim en UN
    solo ffmpeg y todo se une con el FILTRO concat decodificando (nunca concat -c copy).
  - control obligatorio: duracion del video contra largo del audio decodificado del raw (< 0,05 s).
  - subtitulos karaoke de anuncio (MAYUSCULAS, palabra activa en amarillo, 3 por placa) y boton final.
Lee <proyecto>/guion.py (TOMAS, VIDEOS) y <proyecto>/bordes.json (verif.py de la skill mini-novela).
Ajustes a mano: <proyecto>/ajustes.json {"B3": {"a": 0.5, "b": 6.2}}  (recorta el tramo de esa toma)
Uso: python3 montar_veo.py <proyecto> <n_video> <salida.mp4>
Env: VEL=1.25  ANTES=0.08  DESPUES=0.15  HUECO=0.22  PPP=3  BOTON_SEG=4.5"""
import json, os, re, subprocess, sys, importlib.util

P, N, OUT = sys.argv[1], int(sys.argv[2]), sys.argv[3]
spec = importlib.util.spec_from_file_location("g", f"{P}/guion.py"); G = importlib.util.module_from_spec(spec); spec.loader.exec_module(G)
BOR = json.load(open(f"{P}/bordes.json"))
AJ = json.load(open(f"{P}/ajustes.json")) if os.path.exists(f"{P}/ajustes.json") else {}
VEL = float(os.environ.get("VEL", "1.25")); ANTES = float(os.environ.get("ANTES", "0.08"))
DESPUES = float(os.environ.get("DESPUES", "0.15")); HUECO = float(os.environ.get("HUECO", "0.22"))
PPP = int(os.environ.get("PPP", "3")); W, H = 1080, 1920
FUENTES = os.path.expanduser("~/.claude/skills/antes-despues-ia/fuentes")
B = f"{P}/build/v{N}"; os.makedirs(B, exist_ok=True)
TOMAS = {t[0]: t for t in G.TOMAS}
titulo, ids = G.VIDEOS[N]


def run(cmd): subprocess.run(cmd, check=True)
def probe(f, q): return subprocess.run(["ffprobe", "-v", "error", *q, "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip()
def fps_de(f):   # el ffprobe de la Mac es un shim que solo da la duracion: se lee de ffmpeg -i
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", f], capture_output=True, text=True).stderr
    return float(re.search(r"([\d.]+) fps", e).group(1))
def dur_audio(f):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vn", "-ac", "1", "-ar", "48000", "-f", "s16le", "-"], capture_output=True).stdout
    return len(pcm) / 96000
def ts(x): return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
def esc(t): return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’")


partes, kar, t = [], [], 0.0
for tid in ids:
    bo = BOR[tid]; clip = f"{P}/clips/{tid}.mp4"
    assert bo.get("lineas"), f"{tid} sin verificar"
    fps = fps_de(clip); q = lambda x: round(round(x * fps) / fps, 4)
    pal = [w for l in bo["lineas"] for w in l[4]]
    # nunca antes de 0,4 s en una toma que arranca de una FOTO (el morph), pero sin comerse la primera palabra
    piso = 0.0 if TOMAS[tid][1] == "prev" else min(0.4, max(0.0, pal[0][0] - 0.02))
    lo = max(piso, AJ.get(tid, {}).get("a", pal[0][0] - ANTES)); hi = min(bo["dur"] - 0.02, AJ.get(tid, {}).get("b", pal[-1][1] + DESPUES))
    ints = [[lo, hi]]
    for w1, w2 in zip(pal, pal[1:]):
        if w2[0] - w1[1] > HUECO and lo < w2[0] < hi:
            ints[-1][1] = w1[1] + ANTES; ints.append([w2[0] - ANTES, hi])
    ints = [[q(a), q(b)] for a, b in ints if b - a > 0.05]

    def mapa(x):
        acc = 0.0
        for a, b in ints:
            if x <= b: return acc + max(0.0, x - a)
            acc += b - a
        return acc

    fc, cat = [], ""
    for k, (a, b) in enumerate(ints):
        fade = min(0.012, (b - a) / 4)
        fc.append(f"[0:v]trim=start={a}:end={b},setpts=PTS-STARTPTS,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1[v{k}]")
        fc.append(f"[0:a]atrim=start={a}:end={b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d={fade},afade=t=out:st={b - a - fade:.4f}:d={fade}[a{k}]")
        cat += f"[v{k}][a{k}]"
    fc.append(f"{cat}concat=n={len(ints)}:v=1:a=1[v][a]")
    seg = f"{B}/{tid}.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", clip, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
         "-r", f"{fps}", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", seg.replace(".mp4", ".mov")])
    seg = seg.replace(".mp4", ".mov")
    # subtitulos karaoke
    txt = " ".join(l[3] for l in bo["lineas"])
    orig = [w for w in re.sub(r"[¿?¡!.,;:…\"«»—]", "", txt).split() if w]
    vis = [(t + mapa(w0), t + mapa(w1), (orig[i] if len(orig) == len(pal) else w).upper()) for i, (w0, w1, w) in enumerate(pal)]
    for j in range(0, len(vis), PPP):
        gr = vis[j:j + PPP]
        for k, (x0, _x1, _w) in enumerate(gr):
            fin = gr[k + 1][0] if k + 1 < len(gr) else gr[-1][1] + 0.18
            kar.append((x0, fin, " ".join((r"{\c&H00FFFF&}" + w + r"{\c&HFFFFFF&}") if i == k else w for i, (_, _, w) in enumerate(gr))))
    partes.append(seg); t += sum(b - a for a, b in ints)

# raw: filtro concat decodificando todo
ins, cat = [], ""
for k, p in enumerate(partes):
    ins += ["-i", p]; cat += f"[{k}:v][{k}:a]"
raw = f"{B}/raw.mov"
run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", f"{cat}concat=n={len(partes)}:v=1:a=1[v][a]", "-map", "[v]", "-map", "[a]",
     "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-c:a", "pcm_s16le", raw])
def dur_video(f, fps):   # cuadros decodificados / fps: la duracion real de la imagen
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-map", "0:v", "-f", "null", "-"], capture_output=True, text=True).stderr
    return int(re.findall(r"frame=\s*(\d+)", e)[-1]) / fps
dv = dur_video(raw, fps_de(raw))
da = dur_audio(raw)
assert abs(dv - da) < 0.05, f"DESFASE imagen {dv:.3f} vs audio {da:.3f}"

for j in range(len(kar) - 1): kar[j] = (kar[j][0], min(kar[j][1], kar[j + 1][0]), kar[j][2])
hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Poppins ExtraBold,{int(H / 17)},&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,0,0,1,{int(H / 260)},{int(H / 640)},2,{int(W * 0.07)},{int(W * 0.07)},{int(H * 0.24)},1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ass = f"{B}/subs.ass"
open(ass, "w").write(hdr + "".join(f"Dialogue: 0,{ts(a)},{ts(b)},S,,0,0,0,,{x}\n" for a, b, x in kar))
m = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:print_format=json", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
gdb = -14 - float(re.search(r'"input_i"\s*:\s*"([-\d.]+)"', m).group(1))
T_BOT = max(0.0, dv - float(os.environ.get("BOTON_SEG", "4.5")) * VEL)
bw, bh = int(W * 0.66), int(H * 0.055); bx, by = (W - bw) // 2, int(H * 0.855); en = f":enable='gte(t,{T_BOT:.2f})'"
vf = (f"ass={ass}:fontsdir={FUENTES},drawbox=x={bx}:y={by}:w={bw}:h={bh}:color=0x1877F2@0.95:t=fill{en},"
      f"drawtext=fontfile='{FUENTES}/Poppins-SemiBold.ttf':text='{esc(G.CTA[1].upper())}':fontsize={int(bh * 0.45)}:fontcolor=white"
      f":x=(w-tw)/2:y={by + int(bh * 0.27)}{en},setpts=PTS/{VEL}")
af = f"volume={gdb:.2f}dB,alimiter=limit=0.89,atempo={VEL}"
run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-vf", vf, "-af", af, "-r", "30", "-c:v", "libx264", "-crf", "19", "-preset", "medium",
     "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", OUT])
fv = float(probe(OUT, ["-show_entries", "format=duration"]))
print(f"OK {OUT} · {titulo} · {fv:.1f} s · raw imagen {dv:.3f} / audio {da:.3f} · ganancia {gdb:+.1f} dB · x{VEL}")
