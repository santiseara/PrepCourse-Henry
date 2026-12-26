# Ebooks de Impul en ÁRABE: la capa de texto del PDF viene rota (ligaduras partidas), así que se lee la imagen de cada página.
# python3 leer_ar.py <carpeta tienda> 01 04 05  -> <carpeta>/01.lectura.json  [{n,tipo,titulo,intro,html,sigue,avisos}]   (retoma lo que falta)
import fitz,sys,os,re,json,base64,time,urllib.request
from concurrent.futures import ThreadPoolExecutor
key=re.search(r'KEY\s*=\s*["\']?([^\s"\']+)',open(os.path.expanduser('~/.config/herrero/gemini.env')).read()).group(1)
MODS=os.environ.get('MOD','gemini-3-flash-preview,gemini-3.5-flash,gemini-3.6-flash').split(',')   # rota si uno se queda sin cuota
P='''This is one page of an Arabic e-book for women. Transcribe it EXACTLY (keep every word, diacritic and digit as printed; do not correct or summarise). Return JSON:
{"tipo":"portada|indice|capitulo|contenido|cierre","titulo":"chapter title if this page opens a chapter, else empty","intro":"short intro under the chapter title, else empty","html":"page body","sigue":true if the first paragraph continues a sentence from the previous page,"avisos":["any real mistake: words in another language, broken or cut words, addressing the reader in masculine, spelling errors, medical advice, alcohol; empty if none"]}
html: only <p>,<h3>,<ul>,<ol>,<li>,<b>,<blockquote>,<div class="box"> (callouts, with their label in <b>). Reading order right to left, top to bottom. Leave out running headers, page numbers, chapter numbers and decoration. Numbered steps go in <ol>. A drop cap joins its word. For portada/indice leave html empty.'''
S={'type':'OBJECT','properties':{'tipo':{'type':'STRING'},'titulo':{'type':'STRING'},'intro':{'type':'STRING'},'html':{'type':'STRING'},'sigue':{'type':'BOOLEAN'},'avisos':{'type':'ARRAY','items':{'type':'STRING'}}},'required':['tipo','titulo','intro','html','sigue','avisos']}
def pide(a):
    n,b=a; body=json.dumps({'contents':[{'parts':[{'inline_data':{'mime_type':'image/png','data':b}},{'text':P}]}],'generationConfig':{'temperature':0,'thinkingConfig':{'thinkingLevel':'low'},'responseMimeType':'application/json','responseSchema':S}}).encode()
    for i in range(2*len(MODS)):
        MOD=MODS[(n+i)%len(MODS)]
        try:
            r=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{MOD}:generateContent',body,{'Content-Type':'application/json','x-goog-api-key':key})
            d=json.loads(json.load(urllib.request.urlopen(r,timeout=90))['candidates'][0]['content']['parts'][-1]['text']); d['n']=n; d['mod']=MOD; return d
        except Exception as e: err=MOD+' '+str(e)[:90]; time.sleep(3)
    return {'n':n,'error':err}
D=sys.argv[1]
for f in sys.argv[2:]:
    o=f'{D}/{f}.{os.environ.get("SAL","lectura")}.json'; R={x['n']:x for x in json.load(open(o))} if os.path.exists(o) else {}
    d=fitz.open(f'{D}/{f}.pdf'); T=[(i,base64.b64encode(d[i].get_pixmap(dpi=180).tobytes('png')).decode()) for i in range(len(d)) if i not in R]
    with ThreadPoolExecutor(int(os.environ.get("HILOS","4"))) as ex:
        for x in ex.map(pide,T):
            if 'error' in x: print(f,x)
            else: R[x['n']]=x; json.dump([R[k] for k in sorted(R)],open(o,'w'),ensure_ascii=False,indent=1)
    json.dump([R[k] for k in sorted(R)],open(o,'w'),ensure_ascii=False,indent=1); print(f,len(R),'/',len(d),flush=True)
