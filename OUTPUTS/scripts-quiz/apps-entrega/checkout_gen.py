# checkout_gen.py <tienda> -> ../checkouts/<tienda>.html : bloque «HTML personalizado» con cabecera propia por pospago
import json,re,sys,os
B=os.path.expanduser('~/Desktop/apps-entrega/')
P=json.load(open(B+'packs/'+sys.argv[1]+'.json')); L=P['L']
def corto(t):
    t=re.sub(r'\s+',' ',t).strip(); out=''
    for s in re.split(r'(?<=[.!?])\s+|(?<=。)',t):
        if len(out)+len(s)>230 and out: break
        out+=(' ' if out else '')+s
    return out[:260]
U={}
for u in P['ups']:
    pid=u['url'].split('p=')[1]; U[pid]=dict(t=u['t'],i=corto(u['intro']),img=u['img'],p=u['p'],c=u['c'])
css=open(os.path.dirname(os.path.abspath(__file__))+'/checkout_css.txt').read().replace('\\\\2713','\\2713')
if P.get('theme')=='em':
    for a,b in {'#9b2c4a':'#1f6f8b','#5a1229':'#0f2f44','#f9eef1':'#eaf3f7','#ecdcd5':'#d6e3ea','rgba(90,18,41':'rgba(15,47,68'}.items(): css=css.replace(a,b)
if P.get('theme')=='vp':
    for a,b in {'#9b2c4a':'#9a6417','#5a1229':'#3d2a12','#f9eef1':'#f7eedd','#ecdcd5':'#e9dcc4','rgba(90,18,41':'rgba(61,42,18'}.items(): css=css.replace(a,b)
if P['lang']=='he': css=css.replace('</style>','#ra-up{direction:rtl;font-family:Heebo,system-ui,Arial,sans-serif}#ra-up .k{letter-spacing:0}#ra-up h2{font-family:Heebo,system-ui,Arial,sans-serif}</style>')
if P['lang']=='ar': css=css.replace('</style>','#ra-up{direction:rtl;font-family:Tajawal,system-ui,Arial,sans-serif}#ra-up .k{letter-spacing:0}#ra-up h2{font-family:Tajawal,system-ui,Arial,sans-serif;line-height:1.35}</style>')
html=('<div id="ra-up" style="display:none"></div>\n'+css+'''
<script>
(function(){
var P=@@P@@,K=@@K@@,O=@@O@@,LOC=@@LOC@@,CUR=@@CUR@@;
var id=new URLSearchParams(location.search).get('p'),u=P[id];if(!u)return;
function m(n){try{return new Intl.NumberFormat(LOC,{style:'currency',currency:CUR,minimumFractionDigits:n%1?2:0,maximumFractionDigits:n%1?2:0}).format(n)}catch(e){return n+' '+CUR}}
var s=document.createElement('style');s.textContent='img.block-image{display:none!important}';document.head.appendChild(s);
function put(){var e=document.getElementById('ra-up');if(!e)return false;
 e.innerHTML='<div class="c"><img src="'+u.img+'" alt=""><div class="in"><p class="k">'+K+'</p><h2>'+u.t+'</h2><p class="i">'+u.i+'</p><div class="p">'+(u.c?'<s>'+m(u.c)+'</s>':'')+'<b>'+m(u.p)+'</b><small>'+O+'</small></div></div></div>';
 e.style.display='block';return true}
if(!put()){var n=0,t=setInterval(function(){if(put()||++n>50)clearInterval(t)},100)}
})();
</script>''').replace('@@P@@',json.dumps(U,ensure_ascii=False)).replace('@@K@@',json.dumps(L['extras_title'],ensure_ascii=False)).replace('@@O@@',json.dumps(L['one_payment'],ensure_ascii=False)).replace('@@LOC@@',json.dumps(P['loc'])).replace('@@CUR@@',json.dumps(P['cur']))
if P['lang']=='ko': html=html.replace('</style>','#ra-up *{word-break:keep-all;letter-spacing:0!important}</style>',1)
if P['lang']=='el': html=html.replace('<div id="ra-up"','<div id="ra-up" lang="el"',1)   # mayúsculas griegas sin tilde
assert '{{' not in html
os.makedirs(B+'checkouts',exist_ok=True); open(B+'checkouts/'+sys.argv[1]+'.html','w').write(html); print(sys.argv[1],len(html),len(U))
