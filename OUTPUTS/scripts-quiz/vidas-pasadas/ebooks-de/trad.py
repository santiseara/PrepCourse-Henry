# genera build_de.py a partir de build_pl.py: cada bloque polaco -> alemán (falla si falta alguno)
import re
s=open('../ebooks-pl/build_pl.py',encoding='utf-8').read()
s=s[:s.index("MAPA = 'Mapa")]
for a,b in [("Polish version","German version"),("build_pl.py","build_de.py"),("~/Desktop/Vidas Pasadas/polaco","~/Desktop/Vidas Pasadas/aleman"),("contenido_mapa_pl","contenido_mapa_de"),("{OFERTA}/polaco/","{OFERTA}/aleman/"),("ebooks_pl","ebooks_de"),("/private/tmp/claude-501/s/378755704644/scratchpad","/private/tmp/claude-501/s/255095423851/scratchpad"),("· Numerolog<","· Numerologe<"),('lang="pl"','lang="de"'),
 ("    # en polaco las palabras de una letra no quedan colgadas a fin de renglon\n    return re.sub(r'(?<=[\\s>(])([aiouwzAIOUWZ]) (?=[^<\\s])', '\\\\1\\u00a0', t)","    return t")]:
    assert a in s,a; s=s.replace(a,b)
s=s.replace("p{margin-bottom:2.6mm}","p,li{hyphens:auto}\np{margin-bottom:2.6mm}")
open('build_de.py','w',encoding='utf-8').write(s+open('cuerpo_de.py',encoding='utf-8').read())
