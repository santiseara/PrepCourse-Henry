import sys,re,subprocess,html,concurrent.futures as cf
def g(u):
    b=subprocess.run(['curl','-sL','-m','20','-A','Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Version/17.0 Mobile/15E148 Safari/604.1',u],capture_output=True).stdout.decode('utf8','ignore')
    p=re.findall(r'(?:US\$|€|\$|£)\s?\d[\d.,]*|\d[\d.,\s]*\s?(?:€|Ft|HUF|USD)',html.unescape(b)); c=set(re.findall(r'https?://[^"\'\s<>\\]*(?:checkout|pay\.|hotmart|whop|cakto|stripe)[^"\'\s<>\\]*',b))
    return f"## {u} {len(b)} {sorted(set(x.strip() for x in p))[:14]} {list(c)[:3]}"
with cf.ThreadPoolExecutor(8) as e:
    for r in e.map(g,sys.argv[1:]): print(r)
