# -*- coding: utf-8 -*-
"""Busca ids de TikTok por palabra clave o por tag con tikwm, y los lista con su autor.

Sirve para ampliar un pool de b-roll cuando el que hay quedo dominado por UN perfil
(regla del 2/12, Budines Rentables: 30 de 32 clips eran del mismo canal y los 4 ads
habrian parecido del mismo autor).

Uso: python3 tikwm_buscar.py salida.txt "tag1,tag2,frase con espacios" [paginas]
Escribe salida.txt (un id por linea) y salida_autores.txt (id<TAB>autor).
"""
import json, os, sys, time, urllib.parse, urllib.request

OUT = sys.argv[1]
TERMS = [t.strip() for t in sys.argv[2].split(',') if t.strip()]
PAGS = int(sys.argv[3]) if len(sys.argv) > 3 else 2
UA = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/131.0 Safari/537.36'}

def pedir(url):
    for _ in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=45) as r:
                return json.load(r)
        except Exception:
            time.sleep(2.5)
    return None

vistos = {}
for t in TERMS:
    q = urllib.parse.quote(t)
    for p in range(PAGS):
        cur = p * 30
        d = pedir('https://www.tikwm.com/api/feed/search?keywords=%s&count=30&cursor=%d' % (q, cur))
        vids = ((d or {}).get('data') or {}).get('videos') or []
        nuevos = 0
        for v in vids:
            vid = str(v.get('video_id') or v.get('aweme_id') or '')
            au = ((v.get('author') or {}).get('unique_id')) or 'varios'
            dur = v.get('duration') or 0
            if vid and vid not in vistos and dur >= 5:
                vistos[vid] = au; nuevos += 1
        print('%-28s pag %d: %d videos, %d nuevos (total %d)' % (t, p + 1, len(vids), nuevos, len(vistos)), flush=True)
        if not vids: break
        time.sleep(1.5)

open(OUT, 'w').write('\n'.join(vistos) + '\n')
open(OUT.replace('.txt', '_autores.txt'), 'w').write(
    '\n'.join('%s\t%s' % kv for kv in vistos.items()) + '\n')
from collections import Counter
c = Counter(vistos.values())
print('\n%d ids de %d perfiles distintos' % (len(vistos), len(c)))
for a, n in c.most_common(25): print('  %3d  @%s' % (n, a))
