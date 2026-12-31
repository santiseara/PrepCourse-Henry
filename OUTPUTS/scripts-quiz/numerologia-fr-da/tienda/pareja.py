# pareja.py : rehace en fr_U2 los parrafos donde el "vous" original puede ser la pareja (plural correcto)
import re,json,sys
src=open('repasa.py').read();sys.argv=['repasa.py','fr','U2'];__file__='repasa.py'
exec(src[:src.index("C=json.load(open(ch))")])
C=json.load(open(ch));ks=[k for k in T if VO.search(T[k])]
R0=R;R="Each paragraph uses 'vous'. Decide by meaning: when it speaks to ONE reader, change to 'tu' (te, toi, ton, ta, tes; imperative singular; feminine agreement). When 'vous' means BOTH people of a couple/duo/family together (e.g. 'Ensemble, vous pouvez', 'vous voulez le bien l'un de l'autre', 'entre vous', 'vos deux rythmes', 'vous avancez ensemble'), KEEP it as 'vous/votre/vos' plural. Never produce 'Ensemble, tu'. The result must be natural and logically correct French. Also fix spelling and grammar. KEY TAKEAWAY = À RETENIR, WATCH OUT = ATTENTION."
lo=[{k:T[k] for k in ks[i:i+15]} for i in range(0,len(ks),15)];r={}
for x in TP(3).map(ask,lo): r.update(x)
print(len(ks),'pedidos',len(r),'recibidos')
n=[k for k in r if r[k]!=C.get(k)];C.update(r);json.dump(C,open(ch,'w'),ensure_ascii=False,indent=0)
for k in ks:
    if VO.search(C[k]): print('V',k,C[k][:330])
