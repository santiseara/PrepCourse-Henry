import json,base64,sys
d=json.load(open(sys.argv[1]))
for k,v in d.items(): open(f'{sys.argv[2]}/{k}.wav','wb').write(base64.b64decode(v.split(',',1)[1]))
print(len(d),sorted(d))
