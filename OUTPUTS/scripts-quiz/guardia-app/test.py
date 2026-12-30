# test.py <tienda>... : prueba funcional sin ventana (Chrome headless). Imprime fallas.
import sys,subprocess,os,re,html
from prev import wrap
from concurrent.futures import ThreadPoolExecutor
TMP=os.environ.get('TMPD','/tmp')
JS=r'''
window.onerror=function(m,u,l){window.__e=(window.__e||[]).concat(m+' @'+l)};
setTimeout(function(){var o={};try{var D=G.D;o={err:window.__e||[]};var A=document.getElementById('g');
function go(h){window.__h=h;window.dispatchEvent(new Event('hashchange'));return A.innerHTML}
o.n=[D.cards.length,D.drugs.length,D.scores.length,D.sheets.length,D.nosend.length,D.inf.length];
var bad=[];function ck(h){var x=go(h);if(/undefined|\[object|NaN/.test(x))bad.push(h);if(h!='#/'&&x==window.__x)bad.push('igual '+h);window.__x=x;if(A.scrollWidth>A.clientWidth+1)bad.push('ancho '+h)}
['#/','#/p/all','#/p/v1','#/p/v4','#/p/neuro','#/t','#/d','#/e','#/h','#/n','#/i','#/s','#/m'].forEach(ck);
D.cards.forEach(function(c){ck('#/c/'+c.id)});D.drugs.forEach(function(c){ck('#/d/'+c.id)});D.scores.forEach(function(c){ck('#/e/'+c.id)});D.sheets.forEach(function(c){ck('#/h/'+c.id)});D.nosend.forEach(function(c){ck('#/n/'+c.id)});
D.inf.forEach(function(c){ck('#/i/'+c.id);var t=(A.querySelector('.pu strong')||{textContent:'-'}).textContent;if(!/\d/.test(t))bad.push('calc '+c.id);var ds=[].map.call(A.querySelectorAll('#co td:first-child'),function(e){return e.textContent});if(ds.length<3||ds.some(function(x,i){return ds.indexOf(x)!=i}))bad.push('dosis repetida '+c.id)});
o.bad=bad;
go('#/');var q=document.getElementById('q'),mal=[];
D.cards.forEach(function(c){q.value=c.t;q.dispatchEvent(new Event('input',{bubbles:true}));var f=A.querySelector('#r a.li');if(!f||[].slice.call(A.querySelectorAll('#r a.li'),0,4).every(function(a){return a.getAttribute('href')!='#/c/'+c.id}))mal.push(c.id)});o.busca=mal;
go('#/c/047');A.querySelector('[data-a=step]').click();o.hora=(A.querySelector('.sp time')||{}).textContent;A.querySelector('[data-a=fav]').click();go('#/s');o.fav=A.querySelectorAll('a.li').length;
go('#/e/s01');for(var i=0;i<3;i++){A.querySelectorAll('.q')[i].querySelector('button').click()}o.score=A.querySelector('.rs').innerText.replace(/\n/g,' ').slice(0,80);
go('#/i/i01');o.nora=A.querySelector('.pu strong').textContent;
G.fill(G.pdf(1));var P=document.getElementById('gp');P.style.cssText='display:block';var zs=[],cut=[];P.querySelectorAll('.pp').forEach(function(p,i){var c=p.querySelector(':scope>.cd');if(!c)return;zs.push(+(c.style.zoom||1));if(c.getBoundingClientRect().height>p.clientHeight-25)cut.push(i)});o.zoomMin=Math.min.apply(null,zs);o.achicadas=zs.filter(function(z){return z<.85}).length;o.cortadas=cut;o.pags=P.querySelectorAll('.pp').length;
}catch(e){o.exc=String(e)+(e.stack||'').slice(0,300)}
document.body.innerHTML='<pre id=R>@@'+JSON.stringify(o).replace(/</g,'&lt;')+'@@</pre>'},1500);
'''
def run(s):
    import shutil; f=f'{TMP}/t-{s}.html'; shutil.rmtree(f+'.prof',ignore_errors=True); open(f,'w',encoding='utf8').write(wrap(s,JS).replace("(location.hash||'#/')","(window.__h||location.hash||'#/')"))
    r=subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--user-data-dir='+f+'.prof','--window-size=500,900','--virtual-time-budget=12000','--dump-dom','file://'+f],capture_output=True,text=True,timeout=100).stdout
    os.remove(f); m=re.findall(r'<pre id="?R"?>@@(.*)@@</pre>',r,re.S); return s,html.unescape(m[-1]) if m else 'SIN RESULTADO '+r[-300:]
if __name__=='__main__':
    with ThreadPoolExecutor(3) as ex:
        for s,r in ex.map(run,sys.argv[1:]): print(s,r)
