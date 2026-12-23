# -*- coding: utf-8 -*-
# 4 PDF A5 + tapas de «Ton Code de Naissance». Uso: python3 pdfs.py
import re,os,html,math,subprocess,sys
from libro_textos import *
OUT=os.path.expanduser('~/Desktop/code-de-naissance-fr/producto'); TMP=os.path.expanduser('~/Desktop/code-de-naissance-fr/.taller/pdf')
os.makedirs(OUT,exist_ok=True); os.makedirs(TMP,exist_ok=True)
CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
e=html.escape
MES=['Janvier','Février','Mars','Avril','Mai','Juin','Juillet','Août','Septembre','Octobre','Novembre','Décembre']
def red(n):
    while n>9: n=sum(map(int,str(n)))
    return n
CSS="""@import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,700;0,9..144,900;1,9..144,500&family=Inter:wght@400;500;600;700&display=swap');
@page{size:148mm 210mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:Inter,sans-serif;font-size:10.6pt;line-height:1.56;color:#22303d}
.pg{width:148mm;height:210mm;padding:17mm 16mm 18mm;position:relative;page-break-after:always;overflow:hidden;background:#FAF4E6}
.pg:last-child{page-break-after:auto}
.fo{position:absolute;bottom:8mm;left:16mm;right:16mm;font-size:7.4pt;color:#8a7a5c;display:flex;justify-content:space-between}
h1,h2,h3{font-family:Fraunces,serif;line-height:1.14;color:#12293F}h2{font-size:21pt;font-weight:900;margin-bottom:4mm}
h3{font-size:12pt;font-weight:700;color:#A84E2A;margin:4.5mm 0 1.2mm}p{margin-bottom:2.6mm}
.k{font-size:7.8pt;letter-spacing:.16em;text-transform:uppercase;font-weight:700;color:#A84E2A;margin-bottom:2mm}
.big{float:right;width:27mm;height:27mm;border:1mm solid #C8683F;border-radius:50%;display:flex;align-items:center;justify-content:center;font:900 34pt Fraunces,serif;color:#C8683F;margin:0 0 3mm 5mm}
.cj{background:#12293F;color:#FBF6EA;border-radius:3mm;padding:4.5mm 5mm;margin:5mm 0 0}.cj b{color:#EBC77C}
.op{background:#fff;border:.4mm solid #E6D5AE;border-radius:3mm;padding:4mm;text-align:center;font:700 14pt Fraunces,serif;color:#12293F;margin:3mm 0;line-height:1.6}
.j{display:flex;gap:4mm;padding:2.5mm 0;border-bottom:.25mm solid #E6D5AE;font-size:10pt;line-height:1.46;break-inside:avoid}.j>b{flex:0 0 11mm;font:900 18pt Fraunces,serif;color:#C8683F;line-height:1.1}
.m{display:grid;grid-template-columns:25mm 9mm 1fr;padding:1.95mm 0;border-bottom:.25mm solid #E6D5AE;font-size:9.6pt;line-height:1.35;align-items:center}.m b{color:#12293F}.m i{font:900 15pt Fraunces,serif;color:#C8683F}
.f{border:.4mm solid #C9B27C;border-radius:3mm;padding:5mm;background:#fff}.f div{border-bottom:.25mm solid #b9a77d;height:10.5mm;display:flex;align-items:flex-end;padding-bottom:1mm;font-size:9pt;color:#5b6772}
.tapa{background:radial-gradient(circle at 50% 36%,#24486a,#12293F 48%,#0B1B2B);color:#FBF6EA;text-align:center;padding:0}
.tapa svg{position:absolute;left:19mm;top:17mm;width:110mm}.tapa .t{position:absolute;left:11mm;right:11mm;bottom:19mm}
.tapa h1{color:#FBF6EA;font-size:29pt;font-weight:900}.tapa h1 i{color:#EBC77C;font-style:normal}.tapa p{font:italic 500 11.5pt Fraunces,serif;color:#DCE6EE;margin-top:4mm}"""
def rueda(c):
    s='<svg viewBox="-110 -110 220 220">'
    for r in (104,72): s+=f'<circle r="{r}" fill="none" stroke="#EBC77C" stroke-width="1"/>'
    for i in range(36):
        a=i*math.pi/18; r=97 if i%4 else 92
        s+=f'<line x1="{r*math.cos(a):.1f}" y1="{r*math.sin(a):.1f}" x2="{104*math.cos(a):.1f}" y2="{104*math.sin(a):.1f}" stroke="#EBC77C" stroke-width=".9"/>'
    for i in range(9):
        a=(i*40-90)*math.pi/180; s+=f'<text x="{83*math.cos(a):.1f}" y="{83*math.sin(a)+6:.1f}" text-anchor="middle" font-family="Fraunces" font-weight="700" font-size="17" fill="#F8E4B0">{i+1}</text>'
    pts=[(62*math.cos((i*40-90)*math.pi/180),62*math.sin((i*40-90)*math.pi/180)) for i in range(9)]
    for k in range(9): a,b=pts[k],pts[(k+4)%9]; s+=f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#C8683F" stroke-width="1"/>'
    return s+f'<circle r="25" fill="#C8683F"/><text y="{9 if len(c)<3 else 6}" text-anchor="middle" font-family="Fraunces" font-weight="900" font-size="{27 if len(c)<3 else 17}" fill="#FBF6EA">{c}</text></svg>'
def tapa(c,t,s): return f'<section class="pg tapa">{rueda(c)}<div class="t"><h1>{t}</h1><p>{s}</p></div></section>'
AVISO='Contenu de divertissement et de réflexion personnelle. La numérologie n’est pas une science et ne prédit pas l’avenir. Ce livre ne remplace pas un avis médical, psychologique, juridique ou financier.'
def nb(x): return re.sub(r' (?=[:;?!»])','\u00a0',x).replace('« ','«\u00a0')
def doc(nom,c,t,s,pags):
    pags=[nb(p) for p in pags]
    cu=tapa(c,t,s); b=cu
    for i,p in enumerate(pags,2): b+=f'<section class="pg">{p}<div class="fo"><span>{e(nom)}</span><span>{i}</span></div></section>'
    for pref,cuerpo in (('',b),('tapa - ',cu)):
        h=f'{TMP}/{pref}{nom}.html'; open(h,'w').write(f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{e(nom)}</title><style>{CSS}</style></head><body>{cuerpo}</body></html>')
        pdf=f'{OUT}/{nom}.pdf' if not pref else f'{TMP}/{pref}{nom}.pdf'
        subprocess.run([CH,'--headless=new','--disable-gpu','--no-pdf-header-footer',f'--user-data-dir={TMP}/.prof','--virtual-time-budget=9000',f'--print-to-pdf={pdf}','file://'+h],check=True,capture_output=True)
    subprocess.run(['sips','-s','format','jpeg','-Z','1400',f'{TMP}/tapa - {nom}.pdf','--out',f'{OUT}/tapa - {nom}.jpg'],check=True,capture_output=True)
    print(nom,len(pags)+1,'pág')
if __name__!="__main__": raise ImportError("solo funciones")
# 1 · LIBRO
P=[]
P.append('<div class="k">Avant de commencer</div><h2>Comment lire ce livre</h2><p>Ta date de naissance donne trois nombres. Tu les as peut-être déjà vus dans le test. Tu n’as pas besoin de lire toutes les pages : va droit aux tiennes, puis reviens pour les personnes que tu aimes.</p><h3>1. Ton chemin de vie</h3><p>Il parle de ta façon d’avancer. C’est le nombre principal.</p><h3>2. Ton jour</h3><p>Il ajoute une nuance, un trait que tes proches reconnaissent vite.</p><h3>3. Ton année personnelle</h3><p>Il donne un thème à l’année en cours et change à chaque 1er janvier.</p><h3>Une manière de se regarder</h3><p>Garde ce qui te parle, laisse le reste. Un nombre ne décide pas à ta place. '+AVISO+'</p>')
P.append('<div class="k">Le calcul</div><h2>Trouver tes trois nombres</h2><p>On additionne les chiffres jusqu’à n’en garder qu’un seul. Exemple avec une naissance le 14 juin 1958.</p><h3>Le chemin de vie</h3><div class="op">1 + 4 + 6 + 1 + 9 + 5 + 8 = 34<br>3 + 4 = 7</div><h3>Le nombre du jour</h3><p>Va à la page de ton jour exact, ici le 14. Réduit, il donne 5.</p><h3>L’année personnelle 2027</h3><p>Garde ton jour et ton mois, remplace l’année de naissance par 2027.</p><div class="op">1 + 4 + 6 + 2 + 0 + 2 + 7 = 22<br>2 + 2 = 4</div><p>Dans ce livre, 11 et 22 sont eux aussi réduits à un seul chiffre. Leur nuance se trouve dans les pages des jours.</p>')
P.append('<div class="k">Tes nombres</div><h2>Note-les ici</h2><div class="f">'+''.join(f'<div>{x}</div>' for x in ('Ma date de naissance','Mon chemin de vie','Mon jour, réduit','Mon année personnelle 2027'))+'</div><h3>Ce que j’aimerais comprendre</h3><div class="f">'+'<div></div>'*5+'</div>')
for n,(t,por,fz,pt,am,tr,ar,ex) in CHEMINS.items():
    P.append(f'<div class="big">{n}</div><div class="k">Chemin de vie {n}</div><h2>{t}</h2><p>{por}</p><h3>Tes forces</h3><p>{fz}</p><h3>Ton point sensible</h3><p>{pt}</p>')
    P.append(f'<div class="k">Chemin de vie {n}</div><h3>En amour</h3><p>{am}</p><h3>Au travail</h3><p>{tr}</p><h3>Avec l’argent</h3><p>{ar}</p><div class="cj"><b>À essayer.</b> {ex}</div><h3>Mes notes</h3><div class="f">'+'<div></div>'*3+'</div>')
J=list(JOURS.items())
for i in range(0,31,6):
    g=J[i:i+6]; P.append(f'<div class="k">Le nombre de ton jour</div><h2>{"Né un" if len(g)==1 else "Naissances du"} {g[0][0]}{"" if len(g)==1 else " au "+str(g[-1][0])}</h2>'+''.join(f'<div class="j"><b>{a}</b><span>{b}</span></div>' for a,b in g)
      +('<h3>Et le reste de ta date ?</h3><p>Ton jour ne remplace pas ton chemin de vie. Lis les deux à la suite : le premier dit comment tu avances, le second ce que tu y ajoutes. Quand ils semblent se contredire, demande-toi dans quelles situations tu passes de l’un à l’autre.</p>' if len(g)==1 else ''))
for n,(t,q,a,l) in ANNEES.items():
    P.append(f'<div class="big">{n}</div><div class="k">Année personnelle {n}</div><h2>{t}</h2><p>{q}</p><h3>À nourrir</h3><p>{a}</p><h3>À laisser reposer</h3><p>{l}</p><h3>Avant, après</h3><p>Tu sors d’une année {9 if n==1 else n-1}, « {ANNEES[9 if n==1 else n-1][0].lower()} ». Tu vas vers une année {1 if n==9 else n+1}, « {ANNEES[1 if n==9 else n+1][0].lower()} ».</p><h3>Trois choses que je veux faire cette année</h3><div class="f">'+'<div></div>'*3+'</div>')
doc('Le Grand Livre du Code de Naissance','7','Le Grand Livre du<br><i>Code de Naissance</i>','Les 9 chemins de vie, les 31 jours, les 9 années',P)
# 2 · CALENDARIO
P=['<div class="k">Mode d’emploi</div><h2>Ton année, mois par mois</h2><p>Calcule d’abord ton année personnelle 2027 : ton jour + ton mois + 2 + 0 + 2 + 7, réduit à un seul chiffre.</p><div class="op">14 juin : 1 + 4 + 6 + 2 + 0 + 2 + 7 = 22<br>2 + 2 = 4</div><p>Va ensuite à la page de ton nombre. Chaque mois y a son thème et une idée simple à mettre en pratique.</p><p>Le nombre du mois s’obtient en ajoutant ton année personnelle au numéro du mois. Ce calendrier propose un rythme, il n’annonce pas d’événements.</p>']
for n in ANNEES:
    P.append(f'<div class="k">2027 · Année personnelle {n}</div><h2>{ANNEES[n][0]}</h2>'+''.join(f'<div class="m"><b>{MES[m-1]}</b><i>{red(n+m)}</i><span><b>{MOIS[red(n+m)][0]}.</b> {MOIS[red(n+m)][1]}</span></div>' for m in range(1,13)))
doc('Ton Calendrier 2027','2027','Ton Calendrier<br><i>2027</i>','Le thème de chaque mois selon ton année personnelle',P)
# 3 · AFINIDADES
P=['<div class="k">Mode d’emploi</div><h2>Deux nombres face à face</h2><p>Prends ton chemin de vie et celui de l’autre personne. Cherche la page du plus petit des deux, puis le second nombre.</p><p>Exemple : un 7 et un 3. Va à la page du 3, puis à la ligne « 3 et 7 ».</p><h3>En couple</h3><p>Lis la ligne à deux, à voix haute. Demande à l’autre ce qu’il ou elle trouve juste.</p><h3>En famille</h3><p>Avec un enfant ou un parent, lis surtout ce qui vous agace : c’est souvent une différence de rythme.</p><h3>Entre amis</h3><p>Sers-t’en pour répartir les rôles dans un projet ou un voyage.</p><div class="cj"><b>Aucune mauvaise combinaison.</b> Ces pages ne disent pas avec qui rester ni qui quitter. Elles donnent un sujet de conversation.</div>']
for n in range(1,10):
    it=[(b,t) for (a,b),t in AFF.items() if a==n]; ot=[(a,t) for (a,b),t in AFF.items() if b==n and a<n]
    for j in range(0,len(it),6): P.append(f'<div class="big">{n}</div><div class="k">Affinités du {n}</div><h2>{CHEMINS[n][0]}</h2><div style="clear:both"></div>'+''.join(f'<div class="j"><b style="flex-basis:17mm;font-size:14pt">{n} et {b}</b><span>{t}</span></div>' for b,t in it[j:j+6])+(f'<p style="margin-top:5mm;font-size:9pt">Pour les nombres plus petits que {n}, va à la page de l’autre personne.</p>' if n>1 and j+6>=len(it) else ''))
doc('Le Guide des Affinités','1+1','Le Guide des<br><i>Affinités</i>','En couple, en famille et entre amis',P)
# 4 · CARNET
P=['<div class="k">Mode d’emploi</div><h2>Un code pour chaque proche</h2><p>Imprime une fiche par personne. Note sa date, fais l’addition avec elle, puis ouvrez ensemble le Grand Livre à la bonne page.</p><h3>Avec un enfant</h3><p>Fais-lui faire le calcul. Ne lui colle pas d’étiquette : demande-lui plutôt ce qui lui ressemble.</p><h3>Avec un parent âgé</h3><p>La date est un bon prétexte. Demande où la famille vivait, quel temps il faisait, qui était là.</p><h3>Rappel du calcul</h3><div class="op">Tous les chiffres de la date,<br>additionnés jusqu’à n’en garder qu’un</div>']
for i in range(8): P.append('<div class="k">Fiche à imprimer</div><h2>Le code de…</h2><div class="f">'+''.join(f'<div>{x}</div>' for x in ('Prénom','Date de naissance','Mon addition','Chemin de vie','Jour, réduit','Année personnelle 2027'))+'</div><h3>Ce qui lui ressemble</h3><div class="f">'+'<div></div>'*2+'</div><h3>Notre affinité</h3><div class="f">'+'<div></div>'*2+'</div>')
P.append('<div class="k">Vue d’ensemble</div><h2>Toute la famille</h2><div class="f">'+'<div style="justify-content:space-between"><span>Prénom</span><span>Chemin</span><span>Année 2027</span></div>'*13+'</div>')
doc('Le Carnet des Proches','+','Le Carnet<br><i>des Proches</i>','Le code de tes enfants, petits-enfants et amis',P)
