# Tiempos por palabra (Whisper alineado contra el guion) + anclas de las manos. Uso: python3 palabras_gen.py en|hu
import sys, json, difflib, unicodedata, re
from faster_whisper import WhisperModel
LG=sys.argv[1]; V=f'{LG}/voz'
def norm(s):
    if LG in ('ja','ko'): return re.sub(r'[^\w]|_','',s)   # japonés: el guion viene partido en 文節 con espacios
    if LG=='ar':   # árabe: sin vocales breves ni tatweel, y letras que Whisper escribe distinto
        s=''.join(c for c in unicodedata.normalize('NFKC',s) if unicodedata.category(c)!='Mn' and c!='ـ')
        return re.sub(r'[^\w]|_','',s.translate(str.maketrans('أإآٱىةؤئ','اااايهوي')))
    if LG in ('uk','bg'): return re.sub(r'[^\w]|_','',s.lower().replace('ʼ','').replace("'",'').replace('’',''))   # cirílico: no pasar a ascii
    return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
m=WhisperModel('medium' if LG in ('pl','pt','cs','uk','bg','no','fi','ja','sl','ar','ko') else 'small',device='cpu',compute_type='int8')
PRECIO={'ko':(['이만','삼천구백','원.'],'23,900원.'),'ar':(['سبعة','وستون','ريالًا.'],'67 ر.س.'),'sl':(['šestnajst','evrov','in','devetdeset','centov.'],'16,90 €.'),'ja':(['二千','九百円。'],'2,900円。'),'fi':(['kuusitoista','euroa','ja','yhdeksänkymmentä','senttiä.'],'16,90 €.'),'en':(['seventeen','dollars','and','ninety','cents.'],'$17.90.'),'hu':(['ötezer-kilencszázkilencven','forintot.'],'5990 Ft-ot.'),'de':(['siebzehn','Euro','neunzig.'],'17,90 €.'),'it':(['diciassette','euro','e','novanta.'],'17,90 €.'),'pt':(['quinze','euros','e','noventa','cêntimos.'],'15,90 €.'),'cs':(['čtyři','sta','devět','korun.'],'409 Kč.'),'uk':(['сімсот','девʼяносто','девʼять','гривень.'],'799 грн.'),'bg':(['шестнайсет','евро','и','деветдесет','цента.'],'16,90 €.'),'no':(['hundre','og','syttini','kroner.'],'179 kr.'),'pl':(['pięćdziesiąt','dziewięć','złotych','dziewięćdziesiąt','dziewięć','groszy.'],'59,99 zł.')}[LG]
ANC={'ko':{'desenho':{'VOZ_PRONTO':'네, 이제부터는','LAPIS_INI':'그리기 시작할게요.','LAPIS_FIM':'얼굴선을 그리고 있어요.','VOLTA':'자...'},'recado':{'PRECO_T':'이만'}},
     'ar':{'desenho':{'VOZ_PRONTO':'حسنًا، الآن','LAPIS_INI':'أبدأ الرسم.','LAPIS_FIM':'يستحقه.','VOLTA':'و...'},'recado':{'PRECO_T':'سبعة'}},
     'sl':{'desenho':{'VOZ_PRONTO':'No, zdaj','LAPIS_INI':'Začenjam risati.','LAPIS_FIM':'zasluži.','VOLTA':'In...'},'recado':{'PRECO_T':'šestnajst'}},
     'ja':{'desenho':{'VOZ_PRONTO':'はい、 ここからは','LAPIS_INI':'描きはじめますね。','LAPIS_FIM':'輪郭を 描いて います。','VOLTA':'はい…'},'recado':{'PRECO_T':'二千'}},
     'fi':{'desenho':{'VOZ_PRONTO':'No niin, nyt','LAPIS_INI':'Alan piirtää.','LAPIS_FIM':'ansaitsee.','VOLTA':'Ja...'},'recado':{'PRECO_T':'kuusitoista'}},
     'en':{'desenho':{'VOZ_PRONTO':'There,','LAPIS_INI':'Let me start','LAPIS_FIM':'deserves.','VOLTA':'There...'},'recado':{'PRECO_T':'seventeen'}},
     'hu':{'desenho':{'VOZ_PRONTO':'Így, most','LAPIS_INI':'Hadd kezdjem','LAPIS_FIM':'gondossággal.','VOLTA':'Így...'},'recado':{'PRECO_T':'ötezer-kilencszázkilencven'}},
     'de':{'desenho':{'VOZ_PRONTO':'So, jetzt','LAPIS_INI':'Ich fange','LAPIS_FIM':'verdient.','VOLTA':'So...'},'recado':{'PRECO_T':'siebzehn'}},
     'it':{'desenho':{'VOZ_PRONTO':'Ecco, ora','LAPIS_INI':'Comincio il tuo','LAPIS_FIM':'merita.','VOLTA':'Ecco...'},'recado':{'PRECO_T':'diciassette'}},
     'pt':{'desenho':{'VOZ_PRONTO':'Muito bem, agora','LAPIS_INI':'Vou começar o teu','LAPIS_FIM':'merece.','VOLTA':'E...'},'recado':{'PRECO_T':'quinze'}},
     'bg':{'desenho':{'VOZ_PRONTO':'Така, а сега','LAPIS_INI':'Започвам да рисувам.','LAPIS_FIM':'заслужава.','VOLTA':'И...'},'recado':{'PRECO_T':'шестнайсет'}},
     'uk':{'desenho':{'VOZ_PRONTO':'Отже, а тепер','LAPIS_INI':'Починаю малювати.','LAPIS_FIM':'заслуговує.','VOLTA':'І...'},'recado':{'PRECO_T':'сімсот'}},
     'cs':{'desenho':{'VOZ_PRONTO':'Tak, a teď','LAPIS_INI':'Pustím se do','LAPIS_FIM':'zaslouží.','VOLTA':'A...'},'recado':{'PRECO_T':'čtyři'}},
     'no':{'desenho':{'VOZ_PRONTO':'Så, nå er','LAPIS_INI':'Jeg begynner å tegne.','LAPIS_FIM':'fortjener.','VOLTA':'Og...'},'recado':{'PRECO_T':'hundre'}},
     'pl':{'desenho':{'VOZ_PRONTO':'Dobrze, teraz','LAPIS_INI':'Zaczynam twój','LAPIS_FIM':'zasługuje.','VOLTA':'No i...'},'recado':{'PRECO_T':'pięćdziesiąt'}}}[LG]
res={}; anc={}
for n in ['desenho','recado']:
    segs,_=m.transcribe(f'{V}/{n}_f.wav',language=LG,word_timestamps=True,vad_filter=False,condition_on_previous_text=False)
    W=[w for s in segs for w in s.words]
    G=open(f'{V}/{n}.txt').read().split()
    a=[norm(w.word) for w in W]; b=[norm(g) for g in G]
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    T=[None]*len(G); diffs=[]
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op!='equal': diffs.append((op,' '.join(w.word for w in W[i1:i2]),' '.join(G[j1:j2])))
        if op=='equal' or (op=='replace' and i2-i1==j2-j1):
            for k in range(j2-j1): T[j1+k]=(W[i1+k].start,W[i1+k].end)
        elif op=='replace' and i2>i1:
            s,e=W[i1].start,W[i2-1].end; L=j2-j1
            for k in range(L): T[j1+k]=(s+(e-s)*k/L, s+(e-s)*(k+1)/L)
    for k in range(len(G)):
        if T[k] is None:
            p=next((T[j] for j in range(k-1,-1,-1) if T[j]),(0,0)); q=next((T[j] for j in range(k+1,len(G)) if T[j]),(p[1]+.3,p[1]+.3))
            T[k]=(p[1],q[0] if q[0]>p[1] else p[1]+.2)
    if LG in ('ja','ko'):   # sin espacios y con otros kanji: se alinea por carácter en kana (ja/alinear.py)
        sys.path.insert(0,LG); from alinear import alinear
        o,cob=alinear([(w.start,w.end,w.word) for w in W],G,W[-1].end); T=[(x[0],x[1]) for x in o]; diffs=[f'cobertura {cob:.3f}']
    R=[{'w':g,'s':round(t[0],2),'e':round(t[1],2)} for g,t in zip(G,T)]
    # anclas
    for key,frase in ANC[n].items():
        fw=frase.split(); idx=[i for i in range(len(G)) if G[i:i+len(fw)]==fw]
        assert idx,(key,frase)
        i=idx[0] if key!='VOLTA' else idx[-1]
        anc[key]=R[i+len(fw)-1]['e'] if key=='LAPIS_FIM' else R[i]['s']
    pw,pv=PRECIO
    for i in range(len(R)):
        if [r['w'] for r in R[i:i+len(pw)]]==pw:
            R[i:i+len(pw)]=[{'w':pv,'s':R[i]['s'],'e':R[i+len(pw)-1]['e']}]; break
    else:
        if n=='recado': raise SystemExit('no encontré el precio')
    res[n]=R
    print(n,len(G),'palabras; diferencias con whisper:',diffs,'· fin',R[-1]['e'])
json.dump(res,open(f'{V}/leg.json','w'),ensure_ascii=False)
json.dump(anc,open(f'{V}/anclas.json','w')); print('anclas',anc)
