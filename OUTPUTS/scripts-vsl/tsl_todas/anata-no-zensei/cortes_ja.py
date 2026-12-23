# -*- coding: utf-8 -*-
# cortes_ja.py <html...>: parte títulos, bajadas y botones japoneses por frase (BudouX) para que no se corten a mitad de palabra. Idempotente.
import re,sys,budoux
P=budoux.load_default_japanese_parser(); ZW='\u200b'
def t(x): return x if not re.search('[ぁ-んァ-ヶ一-龠]',x) or ZW in x else re.match(r'\s*',x).group()+ZW.join(P.parse(x.strip()))+re.search(r'\s*$',x).group()
def el(m): return m.group(1)+''.join(p if p.startswith('<') else t(p) for p in re.split(r'(<[^>]+>)',m.group(3)))+m.group(4)
CSS='<style>h1,h2,h3,button,.btn,p{word-break:keep-all;overflow-wrap:anywhere}h1,h2,h3{text-wrap:balance}</style>'
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read(); q=re.split(r'(<script.*?</script>|<style.*?</style>)',s,flags=re.S)
    q=[x if x.startswith(('<script','<style')) else re.sub(r'(<(h1|h2|h3|button|p)\b[^>]*>)(.*?)(</\2>)',el,x,flags=re.S) for x in q]
    s=''.join(q); s=s if CSS in s else s+'\n'+CSS; open(f,'w',encoding='utf-8').write(s); print(f,s.count(ZW))
