# Bloque «HTML personalizado» del checkout de retrato-del-amor: cabecera propia para cada pospago (oculta el banner del front sólo ahí).
import json,re
exec(open('web.py').read().split('CSS=r')[0])
B='https://cdn.impultienda.ar/members-public/62427f56-bce1-4642-a7fa-234b660ca1dd/members/'
IMG=['5bc49e1a-dabe-4a6e-9ccb-24ef3de90385','6b74ed7b-5b84-46e6-9278-92610afaacef','ec152641-f0f1-4581-9e0f-e5c2f26e8edd','94e4436a-a103-4af8-b151-9cbbc4633042']
K=['Tu asistente','Tu ritual','Tu guía','Tu ritual']
P={}
for n,u in enumerate(D['ups']):
    pid=re.search(r'p=(.*)',u['url']).group(1)
    P[pid]=dict(k=K[n],t=u['t'],i=u['intro'],b=u['ben'][:4],img=B+IMG[n]+'.webp',p=u['p'],c=u['c'])
html='''<div id="ra-up" style="display:none"></div>
<style>
#ra-up{max-width:640px;margin:0 auto;font-family:system-ui,-apple-system,Roboto,sans-serif;color:#2a1a1d}
#ra-up .c{background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 6px 24px rgba(90,18,41,.12);border:1px solid #ecdcd5}
#ra-up img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;margin:0}
#ra-up .in{padding:16px 18px 18px}
#ra-up .k{font:800 11px/1 system-ui;letter-spacing:.14em;text-transform:uppercase;color:#9b2c4a;margin:0 0 8px}
#ra-up h2{font:700 23px/1.15 Georgia,"Times New Roman",serif;color:#5a1229;margin:0 0 8px}
#ra-up .i{font-size:15px;line-height:1.5;color:#4a3539;margin:0 0 12px}
#ra-up ul{list-style:none;padding:0;margin:0 0 14px}
#ra-up li{position:relative;padding:0 0 0 26px;margin:0 0 8px;font-size:14.5px;line-height:1.45}
#ra-up li:before{content:"\\2713";position:absolute;left:0;top:1px;width:18px;height:18px;border-radius:50%;background:#2c8a57;color:#fff;font-size:11px;font-weight:800;display:flex;align-items:center;justify-content:center}
#ra-up .p{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;background:#f9eef1;border-radius:12px;padding:11px 14px}
#ra-up .p s{color:#a89195;font-size:15px}#ra-up .p b{font-size:24px;color:#5a1229}#ra-up .p small{color:#7b6569;font-size:13px;flex-basis:100%}
@media(max-width:560px){#ra-up .c{border-radius:14px}#ra-up img{aspect-ratio:2/1}#ra-up .in{padding:12px 14px 14px}#ra-up h2{font-size:20px;margin:0 0 10px}#ra-up .i,#ra-up li:nth-child(4){display:none}#ra-up li{font-size:13.5px;margin:0 0 6px}#ra-up ul{margin:0 0 10px}#ra-up .p{padding:8px 12px}#ra-up .p b{font-size:21px}}
</style>
<script>
(function(){
var P=@@P@@;
var id=new URLSearchParams(location.search).get('p'),u=P[id];if(!u)return;
var s=document.createElement('style');s.textContent='img[src*="retrato-del-amor-y-las-est"]{display:none!important}';document.head.appendChild(s);
function put(){var e=document.getElementById('ra-up');if(!e)return false;
 e.innerHTML='<div class="c"><img src="'+u.img+'" alt=""><div class="in"><p class="k">'+u.k+'</p><h2>'+u.t+'</h2><p class="i">'+u.i+'</p><ul>'+u.b.map(function(x){return '<li>'+x+'</li>'}).join('')+'</ul><div class="p"><s>$'+u.c+'</s><b>$'+u.p+'</b><small>Un solo pago. Lo recibís en tu mail apenas pagás.</small></div></div></div>';
 e.style.display='block';return true}
if(!put()){var n=0,t=setInterval(function(){if(put()||++n>50)clearInterval(t)},100)}
})();
</script>'''.replace('@@P@@',json.dumps(P,ensure_ascii=False))
assert '{{' not in html
open('checkout-ups.html','w').write(html);print(len(html))
