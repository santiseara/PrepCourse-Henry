# -*- coding: utf-8 -*-
"""Segunda pasada, fina: sobre los tramos que sobrevivieron, OCR .accurate a 640 px
y 2 cuadros/s. Criterio ESTRICTO: ningun texto de alto >= 0.012 fuera de la pildora,
y ninguna palabra en espanol en ningun lado. Devuelve los tramos recortados.
Uso: python3 pasada2.py <entrada.json> <salida.json>
"""
import json, os, re, subprocess, sys, unicodedata, glob
ENT, SAL = sys.argv[1], sys.argv[2]
POOL = '/Users/santiagoseara/Desktop/emergency-medicine/anuncios/work/pool'
SCAN = '/private/tmp/claude-501/s/953580961375/scratchpad/scanY3'
FF = os.path.expanduser('~/bin/ffmpeg')
PILD = (0.12, 0.37)
ALTO = 0.019
MARGEN = 0.35
MIN = 1.5
ES = ('para','los','las','una','del','mas','pero','como','este','esta','porque',
      'cuando','donde','quien','cual','tambien','hasta','desde','entre','antes','sobre',
      'despues','siempre','nunca','todo','toda','nada','algo','otro','otra','mismo','cada',
      'guardia','dudas','cuadro','cuadros','pagina','paginas','urgencia','urgencias',
      'medico','medicos','residente','residentes','orden','ordenes','dosis','carga','minuto',
      'minutos','hora','horas','paciente','pacientes','sangre','corazon','cuerpo','celula',
      'electro','laboratorio','tomografia','busca','mata','oxigeno','riesgo','pulmones',
      'indica','descarta','reposo','repite','sigue','alta','oral','necesitas','sabia',
      'pidas','transfunde','respuesta','rapida','dolor','pecho','descartar','derivaciones',
      'ausculta','monitorear','seriacion','troponina','escala','edad','varon','mujer',
      'cuantos','edicion','adultos','tratado','primero','exactamente','haria','harias',
      'frenarla','bajarla','lengua','debajo','estable','planta','derivas','entran','cuarenta')
def norm(s):
    s = unicodedata.normalize('NFKD', s.lower())
    return ''.join(c for c in s if not unicodedata.combining(c))
V = json.load(open(ENT))
tmp = '/private/tmp/claude-501/s/953580961375/scratchpad/_p2'
os.makedirs(tmp, exist_ok=True)
res = {}
for base, tramos in sorted(V.items()):
    if not tramos: continue
    nuevos = []
    for ti,(a,b) in enumerate(tramos):
        d = '%s/%s_%d' % (tmp, base, ti); os.makedirs(d, exist_ok=True)
        if not glob.glob(d+'/*.jpg'):
            subprocess.run([FF,'-loglevel','error','-ss',str(a),'-t',str(b-a),'-i','%s/%s.mp4'%(POOL,base),
                '-vf','fps=2,scale=640:-2','-q:v','3', d+'/f%04d.jpg'], check=False)
        fotos = sorted(glob.glob(d+'/*.jpg'))
        if not fotos: continue
        p = subprocess.run([SCAN], input='\n'.join(fotos), capture_output=True, text=True)
        sucio = {}
        for ln in p.stdout.splitlines():
            q = ln.split('\t')
            if len(q) < 3: continue
            n = int(os.path.basename(q[0])[1:5]) - 1
            mal = q[1].startswith('FACES=') and int(q[1][6:]) > 0
            if not mal:
                for bb in q[2].split('||'):
                    if not bb: continue
                    pr = bb.split(';')
                    if len(pr) < 5: continue
                    try: h, w, mx, my = [float(x) for x in pr[:4]]
                    except: continue
                    s = norm(';'.join(pr[4:]))
                    if set(re.findall(r'[a-z]{2,}', s)) & set(ES): mal = True; break
                    if re.search(r'[$¿¡]|[0-9]{2}[.,][0-9]{3}', s): mal = True; break
                    if h >= ALTO and not (PILD[0] <= my <= PILD[1]): mal = True; break
            sucio[n] = mal
        N = (max(sucio)+1) if sucio else 0
        ini = None
        for i in range(N+1):
            if sucio.get(i, True) or i == N:
                if ini is not None and (i-ini)/2.0 >= MIN + 2*MARGEN:
                    nuevos.append([round(a + ini/2.0 + MARGEN, 2), round(a + i/2.0 - MARGEN, 2)])
                ini = None
            elif ini is None: ini = i
    if nuevos: res[base] = nuevos
    print('%s  %d -> %d tramos  %.1fs' % (base, len(tramos), len(nuevos), sum(y-x for x,y in nuevos)), flush=True)
json.dump(res, open(SAL,'w'), indent=1)
print('FINAL %.0f s en %d clips' % (sum(sum(y-x for x,y in t) for t in res.values()), len(res)))
