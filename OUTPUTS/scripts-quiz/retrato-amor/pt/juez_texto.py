# Juez nativo PT-PT (Gemini, solo texto): python3 juez_texto.py textos_pt.txt
import json,os,re,sys,urllib.request
for l in open(os.path.expanduser('~/.config/herrero/gemini.env')):
    m=re.match(r'(?:export\s+)?(\w*KEY\w*)=["\']?([^"\'\s]+)',l.strip())
    if m: KEY=m.group(2)
src=sys.argv[1]; txt=open(src).read()
q="""És um revisor e copywriter de anúncios do Facebook, português de Portugal (Lisboa), muito exigente. Os textos abaixo são de um quiz interativo para telemóvel: uma taróloga portuguesa, Marta (mais de 60 anos, calorosa), fala com uma mulher tratando-a por «tu» e chama-lhe «minha querida». Os textos aparecem em botões e ecrãs pequenos, por isso o comprimento deve manter-se parecido. Alguns fragmentos são código JavaScript: avalia apenas o texto em português dentro das aspas; [preço] é um valor que se insere automaticamente. As chaves repetidas (ex.: 'Tenho alguém') têm de ser idênticas às opções dos botões.
Aponta APENAS o que soar a tradução (calco do castelhano), a português do Brasil (você, gerúndio brasileiro, vocabulário ou colocação pronominal brasileira), agramatical ou pouco natural para uma portuguesa nativa. Não mudes o conteúdo nem o estilo sem necessidade; não proponhas mudanças só de gosto pessoal. Devolve JSON: lista de objetos {"id": número entre [ ], "fragmento": citação exata, "correcao": texto novo, "porque": curto, "gravidade": "alta"|"media"|"baixa"}.\n\n"""+txt
body={"contents":[{"parts":[{"text":q}]}],"generationConfig":{"responseMimeType":"application/json"}}
for model in ("gemini-3.8-flash","gemini-3.7-flash","gemini-3.5-flash","gemini-pro-latest")*2:
    try:
        r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",data=json.dumps(body).encode(),headers={"Content-Type":"application/json","x-goog-api-key":KEY})
        d=json.load(urllib.request.urlopen(r,timeout=280)); print(model)
        for x in json.loads(d["candidates"][0]["content"]["parts"][0]["text"]): print(f"- [{x.get('id')}] ({x.get('gravidade')})",x['fragmento'],'=>',x['correcao'],'|',x['porque'])
        break
    except Exception as e: print(model,'falló',str(e)[:120])
