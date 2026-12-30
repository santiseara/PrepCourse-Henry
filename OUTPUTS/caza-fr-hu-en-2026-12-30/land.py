import sys,re,subprocess,html,concurrent.futures as cf
UA="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
def g(u):
    r=subprocess.run(['curl','-sL','-m','20','-A',UA,'-H','Accept-Language: es-AR,es,pt-BR;q=0.8','-w','\n@@%{url_effective} %{http_code}',u],capture_output=True).stdout.decode('utf8','ignore')
    b,_,e=r.rpartition('\n@@')
    ch=set(re.findall(r'https?://[^"\'\s<>\\]*(?:checkout|pay\.|/buy|hotmart|kiwify|stripe|whop|cakto|kirvano|perfectpay|ticto|digistore|sellpage)[^"\'\s<>\\]*',b))
    t=re.sub(r'(?s)<(script|style|svg)[^>]*>.*?</\1>',' ',b); t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
    pr=re.findall(r'.{0,25}(?:R\$|ARS|€|US\$|\$ ?\d|&euro;).{0,15}',t)[:8]
    return f"#### {u}\n-> {e} len {len(b)}\nTXT {t[:900]}\nPRECIO {pr}\nCHK {list(ch)[:4]}\n"
with cf.ThreadPoolExecutor(8) as ex:
    for r in ex.map(g,sys.argv[1:]): print(r)
