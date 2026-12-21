# pack_vp.py <tienda> <idioma> [trad.json] -> ../packs/<tienda>.json
import sys,json,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from comun import *
st,lg=sys.argv[1],sys.argv[2]; F=json.load(open(sys.argv[3] if len(sys.argv)>3 else B+'trad/vp_'+lg+'.json'))
H=tienda(st); E=H['ebooks']; T=B+'tiendas/'+st+'/'
main=[e for e in E if e['type']=='main'][0]
def txt(key):
    m=F['mods'][key]; return {'key':key,'t':m['t'],'s':m['s'],'img':main['mk'],'items':[{'t':x['t'],'s':x.get('s',''),'h':x['h'],'img':''} for x in m['items']]}
def bk(e,key='book'):
    its=[{'t':t,'s':s,'h':'<div class="ra">'+h+'</div>','img':''} for t,s,h in (libro(T+e['f_pdf']) if e['f_pdf'] else [])]
    m={'key':key,'t':re.sub(r'\s*\((audio|lydfil|aud[^)]*|lyd[^)]*|ljud[^)]*|hang[^)]*)\)\s*$','',e['title'],flags=re.I),'s':'','img':e['mk'],'items':its}
    if e.get('ext') and re.search(r'\.(mp3|m4a|wav|ogg)(\b|$)',e['ext'].split('?')[0]) or (e.get('ext') and 'store-resources' in e['ext']): m['audio']=e['ext']
    return m
mods=[txt('start'),bk(main,'main')]
for e in sorted([e for e in E if e['type']=='bonus'],key=lambda e:e['title']): mods.append(bk(e))
mods.append(txt('help'))
U=[{'t':re.sub(r'\s*[\U0001F000-\U0001FFFF\u2600-\u27BF\uFE0F]+','',e['title']).strip(),'s':'','url':'https://'+st+'.impultienda.ar/checkout?p='+e['id'],'p':e['price'],'c':e['orig'],'intro':e['desc'] or '','ben':[],'img':e['mk'],'q':''} for e in ups(st)]
cur='ARS' if st=='tu-vida-pasada' else 'USD'
P={'id':st,'lang':lg,'loc':LOC[lg],'cur':cur,'theme':'vp','title':main['title'],'expert':F['L']['hello'].split()[-1].rstrip('.!'),'L':F['L'],'img':{'expert':main['mk'],'hero':main['mk']},'mods':mods,'ups':U}
os.makedirs(B+'packs',exist_ok=True); json.dump(P,open(B+'packs/'+st+'.json','w'),ensure_ascii=False)
print(st,lg,cur,[(m['key'],m['t'][:22],len(m['items']),'A' if m.get('audio') else '') for m in mods],[(u['t'][:16],u['p']) for u in U])
