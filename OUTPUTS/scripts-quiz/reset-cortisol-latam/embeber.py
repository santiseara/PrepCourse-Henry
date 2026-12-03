# -*- coding: utf-8 -*-
import re, base64, io, os
from PIL import Image

BASE = '/private/tmp/claude-501/s/584404476331/scratchpad/juli'
SRC  = BASE + '/quiz_latam_corto.html'
OUT  = BASE + '/quiz_latam_corto_embebido.html'
IMGD = BASE + '/img'

# rol -> (ancho maximo, calidad) segun el tamano REAL en el que se ve
ROL = {
 'female-20':(720,70),'female-35':(720,70),'female-55':(720,70),
 'male-20':(720,70),'male-35':(720,70),'male-55':(720,70),
 'plato':(720,70),
 'mujer':(480,68),'hombre':(480,68),
 'now-f':(420,66),'now-m':(420,66),'goal-f':(420,66),'goal-m':(420,66),
 'story-f-antes':(420,66),'story-f-despues':(420,66),
 'story-m-antes':(420,66),'story-m-despues':(420,66),
}

def dataurl(nombre):
    ancho, q = ROL[nombre]
    im = Image.open(os.path.join(IMGD, nombre + '.webp')).convert('RGB')
    if im.width > ancho:
        im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'WEBP', quality=q, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode(), len(b.getvalue()), im.size

d = open(SRC, encoding='utf-8').read()
urls = sorted(set(re.findall(r'https://cdn\.impultienda\.ar/[^\']+', d)))
assert len(urls) == 17, len(urls)

total = 0
for u in urls:
    nombre = re.sub(r'^.*_cortisol-|-[0-9a-f]{8}\.webp$', '', u.split('/')[-1])
    du, peso, size = dataurl(nombre)
    n = d.count(u); assert n == 1, (nombre, n)
    d = d.replace(u, du)
    total += peso
    print('%-18s %-10s %6.1f KB' % (nombre, '%dx%d' % size, peso/1024))

assert 'cdn.impultienda.ar' not in d
open(OUT, 'w', encoding='utf-8').write(d)
print('\nimagenes: %.0f KB · archivo final: %.0f KB' % (total/1024, len(d.encode())/1024))
