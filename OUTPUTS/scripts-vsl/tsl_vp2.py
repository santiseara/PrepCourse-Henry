# Arma los TSL de VP EN y HU (12/12/2026) con el mismo armar() de tsl_pospagos_todas.py
import os
from tsl_pospagos_todas import armar, OUT
from tsl_textos_vp2 import TIENDAS2
for slug, t in TIENDAS2.items():
    os.makedirs(os.path.join(OUT, slug), exist_ok=True)
    for n, u in t['ups'].items():
        h = armar(t['lang'], t['tema'], t['marca'], t['candado'], u)
        open(os.path.join(OUT, slug, f'UP{n}.html'), 'w').write(h); print(slug, n, len(h))
