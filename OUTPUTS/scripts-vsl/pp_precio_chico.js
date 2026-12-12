// Pospagos: precio chiquito abajo de todo, botón de compra grande (pedido de Santiago, 12/12/2026).
// Se aplica sobre el HTML de una página UP/DS del molde #emp. Es idempotente.
function precioChico(h){
  if (h.indexOf('/*precio-chico*/') >= 0) return h;
  var css = '\n/*precio-chico*/\n' +
   '#emp .cta .yes{font-size:22px!important;padding:24px 14px!important;border-radius:18px!important;line-height:1.2;animation:emp-pulse 1.6s ease-in-out infinite}\n' +
   '@keyframes emp-pulse{50%{transform:scale(1.035)}}\n' +
   '#emp .px.low{margin:16px 0 0!important;opacity:.7;line-height:1.3}\n' +
   '#emp .px.low s{font-size:10.5px!important;margin-right:5px!important}\n' +
   '#emp .px.low b{font-size:11.5px!important;font-weight:600!important;color:var(--mut)!important}\n' +
   '@media (prefers-reduced-motion:reduce){#emp .cta .yes{animation:none}}\n';
  var i = h.indexOf('</style>'); if (i < 0) throw 'sin </style>';
  h = h.slice(0, i) + css + h.slice(i);
  var m = h.match(/\n?[ \t]*<div class="px">[\s\S]*?<\/div>/); if (!m) throw 'sin .px';
  h = h.replace(m[0], '');
  var px = m[0].replace(/^\n?[ \t]*/, '').replace('class="px"', 'class="px low"');
  var s = h.match(/<p class="safe">[\s\S]*?<\/p>/); if (!s) throw 'sin .safe';
  h = h.replace(s[0], s[0] + '\n  ' + px);
  h = h.replace(/(<button class="yes"[^>]*>[^<]*?)\s+(?:por|pour|for)\s+\{price\}/, '$1');
  if (/class="yes"[^>]*>[^<]*\{price\}/.test(h)) throw 'precio sigue en el botón';
  return h;
}
if (typeof module !== 'undefined') module.exports = precioChico;
