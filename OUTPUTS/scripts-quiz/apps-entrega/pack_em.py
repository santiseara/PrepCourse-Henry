# pack_em.py <tienda> <idioma> [trad.json] -> ../packs/<tienda>.json  (Emergency Medicine)
import sys,json,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from comun import *
st,lg=sys.argv[1],sys.argv[2]
if lg=='he': from libro_he import libro_he as libro   # PDF hebreos: orden bidi propio
if lg=='ro': from libro_ro import cap_html as libro   # ă î ș ț: pypdf las separa
if lg=='hr': from libro_hr import cap_html as libro   # č ć đ š ž
if lg=='el': from libro_el import cap_html as libro   # griego
F=json.load(open(sys.argv[3] if len(sys.argv)>3 else B+'trad/em_'+lg+'.json'))
H=tienda(st); E=H['ebooks']; T=B+'tiendas/'+st+'/'
main=[e for e in E if e['type']=='main'][0]
def txt(key):
    m=F['mods'][key]; return {'key':key,'t':m['t'],'s':m['s'],'img':main['mk'],'items':[{'t':x['t'],'s':x.get('s',''),'h':x['h'],'img':''} for x in m['items']]}
def bk(e,key='book'):
    its=[{'t':t,'s':s,'h':'<div class="ra">'+h+'</div>','img':''} for t,s,h in libro(T+e['f_pdf'])]
    return {'key':key,'t':re.split(r'\s+—\s+',re.sub(r'^Bonus #\d+:\s*','',e['title']))[0],'s':'','img':e['mk'],'items':its}
mods=[txt('start'),bk(main,'main')]
for e in sorted([e for e in E if e['type']=='bonus'],key=lambda e:(e.get('sort') or 0,e['f_pdf'])): mods.append(bk(e))
mods.append(txt('help'))
def kind(t):
    for k,em in (('assistant','🤖'),('chart','⚖'),('pediatric','👶'),('winter','❄')):
        if em in t: return k
    raise SystemExit('pospago sin tipo: '+t)
U=[{'t':re.sub(r'\s*[\U0001F000-\U0001FFFF\u2600-\u27BF\uFE0F]+','',e['title']).strip(),'s':'','url':'https://'+st+'.impultienda.ar/checkout?p='+e['id'],'p':e['price'],'c':e['orig'],'intro':F['ups'][kind(e['title'])]['intro'],'ben':[],'img':e['mk'],'q':''} for e in ups(st)]
P={'id':st,'lang':lg,'loc':LOC[lg],'cur':'USD','theme':'em','title':re.split(r'\s+—\s+',main['title'])[0],'expert':'','L':F['L'],'img':{'expert':main['mk'],'hero':main['mk']},'mods':mods,'ups':U}
json.dump(P,open(B+'packs/'+st+'.json','w'),ensure_ascii=False)
print(st,lg,[(m['key'],m['t'][:22],len(m['items'])) for m in mods],[(u['t'][:16],u['p']) for u in U])
