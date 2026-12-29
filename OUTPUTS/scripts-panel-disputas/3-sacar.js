// Después de 2-impul.js. Devuelve el resumen en renglones cortos; pegarlos tal cual en ~/Panel-Disputas/datos/impul.txt
// S = tiendas · V = cobros por día de venta (d<día>t<tienda>n<cantidad>) · E = casos (<tipo><día del caso>v<día de venta>t<tienda>) · los días se cuentan desde BASE, en hora argentina.
const BASE=Date.UTC(2026,8,1),nd=t=>t?Math.floor((Date.parse(t)-3*36e5-BASE)/864e5):'x',st=[],si=s=>{s=s||'';let i=st.indexOf(s);if(i<0)i=st.push(s)-1;return i};
const V={},E=[];for(const[t,s]of Object.values(__C.pagos)){const k='d'+nd(t)+'t'+si(s);V[k]=(V[k]||0)+1}
const ev=(tipo,p,t,s)=>{const g=__C.pagos[p];E.push(tipo+nd(t)+'v'+(g?nd(g[0]):'x')+'t'+si((g&&g[1])||s))};
for(const[p,[t,s]]of Object.entries(__C.al))ev('a',p,t,s);for(const[p,[t,s]]of Object.entries(__C.dev))ev('r',p,t,s);
const dl=await __api({action:'disputes_list'});const nm=o=>o&&o.store_name;
for(const c of dl.chargebacks)ev('c',c.paymentId,c.createdAt,nm(c.order));for(const c of dl.claims)ev('q',c.paymentId,c.createdAt,nm(c.order));
const cortar=(p,a)=>{const o=[];let l=p;for(const x of a){if(l.length+x.length>880){o.push(l);l=p}l+=' '+x}o.push(l);return o};
window.__O=[...st.map((s,i)=>'S '+i+' '+s),...cortar('V',Object.entries(V).map(([k,n])=>k+'n'+n)),...cortar('E',E),'F '+new Date().toISOString()+' abiertos '+dl.openCount];
({lineas:__O.length,letras:__O.join('').length,vista:__O.slice(0,3)})
