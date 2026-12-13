# -*- coding: utf-8 -*-
"""Renovaciones del 13/12/2026 de Emergency Medicine: No Guesswork (EM21-EM25).
Todas en el formato CHAT DE GUARDIA (el winner AD03 "New message" = EM16, CPA $9,42).
  21-23: mismo cuerpo C01, otro mensaje de entrada (variable unica: hook)
  24: cuerpo nuevo cetoacidosis · 25: cuerpo nuevo ACV (variable unica: cuerpo)
Reusa em_edit_renov2 (b-roll, capas, subtitulos, montaje) y cambia formato y tarjetas.
Uso: python3 em_edit_renov3.py 21,22,...|todos
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import em_edit_renov2 as B
import em_gfx as gfx
import em_gfx2 as g2

B.TMP = '/private/tmp/claude-501/s/749233202487/scratchpad/em3'
ancla = B.ancla
# aperturas de la tanda anterior: no se repiten
PREVIAS = {v for v in B.APERTURA.values() if v}
B.APERTURA = {21: None, 22: None, 23: None, 24: None, 25: None}

EKG = ('in', 'EKG: inferior MI. Cath lab on the phone')
STOP_OUT = ('out', 'STOP. Not yet.', 'rojo')

def _sig(n, palabra):
    """inicio de la palabra que sigue a `palabra`"""
    P = B.pal(n)['palabras']
    for i, p in enumerate(P):
        if p['w'].strip('.,:;!?').lower() == palabra.strip('.,:;!?').lower():
            return P[i + 1]['a']
    raise KeyError(palabra)

def formato(n, tmp, dur):
    tr = []
    def png(nombre, img):
        p = '%s/%s.png' % (tmp, nombre); img.save(p); return p
    stop = ancla(n, 'Stop.'); fin = _sig(n, 'Stop.')
    def hilo(cab, pasos):
        """pasos = [(t, [msgs], escribiendo)] -> tramos hasta el siguiente paso"""
        for k, (t, msgs, esc) in enumerate(pasos):
            b = pasos[k + 1][0] if k + 1 < len(pasos) else fin
            tr.append((png('c%d' % k, g2.chat(cab, msgs, escribiendo=esc)), t, b))
    if n == 21:
        cab = 'Bed 4 · ER'; i0 = ('info', '3 missed calls · Bed 4')
        m1 = ('in', 'Chest pain tearing straight through to the back'); m2 = ('in', 'Can I give the aspirin?')
        hilo(cab, [(0.0, [i0], True), (ancla(n, 'chest'), [i0, m1], True), (ancla(n, 'Can'), [i0, m1, m2], False),
                   (ancla(n, 'EKG'), [i0, m1, m2, EKG], False), (stop, [i0, m1, m2, EKG, STOP_OUT], False)])
    elif n == 22:
        cab = 'Dr. Hale · Attending'; i0 = ('info', 'Calling... no answer')
        m1 = ('out', 'Bed 4: chest pain tearing straight through to the back')
        m2 = ('out', 'Cath lab wants an answer now')
        m3 = ('out', 'EKG: inferior MI. They are on the phone')
        st = ('in', 'STOP. Not yet.', 'rojo')
        hilo(cab, [(0.0, [i0], False), (ancla(n, 'Bed'), [i0, m1], False), (ancla(n, 'they'), [i0, m1, m2], False),
                   (ancla(n, 'EKG'), [i0, m1, m2, m3], False), (stop, [i0, m1, m2, m3, st], False)])
    elif n == 23:
        cab = 'ER Night Team'; i0 = ('info', '4:07 AM')
        m1 = ('in', 'Nurse Kim: Bed 4, chest pain tearing straight through to the back')
        m2 = ('in', 'Just need your signature')
        hilo(cab, [(0.0, [i0], True), (ancla(n, 'bed'), [i0, m1], True), (ancla(n, 'Just'), [i0, m1, m2], False),
                   (ancla(n, 'EKG'), [i0, m1, m2, EKG], False), (stop, [i0, m1, m2, EKG, STOP_OUT], False)])
    elif n == 24:
        cab = 'Bed 6 · ER'
        m1 = ('in', 'Glucose 600. Insulin drip already hanging'); m2 = ('in', 'Okay to start it?')
        m3 = ('in', 'Ketones high · pH 7.1')
        hilo(cab, [(0.0, [], True), (ancla(n, 'glucose'), [m1], True), (ancla(n, 'Okay'), [m1, m2], False),
                   (ancla(n, 'Ketones'), [m1, m2, m3], False), (stop, [m1, m2, m3, STOP_OUT], False)])
    elif n == 25:
        cab = 'Bed 2 · ER'; i0 = ('info', '1 unread message')
        m1 = ('in', "72 y/o. Right side weak, can't get the words out"); m2 = ('in', 'Okay to send him to CT?')
        m3 = ('in', 'Stroke code called')
        hilo(cab, [(0.0, [i0], True), (ancla(n, 'right'), [i0, m1], True), (ancla(n, 'Okay'), [i0, m1, m2], False),
                   (ancla(n, 'Stroke'), [i0, m1, m2, m3], False), (stop, [i0, m1, m2, m3, STOP_OUT], False)])
    return tr, {}

def tarjetas_cuerpo(n, tmp, dur, con_orden=True, con_triage=True):
    out = []
    def pon(nombre, img, a, b):
        p = '%s/%s.png' % (tmp, nombre); img.save(p); out.append((p, max(0, a - 0.25), min(dur, b)))
    if n in (21, 22, 23):
        pon('triage', gfx.tarjeta_triage('BED 4', ['Male, 68', 'Tearing chest pain', 'Radiating to the back'], 300),
            ancla(n, 'Nobody'), ancla(n, 'left.', 'b') + 0.6)
        r = ancla(n, 'Rate')
        pon('orden', gfx.tarjeta_orden('IN THIS ORDER', [('Rate first', 'Rate'), ('Then pressure', 'pressure'),
            ('CT angio now', 'CT angio')], 420), r, ancla(n, 'now.', 'b', desde=r) + 0.6)
    elif n == 24:
        pon('triage', gfx.tarjeta_triage('BED 6', ['Female, 24', 'Glucose 600', 'No potassium yet'], 300),
            ancla(n, 'Nobody'), ancla(n, 'heart.', 'b') + 0.4)
        pon('orden', gfx.tarjeta_orden('IN THIS ORDER', [('Fluids first', 'Fluids'), ('Then potassium', 'potassium'),
            ('Then insulin', 'insulin')], 420), ancla(n, 'Fluids'), ancla(n, 'replace', 'b') + 0.8)
    elif n == 25:
        pon('triage', gfx.tarjeta_triage('BED 2', ['Male, 72', 'Right side weak', 'Slurred speech'], 300),
            ancla(n, 'Did'), ancla(n, 'speech.', 'b') + 0.4)
        pon('orden', gfx.tarjeta_orden('IN THIS ORDER', [('Fingerstick', 'Fingerstick'), ('Correct the sugar', 'sugar'),
            ('Then CT', 'CT')], 420), ancla(n, 'Fingerstick'), ancla(n, 'disappear.', 'b') + 0.6)
    pon('placa', gfx.placa('180', 'protocols, one page each', 640), ancla(n, 'protocols'), ancla(n, 'call.', 'b') + 0.5)
    pon('cierre', gfx.cierre('$97', '$27', 'one payment - PDF instantly', 560), ancla(n, 'Twenty-seven'), dur)
    return out

B.formato = formato
B.tarjetas_cuerpo = tarjetas_cuerpo
B.ACENTOS = ['dissection,', 'Stop.', 'kill', 'first,', '180', 'Twenty-seven', 'potassium', 'sugar?', 'heart.']

# la apertura no repite la de la tanda anterior ni la de otro video de esta tanda
_plan = B.plan_broll
_usadas = set(PREVIAS) | set(filter(None, os.environ.get('EXCLUIR_APERTURA', '').split(',')))
def plan_broll(n, dur, semilla, apertura=None, evitar=()):
    s = semilla
    while True:
        sec = _plan(n, dur, s, apertura, evitar)
        ap = os.path.basename(sec[0][0])[:-4]
        if ap not in _usadas:
            _usadas.add(ap); return sec
        s += 97
B.plan_broll = plan_broll

if __name__ == '__main__':
    os.makedirs(B.TMP, exist_ok=True)
    a = sys.argv[1]
    for n in ([21, 22, 23, 24, 25] if a == 'todos' else [int(x) for x in a.split(',')]):
        B.montar(n)
