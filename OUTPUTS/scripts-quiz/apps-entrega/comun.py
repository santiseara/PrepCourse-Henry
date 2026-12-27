import json,os,re
B=os.path.expanduser('~/Desktop/apps-entrega/')
CDN='https://cdn.impultienda.ar/members-public/62427f56-bce1-4642-a7fa-234b660ca1dd/members/'
IMG={'marta':CDN+'11651632-bfeb-42d9-adb7-278ed82a4d16.webp','mesa':CDN+'d7618dd8-d57e-470f-9212-91a24e2ffe33.webp','retrato':CDN+'67894c86-895e-4a28-9d27-563bc553fd49.webp','reloj':CDN+'73aa73e1-15ed-4061-ac5b-594dcef95200.webp','ojo':CDN+'d1d244f6-6276-4e89-9ff1-8f677cc2d649.webp'}
def norm(s): return re.sub(r'[^\w]','',re.sub(r'[\U0001F000-\U0001FFFF\u2600-\u27BF\uFE0F]','',s)).lower()
def tienda(st): return json.load(open(B+'tiendas/'+st+'/tienda.json'))
def orden_embudo(st):
    for l in open(B+'embudos.txt'):
        if l.split(' | ')[0].split(' (')[0].strip()==st and 'UpSell 1' in l:
            return [norm(x.split('~',1)[1]) for x in re.findall(r'UpSell \d~[^;]+',l)]
    return None
def ups(st):
    H=tienda(st); U=[e for e in H['ebooks'] if e['type']=='upsell']; o=orden_embudo(st)
    if o:
        def k(e):
            n=norm(e['title'])
            for i,x in enumerate(o):
                if x.replace('~','')[:18]==n[:18] or x[:12]==n[:12]: return i
            raise SystemExit('sin match en embudo: '+st+' '+e['title'])
        U=sorted(U,key=k)
    return U
def libro(f):
    from libro_angosto import es_angosto,secciones
    if es_angosto(f): return secciones(f)
    from bonos_gen import cap_html
    return [(t,'',h) for t,intro,h in cap_html(f)]

LOC={'ar':'ar-SA-u-nu-latn','hr':'hr-HR','he':'he-IL','sl':'sl-SI','es':'es-AR','en':'en-US','fr':'fr-FR','hu':'hu-HU','pl':'pl-PL','pt':'pt-PT','cs':'cs-CZ','sk':'sk-SK','bg':'bg-BG','no':'nb-NO','da':'da-DK','sv':'sv-SE','el':'el-GR','nl':'nl-NL','ro':'ro-RO','it':'it-IT','fi':'fi-FI','ja':'ja-JP','ko':'ko-KR'}
