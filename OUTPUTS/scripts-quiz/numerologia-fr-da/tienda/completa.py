# completa las fichas: tabla maestra entera, 12 ejemplos calculados, 45 combinaciones, 90 dias, regalo 3
import json,unicodedata
A=[11,22,33,44,88];V={c:i%9+1 for i,c in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ')}
def norm(n):
    n=n.upper().replace('Œ','OE').replace('Æ','AE').replace('Ø','O').replace('Å','A')
    return [c for c in unicodedata.normalize('NFD',n) if c in V]
def red(n): return n if n<10 else red(sum(map(int,str(n))))
def ej(n):
    v=[V[c] for c in norm(n)];s=sum(v);t=f"{n} : {' + '.join(map(str,v))} = {s}"
    p=s
    while p>9: q=sum(map(int,str(p)));t+=f", {' + '.join(str(p))} = {q}";p=q
    return t
comb=', '.join(f'{a}-{b}' for a in range(1,10) for b in range(a,10));assert comb.count(',')==44
C=dict(fr=dict(nom='Marie Claire Sophie Nathalie Isabelle Céline Camille Julien Martin Dupont Bernard Moreau'.split(),
 v='0 ou 5 = 11 ; 1 ou 6 = 22 ; 2 ou 7 = 33 ; 3 ou 8 = 44 ; 4 ou 9 = 88',fila='dernier chiffre {} = nombre maître {}',tab='Tableau complet de 10 lignes, à recopier en entier et sans raccourci : ',
 e='12 exemples calculés avec des prénoms courants en France, chaque calcul exact selon le tableau.',e2='12 exemples déjà calculés, à recopier exactement sans rien changer : ',
 c='(de 1 avec 1 à 9 avec 9), un paragraphe par combinaison',c2='(écrire les 45, une par une, sans en sauter aucune : {}), un paragraphe par combinaison',
 d='sans en sauter un seul',d2='écrits tous les 90 un par un, sans en sauter un seul, sans résumer et sans regrouper plusieurs jours',
 t3='Cadeau 3 · Les feuilles de calcul à imprimer',d3='Les feuilles vides à imprimer : tableau des lettres, nombre du destin, nombre du nom, nombre maître, une page pour chacune des 3 nuits et une feuille de suivi de 7 jours.'),
da=dict(nom='Anne Kirsten Mette Hanne Lene Susanne Søren Jørgen Jensen Nielsen Hansen Møller'.split(),
 v='0 eller 5 = 11; 1 eller 6 = 22; 2 eller 7 = 33; 3 eller 8 = 44; 4 eller 9 = 88',fila='sidste ciffer {} = mestertal {}',tab='En fuld tabel med 10 rækker, der skal gengives helt uden forkortelser: ',
 e='12 udregnede eksempler med almindelige danske navne, hvor hver beregning er korrekt efter tabellen.',e2='12 færdigt udregnede eksempler, der skal gengives nøjagtigt uden ændringer: ',
 c='(fra 1 med 1 til 9 med 9), et afsnit til hver kombination',c2='(skriv alle 45, én for én, uden at springe nogen over: {}), et afsnit til hver kombination',
 d='uden at springe nogen over, hver dag',d2='alle 90 skrevet én for én uden at springe nogen over, uden at opsummere og uden at slå flere dage sammen, hver dag',
 t3='Gave 3 · Beregningsark til print',d3='Tomme ark til print: bogstavtabel, skæbnetal, navnetal, mestertal, en side til hver af de 3 nætter og et ark til at følge de 7 dage bagefter.'))
def r(t,a,b): assert t.count(a)==1,(t.count(a),a);return t.replace(a,b)
for L,c in C.items():
    j=json.load(open(f'todo_{L}.json'));P=j['prod'][:7]
    if 'dernier chiffre 0 =' in P[0]['d'] or 'sidste ciffer 0 =' in P[0]['d']: print(L,'ya');continue
    P[0]['d']=r(P[0]['d'],c['v'],c['tab']+'; '.join(c['fila'].format(i,A[i%5]) for i in range(10)))
    P[1]['d']=r(P[1]['d'],c['e'],c['e2']+'; '.join(map(ej,c['nom']))+'.')
    P[4]['d']=r(P[4]['d'],c['c'],c['c2'].format(comb));P[6]['d']=r(P[6]['d'],c['d'],c['d2'])
    P.append(dict(t=c['t3'],p='0',c='',d=c['d3']));j['prod']=P
    json.dump(j,open(f'todo_{L}.json','w'),ensure_ascii=False);print(L,[len(p['d']) for p in P]);print('; '.join(map(ej,c['nom'])))
