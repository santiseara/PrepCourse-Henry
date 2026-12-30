import re
s=open('chk.py').read()
s=re.sub(r'expression=".*"\)\[',r'''expression="location.href+' || '+document.body.innerText.replace(/\\\\s+/g,' ').slice(0,700)")[''',s)
open('chk2.py','w').write(s)
