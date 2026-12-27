# pack_ret.py <tienda> <idioma> [trad.json] -> ../packs/<tienda>.json
import sys,json,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from comun import *
st,lg=sys.argv[1],sys.argv[2]
if lg in('ja','ko'):   # libro propio y fotos de la experta asiática (data URI)
    if lg=='ja': from libro_ja import cap_html
    else: from libro_ko import cap_html
    import base64,io; from PIL import Image
    J=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-quiz/retrato-amor/ja/img/')
    for k,f in (('marta','marta-apres.webp'),('mesa','marta-mesa.webp')):
        i=Image.open(J+f).convert('RGB'); i.thumbnail((720,720)); o=io.BytesIO(); i.save(o,'webp',quality=72); IMG[k]='data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
elif lg=='sl': from libro_sl import cap_html   # č š ž: el lector común las separa
elif lg=='ar': from libro_ar import cap_html   # derecha a izquierda
else: from bonos_gen import cap_html
EXP={'ar':'مارتا نهرا','ja':'川瀬まり','ko':'강마리','sl':'Marta'}
def limpia(d): return re.sub(r'\s*(自然な日本語の「です|医療的な助言は入れない|Brez zdravniških nasvetov|자연스러운 한국어|Naravna slovenščina, tikanje).*$','',d,flags=re.S)  # indicaciones para la IA
F=json.load(open(sys.argv[3] if len(sys.argv)>3 else B+'trad/ret_'+lg+'.json'))
H=tienda(st); E=H['ebooks']; T=B+'tiendas/'+st+'/'
main=[e for e in E if e['type']=='main'][0]
def mod(key,src,img,its_img=None):
    m=F['mods'][src]; it=[]
    for k,x in enumerate(m['items']):
        it.append({'t':x['t'],'s':x.get('s',''),'h':x['h'],'img':(its_img or {}).get(k,'')})
    return {'key':key,'t':m['t'],'s':m['s'],'img':img,'items':it}
mods=[mod('start','start',IMG['marta'],{0:IMG['marta'],1:IMG['mesa']}),
      mod('main','main',IMG['retrato'],{0:IMG['retrato'],2:IMG['reloj'],4:IMG['ojo']}),
      mod('plan','plan',IMG['mesa'])]
for e in E:
    if e['type']!='bonus' or not e['f_pdf']: continue
    C=cap_html(T+e['f_pdf'])
    mods.append({'key':'book','t':e['title'],'s':'','img':e['mk'],'items':[{'t':t,'s':'','h':'<div class="ra">'+h+'</div>','img':''} for t,intro,h in C]})
mods.append(mod('help','help',IMG['ojo']))
U=[]
for e in ups(st):
    U.append({'t':re.sub(r'\s*[\U0001F000-\U0001FFFF\u2600-\u27BF\uFE0F]+','',e['title']).strip(),'s':'','url':'https://'+st+'.impultienda.ar/checkout?p='+e['id'],'p':e['price'],'c':e['orig'],'intro':limpia(e['desc'] or ''),'ben':[],'img':e['mk'],'q':''})
wk=F['weeks']; weeks=[{'at':0,'label':wk[0]},{'at':1,'label':wk[1]},{'at':8,'label':wk[2]},{'at':15,'label':wk[3]}]
P={'id':st,'lang':lg,'loc':LOC[lg],'cur':'USD','theme':'ret','title':main['title'],'expert':EXP.get(lg) or F['L']['hello'].split()[-1].rstrip('.!'),'L':F['L'],'img':{'expert':IMG['marta'],'hero':IMG['retrato']},'mods':mods,'ups':U,'weeks':weeks}
os.makedirs(B+'packs',exist_ok=True); json.dump(P,open(B+'packs/'+st+'.json','w'),ensure_ascii=False)
print(st,lg,[ (m['key'],len(m['items'])) for m in mods],[ (u['t'][:18],u['p']) for u in U])
