import json,sys
imgs={k:v['src'] for k,v in json.load(open('imgs.json')).items()}
t=open('quiz_template.html').read()
assert t.count('__IMGS__')==1
out=t.replace('__IMGS__',json.dumps(imgs,separators=(',',':')))
open('quiz.html','w').write(out)
print('KB',round(len(out.encode())/1024))
