# -*- coding: utf-8 -*-
import re

BASE = '/private/tmp/claude-501/s/584404476331/scratchpad/juli'
SRC  = BASE + '/quiz_latam.html'
OUT  = BASE + '/quiz_latam_corto.html'
d = open(SRC, encoding='utf-8').read()

# las 14 que se van, con el motivo
FUERA = {
 'riesgos_imc'   : 'la barra de IMC y el bloque de riesgos se repiten enteros en "Tu perfil personal"',
 'zona'          : 'donde vive (campo/ciudad/afueras) no cambia una linea del plan',
 'mitad'         : 'placa de relleno "Ya vas por la mitad"',
 'talle_meta'    : 'la talla deseada ya la dijo en kilos objetivo y en peso ideal',
 'finde'         : 'Si/No que no cambia nada',
 'horarios'      : 'Si/No que no cambia nada',
 'trabajo'       : '7 opciones, la pantalla mas larga de leer, y no aporta',
 'prediccion2'   : 'es la MISMA pantalla de prediccion que ya vio',
 'casi'          : 'placa de relleno "Ya casi terminamos"',
 'restricciones' : 'Si/No redundante con la pregunta de alergias',
 'gracias'       : 'placa de relleno "Gracias por contarnos"',
 'ayuda'         : 'pregunta de quiz para adultos mayores, no pega con el avatar',
 'metas_realidad': 'placa de relleno "Tus metas crean tu realidad"',
 'resumen'       : 'tercer grafico igual + regla 19/11: de la carga se salta derecho a la oferta',
}

# ───── 1. cortar el array de pasos ─────
ini = d.index('var S=[\n')
fin = d.index('\n];\n', ini)
cuerpo = d[ini + len('var S=[\n'): fin]

partes = re.split(r'(?m)^/\* \d+ \*/', cuerpo)
assert partes[0] == '', repr(partes[0][:60])
entradas = partes[1:]
assert len(entradas) == 58, len(entradas)

quedan, sacadas = [], []
for e in entradas:
    m = re.match(r"\{id:'([^']+)'", e)
    assert m, e[:80]
    (sacadas if m.group(1) in FUERA else quedan).append((m.group(1), e))

assert len(sacadas) == len(FUERA), [s[0] for s in sacadas]
print('se van %d pantallas:' % len(sacadas))
for i, (sid, _) in enumerate(sacadas):
    print('  - %-14s %s' % (sid, FUERA[sid]))
print('quedan %d pantallas (eran 58)' % len(quedan))

# renumerar los comentarios de paso (regla 19/11)
nuevo = ''.join('/* %d */%s' % (i, e) for i, (sid, e) in enumerate(quedan))
nuevo = nuevo.rstrip()
assert nuevo.endswith("a:function(){timer();track('QuizPaywall')}}"), nuevo[-60:]
d = d[:ini + len('var S=[\n')] + nuevo + d[fin:]

# ───── 2. barrido de huerfanos ─────
# titleF/subF solo los usaba el paso 'trabajo'
assert 'titleF' not in nuevo and 'subF' not in nuevo, 'titleF/subF siguen en uso'
viejo_q = "(s.quote?'<div class=\"h2 c\" style=\"margin-top:24px\">'+s.quote+'</div><div class=\"h5 c mt16 sub\">'+s.title+'</div>':'<div class=\"h2 c\">'+(s.titleF?s.titleF():s.title)+'</div>')+(s.sub?'<div class=\"h5 c mt8 sub\">'+s.sub+'</div>':'')+(s.subF?'<div class=\"msg\">'+s.subF()+'</div>':'')"
nuevo_q = "(s.quote?'<div class=\"h2 c\" style=\"margin-top:24px\">'+s.quote+'</div><div class=\"h5 c mt16 sub\">'+s.title+'</div>':'<div class=\"h2 c\">'+s.title+'</div>')+(s.sub?'<div class=\"h5 c mt8 sub\">'+s.sub+'</div>':'')"
assert d.count(viejo_q) == 1, 'q() no coincide'
d = d.replace(viejo_q, nuevo_q)

# los helpers que SI siguen en uso
for fn, usos in [('bmiBar(', 2), ('prediccion()', 2), ('chartSvg(', 3), ('revAuto()', 2), ('decada()', 4), ('gente()', 4)]:
    n = d.count(fn)
    assert n >= 2, (fn, n)

# ───── 3. control: las 4 secciones de la barra siguen teniendo pasos ─────
for sec in range(4):
    n = len(re.findall(r'pb:%d[,}]' % sec, nuevo))
    assert n > 0, 'la seccion %d quedo vacia' % sec
    print('seccion %d: %d pasos' % (sec, n))

open(OUT, 'w', encoding='utf-8').write(d)
print('OK ->', OUT)
