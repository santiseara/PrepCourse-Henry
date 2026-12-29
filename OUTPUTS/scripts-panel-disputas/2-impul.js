// Pegar con javascript_tool en https://impultienda.ar/dashboard/<tienda>/impulpay con la sesión abierta. SOLO LECTURA (activity y disputes_list).
// Guarda en el localStorage de esa pestaña ('panel_disputas') pago → fecha y tienda, para que la próxima corrida traiga sólo lo nuevo.
// La primera vez son ~170 páginas (15 min); después, unas 8 por día sin actualizar. Mirar __P.fin / __P.err; al terminar, pegar 3-sacar.js.
// La sesión se usa dentro de la pestaña: no se imprime ni se guarda. No toca mails ni nombres de compradores.
// OJO: este sitio no deja descargar archivos ni hablar con 127.0.0.1; por eso los datos salen resumidos en texto (3-sacar.js).
const kk=Object.keys(localStorage).find(k=>k.includes('auth-token'));
window.__api=b=>{if(!['activity','disputes_list'].includes(b.action))throw new Error('solo lectura');const tk=JSON.parse(localStorage[kk]).access_token;return fetch('https://sb.impultienda.ar/functions/v1/impulpay-account',{method:'POST',headers:{'content-type':'application/json',authorization:'Bearer '+tk,apikey:tk},body:JSON.stringify(b)}).then(async r=>r.ok?r.json():{err:r.status})};
window.__C=JSON.parse(localStorage.panel_disputas||'{"pagos":{},"al":{},"dev":{},"ult":""}');
window.__P={pags:0,fin:false,err:null,ult:'',nuevos:0};
const corte=__C.ult?new Date(Date.parse(__C.ult)-864e5).toISOString():new Date(Date.now()-71*864e5).toISOString();
(async()=>{let c=null,max='';try{while(__P.pags<700){let j;for(let i=0;i<4;i++){j=await __api(c?{action:'activity',cursor:c}:{action:'activity'});if(j.items)break;await new Promise(r=>setTimeout(r,3000))}
if(!j.items){__P.err=JSON.stringify(j).slice(0,200);break}
for(const x of j.items){if(x.postedAt>max)max=x.postedAt;if(!x.paymentId)continue;
if(x.type==='payment_gross'){if(!__C.pagos[x.paymentId])__P.nuevos++;__C.pagos[x.paymentId]=[x.postedAt,x.storeName||'']}
if(x.type==='dispute_alert_fee')__C.al[x.paymentId]=__C.al[x.paymentId]||[x.postedAt,x.storeName||''];
if(x.type==='payment_refund')__C.dev[x.paymentId]=__C.dev[x.paymentId]||[x.postedAt,x.storeName||'']}
__P.pags++;c=j.cursor;__P.ult=j.items.length?j.items.at(-1).postedAt:__P.ult;if(!c||!j.items.length||__P.ult<corte)break}}catch(e){__P.err=String(e)}
if(!__P.err){__C.ult=max;localStorage.panel_disputas=JSON.stringify(__C)}__P.fin=true})();
'arrancó, corta en '+corte
