# -*- coding: utf-8 -*-
import re

BASE = '/private/tmp/claude-501/s/584404476331/scratchpad/juli'
SRC  = BASE + '/quiz_latam.html'
OUT  = BASE + '/quiz_latam_corto.html'
d = open(SRC, encoding='utf-8').read()

# ⛔ LAS PLACAS NO SE TOCAN (3/12, Santiago): genial · distinto · mitad · rico · casi ·
#    gracias · motivacion · metas_realidad se quedan todas. El recorte es de PREGUNTAS.

PREGUNTAS_FUERA = {
 'conoce'        : '"cuanto conoces la dieta": no califica ni cambia el plan',
 'zona'          : 'donde vive (campo/ciudad/afueras): no cambia una linea del plan',
 'ultima_vez'    : '"cuando estuviste en tu peso ideal": repite el dolor de la del rebote',
 'talle'         : 'la talla actual ya sale del peso + la altura + el IMC',
 'talle_meta'    : 'la talla deseada ya la dijo en kilos objetivo y en peso ideal',
 'habitos_comida': '"como describirias tus habitos de comida": 4 opciones que no cambian nada',
 'agua'          : 'vasos de agua por dia: no toca el plan de comidas',
 'finde'         : 'Si/No que no cambia nada',
 'horarios'      : 'Si/No que no cambia nada',
 'trabajo'       : '7 opciones, la pantalla mas larga de leer, y no aporta',
 'restricciones' : 'Si/No redundante con la pregunta de alergias',
 'movilidad'     : 'limitaciones para moverse: el plan es de comida, no de ejercicio',
 'ayuda'         : 'pregunta de quiz para adultos mayores, no pega con el avatar',
 'extrana'       : 'hermana de la anterior, de la misma familia',
 'frase2'        : 'tres frases de autoestima seguidas, identicas en formato: quedan dos',
 'solo'          : '"vas a hacer la dieta solo/a": no cambia el plan ni el precio',
}
REPETIDAS_FUERA = {
 'riesgos_imc'   : 'la barra de IMC y el bloque de riesgos vuelven enteros en "Tu perfil personal"',
 'prediccion2'   : 'es la MISMA pantalla de prediccion que ya vio',
 'resumen'       : 'tercer grafico igual + regla 19/11: de la carga se salta derecho a la oferta',
}
FUERA = dict(PREGUNTAS_FUERA); FUERA.update(REPETIDAS_FUERA)

# ───── 1. cortar el array de pasos ─────
ini = d.index('var S=[\n')
fin = d.index('\n];\n', ini)
cuerpo = d[ini + len('var S=[\n'): fin]
partes = re.split(r'(?m)^/\* \d+ \*/', cuerpo)
assert partes[0] == ''
entradas = partes[1:]
assert len(entradas) == 58, len(entradas)

quedan, sacadas = [], []
for e in entradas:
    m = re.match(r"\{id:'([^']+)'", e); assert m, e[:80]
    (sacadas if m.group(1) in FUERA else quedan).append((m.group(1), e))
assert len(sacadas) == len(FUERA), [s[0] for s in sacadas]

print('PREGUNTAS que se van (%d):' % len(PREGUNTAS_FUERA))
for k in [s for s, _ in sacadas if s in PREGUNTAS_FUERA]: print('  - %-15s %s' % (k, PREGUNTAS_FUERA[k]))
print('PANTALLAS REPETIDAS que se van (%d):' % len(REPETIDAS_FUERA))
for k in [s for s, _ in sacadas if s in REPETIDAS_FUERA]: print('  - %-15s %s' % (k, REPETIDAS_FUERA[k]))

# control explicito: las 8 placas siguen adentro
ids = [s for s, _ in quedan]
for placa in ['genial', 'distinto', 'mitad', 'rico', 'casi', 'gracias', 'motivacion', 'metas_realidad']:
    assert placa in ids, 'se perdio la placa ' + placa
print('\nlas 8 placas siguen adentro: ok')

preg = [i for i in ids if i not in ('perfil','que_es','historia','calculando','prediccion','historia2',
                                    'genial','distinto','mitad','rico','casi','gracias','motivacion',
                                    'metas_realidad','mejora','cara','preparando','raspadita','oferta')]
print('quedan %d pantallas (eran 58) · %d preguntas (eran 36)' % (len(quedan), len(preg)))
print('preguntas que quedan:', ' '.join(preg))

nuevo = ''.join('/* %d */%s' % (i, e) for i, (sid, e) in enumerate(quedan)).rstrip()
assert nuevo.endswith("a:function(){timer();track('QuizPaywall')}}")
d = d[:ini + len('var S=[\n')] + nuevo + d[fin:]

# ───── 2. barrido de huerfanos ─────
assert 'titleF' not in nuevo and 'subF' not in nuevo
viejo_q = "(s.quote?'<div class=\"h2 c\" style=\"margin-top:24px\">'+s.quote+'</div><div class=\"h5 c mt16 sub\">'+s.title+'</div>':'<div class=\"h2 c\">'+(s.titleF?s.titleF():s.title)+'</div>')+(s.sub?'<div class=\"h5 c mt8 sub\">'+s.sub+'</div>':'')+(s.subF?'<div class=\"msg\">'+s.subF()+'</div>':'')"
nuevo_q = "(s.quote?'<div class=\"h2 c\" style=\"margin-top:24px\">'+s.quote+'</div><div class=\"h5 c mt16 sub\">'+s.title+'</div>':'<div class=\"h2 c\">'+s.title+'</div>')+(s.sub?'<div class=\"h5 c mt8 sub\">'+s.sub+'</div>':'')"
assert d.count(viejo_q) == 1
d = d.replace(viejo_q, nuevo_q)
assert nuevo.count('quote:') == 2, 'las frases de autoestima quedaron en %d' % nuevo.count('quote:')

# ───── 3. las 4 secciones de la barra siguen con pasos ─────
for sec in range(4):
    n = len(re.findall(r'pb:%d[,}]' % sec, nuevo)); assert n > 0, sec
    print('seccion %d: %d pasos' % (sec, n))

open(OUT, 'w', encoding='utf-8').write(d)
print('OK ->', OUT)
