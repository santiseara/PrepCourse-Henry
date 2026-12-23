S=/private/tmp/claude-501/s/257661197595/scratchpad/qt; C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"; T=~/Desktop/code-de-naissance-fr/.taller/pdf
for n in "$@"; do python3 - "$T/$n.html" "$S/m.html" <<'E'
import sys
s=open(sys.argv[1]).read().replace('</body>','''<script>document.fonts.ready.then(()=>{const L=[];document.querySelectorAll('.pg').forEach((p,i)=>{if(p.classList.contains('tapa'))return;const f=p.querySelector('.fo').getBoundingClientRect().top;let m=0;[...p.children].forEach(c=>{if(!c.classList.contains('fo'))m=Math.max(m,c.getBoundingClientRect().bottom)});if(m>f-4)L.push('p'+(i+1)+': '+Math.round(m-f))});document.title='SOLAPA['+L.join(' ')+']'})</script></body>''')
open(sys.argv[2],'w').write(s)
E
echo "$n: $("$C" --headless=new --disable-gpu --user-data-dir=$S/prof --virtual-time-budget=9000 --dump-dom file://$S/m.html 2>/dev/null | grep -o '<title>[^<]*')"; done
