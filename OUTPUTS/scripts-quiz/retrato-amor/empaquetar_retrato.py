# -*- coding: utf-8 -*-
"""Empaqueta el quiz de Retrato del Amor en UN archivo para pegar en ImpulTienda (tope 1,5 MB).
- fuentes y audio: embebidos (Recursos no acepta audio)
- las 16 imágenes y los 6 videos: por URL de Diseño → Recursos (regla del 18/11), desde recursos.json {nombre_archivo: url}
Uso: python3 empaquetar_retrato.py <carpeta_quiz> <salida.txt> [recursos.json]"""
import sys, os, re, json, base64, subprocess, tempfile
Q, OUT = sys.argv[1], sys.argv[2]
RJ = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
def url(nombre):   # ImpulTienda guarda <timestamp>_<nombre con los _ pasados a ->
    n = nombre.replace('_', '-')
    for k, v in RJ.items():
        if k == nombre or k == n or v.endswith('_' + n) or v.endswith('/' + n): return v
    return 'PEGAR_URL_DE_RECURSOS/' + nombre
d = open(os.path.join(Q, 'index.html'), encoding='utf-8').read()

def b64(path, mime):
    return f"data:{mime};base64," + base64.b64encode(open(path, 'rb').read()).decode()

# 1) fuera los preload (apuntan a archivos sueltos)
n0 = len(d)
d = re.sub(r'<link rel="preload"[^>]*>', '', d)

# 2) fuentes embebidas en el @font-face
for f in ('cormorant-garamond-italico', 'cormorant-garamond', 'inter'):
    k = d.count(f'url(f/{f}.woff2)'); assert k == 1, (f, k)
    d = d.replace(f'url(f/{f}.woff2)', 'url(' + b64(f'{Q}/f/{f}.woff2', 'font/woff2') + ')')

# 3) audio a 40 kbps mono (voz) y embebido
tmp = tempfile.mkdtemp()
AUD = {}
for a in ('dibujo-64', 'recado-64'):
    o = f'{tmp}/{a}.mp3'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{Q}/a/{a}.mp3', '-ac', '1', '-ar', '22050', '-b:a', os.environ.get('ABR', '40k'), o], check=True)
    AUD[a] = b64(o, 'audio/mpeg')

# 4) imágenes: un mapa IMG_D con cada una UNA vez
imgs = sorted(f[:-5] for f in os.listdir(f'{Q}/i/w') if f.endswith('.webp'))
IMG_D = {k: url(k + '.webp') for k in imgs}

# CSS: el dorso de las cartas
assert d.count('url(i/w/emblema-carta.webp)') == 1
d = d.replace('url(i/w/emblema-carta.webp)', 'url(' + IMG_D['emblema-carta'] + ')')
# JS: 'url(i/w/X.webp)' → 'url('+IMG_D['X']+')'
d = re.sub(r"'url\(i/w/([a-z0-9_-]+)\.webp\)'", lambda m: "'url('+IMG_D['%s']+')'" % m.group(1), d)
# JS: 'i/w/X.webp' → IMG_D['X']
d = re.sub(r"'i/w/([a-z0-9_-]+)\.webp'", lambda m: "IMG_D['%s']" % m.group(1), d)
# JS: audios y videos
d = re.sub(r"'a/([a-z0-9_-]+)\.mp3'", lambda m: "AUD_D['%s']" % m.group(1), d)
VIDS = ['desenho_ini', 'desenho_loop', 'desenho_volta', 'fala_a', 'fala_b', 'fala_c']
d = re.sub(r"'v/([a-z0-9_]+)\.mp4'", lambda m: "VID['%s']" % m.group(1), d)

# ningún archivo suelto puede quedar referenciado
resto = re.findall(r"""(?:['"]|url\()(?:i/w|a|v|f)/[A-Za-z0-9_.-]+\.(?:webp|mp3|mp4|woff2)""", d)
assert not resto, resto

VID = {k: url(k + '.mp4') for k in VIDS}
pre = ('<script>\n/* videos: Diseño de tienda → Recursos */\nconst VID=' + json.dumps(VID, indent=0) + ';\n'
       'const IMG_D=' + json.dumps(IMG_D) + ';\nconst AUD_D=' + json.dumps(AUD) + ';\n</script>\n')
k = d.count('<script>\n/* ===== CONFIG'); assert k == 1, k
d = d.replace('<script>\n/* ===== CONFIG', pre + '<script>\n/* ===== CONFIG', 1)
open(OUT, 'w', encoding='utf-8').write(d)
mb = len(d.encode()) / 1024 / 1024
faltan = [k for k, v in list(IMG_D.items()) + list(VID.items()) if not v.startswith(('http','data:'))]
print(f'OK {OUT} {mb:.2f} MB (tope 1,5) · URLs de Recursos faltantes: {len(faltan)} de {len(IMG_D) + len(VID)}')
assert mb < float(os.environ.get('TOPE', '1.5'))
