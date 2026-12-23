# -*- coding: utf-8 -*-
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
def limpia_ja(t):   # el PDF japonés sale con radicales Kangxi y espacios entre ideogramas
    import unicodedata
    S={'⻑':'長','⻘':'青','⺟':'母','⻄':'西','⻝':'食','⻩':'黄','⻤':'鬼','⻲':'亀','⻨':'麦','⺠':'民','⻁':'虎','⻯':'竜','⻭':'歯','⻫':'斉','⻃':'覀','⻆':'角','⿊':'黒','⼾':'戸'}
    t=''.join(S.get(c) or (unicodedata.normalize('NFKC',c) if 0x2E80<=ord(c)<=0x2FDF or 0xF900<=ord(c)<=0xFAFF else c) for c in t)
    t=re.sub('[\x00-\x08\x0b-\x1f\xad]','',t); J='[぀-ヿ㐀-鿿々〆　-〿＀-￯]'; g=r'((?:<[^>]+>)*)'
    for _ in (1,2): t=re.sub('(?<='+J+')'+g+'[ \u00a0]+'+g+'(?='+J+')',r'\1\2',t); t=re.sub('(?<='+J+')[ \u00a0]+(?=[0-9])|(?<=[0-9])[ \u00a0]+(?='+J+')','',t)
    t=re.sub(r'(?<=\d) (?=\d世紀)','',t); t=re.sub(r'2 0 2 7','2027',t); t=re.sub(r' *· *','・',t)
    t=re.sub(r'<p>月 ✦ *力が高まる日 ○ *区切りの日</p>','<p><b>✦</b> 力が高まる日　○ 区切りの日</p>',t)
    t=re.sub(r'<p[^>]*>([\d・]+)</p><p[^>]*>(\d+月)([\d・]+)</p>',r'<p><b>\2</b>　✦ \3　○ \1</p>',t)   # calendario: una línea por mes
    F=re.findall(r'<p[^>]*>(\d)([鏡旅師労補]{9})</p>',t)
    if len(F)==9:   # tabla de vínculos
        c=lambda x,h=0:'<td style="padding:6px 0;text-align:center;border:1px solid rgba(255,255,255,.14)'+(';font-weight:700' if h else '')+'">'+x+'</td>'
        tb='<table style="width:100%;border-collapse:collapse;table-layout:fixed"><tr>'+c('')+''.join(c(str(q),1) for q in range(1,10))+'</tr>'+''.join('<tr>'+c(a,1)+''.join(c(z) for z in b)+'</tr>' for a,b in F)+'</table>'
        t=re.sub(r'(<p[^>]*>1 2 3 4 5 6 7 8 9</p>)?(<p[^>]*>\d[鏡旅師労補]{9}</p>)+',tb,t,count=1)
        t=t.replace('鏡鏡・補補い合うふたり・旅旅の道連れ・労いたわりの縁・師師と弟子','鏡＝鏡 ／ 補＝補い合うふたり ／ 旅＝旅の道連れ ／ 労＝いたわりの縁 ／ 師＝師と弟子')
    return t
mods=[txt('start'),bk(main,'main')]
for e in sorted([e for e in E if e['type']=='bonus'],key=lambda e:e['title']): mods.append(bk(e))
mods.append(txt('help'))
if lg=='ja':
    sys.path.insert(0,os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-jp')); from contenido_mapa_jp import REGISTROS
    for m in mods[1:-1]:
        for x in m['items']:
            for k in ('t','s','h'): x[k]=limpia_ja(x[k])
            r=re.match(r'([1-9])・',x['t'])
            if m['key']=='main' and r:   # los nombres van en dos columnas en el PDF y salen mezclados
                a,b=[q.replace(' · ','・') for q in REGISTROS[int(r.group(1))]['nombres']]
                x['h'],k=re.subn(r'<p class="k">女性なら男性なら</p><p[^>]*>.*?</p>','<p>女性なら：'+a+'<br>男性なら：'+b+'</p>',x['h']); assert k==1,x['t']
            x['h']=x['h'].replace('生まれ運命数：','生まれ<br>運命数：').replace(' 6誕生日数：','6<br>誕生日数：').replace(' 5カルマ数：','5<br>カルマ数：').replace('運命数誕生日数カルマ数','運命数 ＿＿　誕生日数 ＿＿　カルマ数 ＿＿')
U=[{'t':re.sub(r'\s*[\U0001F000-\U0001FFFF\u2600-\u27BF\uFE0F]+','',e['title']).strip(),'s':'','url':'https://'+st+'.impultienda.ar/checkout?p='+e['id'],'p':e['price'],'c':e['orig'],'intro':e['desc'] or '','ben':[],'img':e['mk'],'q':''} for e in ups(st)]
cur='ARS' if st=='tu-vida-pasada' else 'USD'
P={'id':st,'lang':lg,'loc':LOC[lg],'cur':cur,'theme':'vp','title':main['title'],'expert':'瀬川宗一' if lg=='ja' else F['L']['hello'].split()[-1].rstrip('.!'),'L':F['L'],'img':{'expert':main['mk'],'hero':main['mk']},'mods':mods,'ups':U}
os.makedirs(B+'packs',exist_ok=True); json.dump(P,open(B+'packs/'+st+'.json','w'),ensure_ascii=False)
print(st,lg,cur,[(m['key'],m['t'][:22],len(m['items']),'A' if m.get('audio') else '') for m in mods],[(u['t'][:16],u['p']) for u in U])
