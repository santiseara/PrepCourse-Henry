# checkout.py L -> out/ck-L.html : bloque «HTML personalizado» de «Arriba del checkout», cabecera propia por pospago
import json,sys,os
L=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));os.chdir(H)
D=json.load(open(f'txt/{L}.json'));t=json.load(open('tiendas.json'))[L];U=D['ui']
P={i:dict(t=u['t'],i=u['intro'],b=u['ben'],img=f'https://cdn.impultienda.ar/ebook-images/{t["cdn"]}/{i}-mockup-{k}.webp',p=p) for u,(i,k),p in zip(D['ups'],t['ups'],(59.9,39.9,20.9,59.9))}
css=open('../apps-entrega/checkout_css.txt').read().replace('\\\\2713','\\2713')
for a,b in {'#9b2c4a':'#8a5608','#5a1229':'#2b0f4d','#f9eef1':'#f6ecd8','#ecdcd5':'#e8d9bd','rgba(90,18,41':'rgba(43,15,77'}.items(): css=css.replace(a,b)
if L=='he': css=css.replace('</style>','#ra-up{direction:rtl;font-family:"Noto Sans Hebrew",Heebo,system-ui,Arial,sans-serif}#ra-up .k{letter-spacing:0}#ra-up h2{font-family:"Frank Ruhl Libre",Heebo,Arial,sans-serif}#ra-up li{padding:0 26px 0 0}#ra-up li:before{left:auto;right:0}</style>')
J=lambda x:json.dumps(x,ensure_ascii=False).replace('</','<\\/')
h='<div id="ra-up" style="display:none"></div>\n'+css+'''
<script>
(function(){
var P='''+J(P)+''',K='''+J(U['u_k'])+''',O='''+J(U['u_uno'])+''',LOC='''+J(t['loc'])+''';
var u=P[new URLSearchParams(location.search).get('p')];if(!u)return;
function m(n){try{return new Intl.NumberFormat(LOC,{style:'currency',currency:'USD',minimumFractionDigits:2}).format(n)}catch(e){return 'US$ '+n}}
var s=document.createElement('style');s.textContent='img.block-image{display:none!important}';document.head.appendChild(s);
function put(){var e=document.getElementById('ra-up');if(!e)return false;
e.innerHTML='<div class="c"><img src="'+u.img+'" alt=""><div class="in"><p class="k">'+K+'</p><h2>'+u.t+'</h2><p class="i">'+u.i+'</p><ul>'+u.b.map(function(x){return '<li>'+x+'</li>'}).join('')+'</ul><div class="p"><b>'+m(u.p)+'</b><small>'+O+'</small></div></div></div>';
e.style.display='block';return true}
if(!put()){var n=0,t=setInterval(function(){if(put()||++n>50)clearInterval(t)},100)}
})();
</script>'''
assert '{{' not in h;open(f'out/ck-{L}.html','w').write(h);print(L,len(h))
