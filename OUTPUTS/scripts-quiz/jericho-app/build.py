import json,sys,re,os,glob
sys.path[:0]=['prod','app2']
from contenido import QUIZ,LAPS
from guias import G,EXO,EXOW,SHOP,FAQ
from dias import DIAS
R=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-quiz/apps-entrega/')
css=open(R+'app.css').read()+open(R+'ra.css').read()
for a,b in {'#9b2c4a':'#A4532F','#5a1229':'#33402a','#f3e1e5':'#F3E6D3','#faf4ee':'#FBF7F0','250,244,238':'251,247,240','#7a1f39':'#4b5a37','#4a0d20':'#232c1a','#ecdcd5':'#E7DAC3','#efe2db':'#ECE1CC','#e3cfd5':'#DFCDAF','#c9a8b1':'#C9B48C','#2a1a1d':'#2A2418','#a56a0a':'#8a6413','#f0c987':'#EBC57A','#8a7478':'#6b6250','#7b6569':'#6b6250','90,18,41':'51,64,42'}.items(): css=css.replace(a,b)
css+=open('app2/extra.css').read()
urls=json.load(open('app2/urls.json')) if os.path.exists('app2/urls.json') and 'local' not in sys.argv else {}
loc=lambda n,e:urls.get(f'{n}.{e}') or f'media/{n}.{e}'
imgs=sorted(os.path.basename(f)[:-5] for f in glob.glob('app2/media/*.webp'))
VID={'v5-ritual':('The ritual, in order','ritual','1:48','kit'),'v4-gesture':('The seven-second gesture','','1:10','drop'),'v1-basin':('The basin, John 13','','0:50','supper'),'v2-jericho':('Why Jericho','','1:37','trumpets'),'v3-refuge':('The six cities of refuge','','2:32','olive'),'v6-laps':('The seven laps','','1:23','wall'),'v7-look':('What to look for, lap by lap','','0:58','lens'),'v9-week3':('When you see nothing yet','','0:15','ruins'),'v8-slide':('The slide back','','0:58','stone')}
ST='https://the-jericho-protocol.impultienda.ar/checkout?p=';CI=open('app/img.txt').read().strip()
UPS=[('Walter at Your Side','A digital companion (AI) to write to during the 49 days','59.90','c68e43c5-0ba8-4e9e-8e1c-62114d534688',['The text that turns it on in ChatGPT or Gemini, in three minutes','35 questions ready to copy','A weekly check-in page','It is an AI, not a person and not a doctor']),
('Steady Steps','28 days by the kitchen counter for balance and strong feet','39.90','683f1d72-506d-4521-95ef-c48b3e8d05fe',['14 simple exercises, holding on to something firm','Four a day, and two easy days a week','A balance check for days 1, 14 and 28','Eight changes for a steadier home']),
('Soft Heels','21 days for dry, rough or lightly cracked heels','20.90','230041e5-9dee-4f8c-a1a2-c7ccd0934ce0',['Three stages: soften, smooth, keep','Four simple recipes','How to fit it in with your laps','When a crack needs to be seen']),
('Quiet Legs','30 evenings for tired legs and night cramps','59.90','225b357f-2f27-4a53-8e30-cbecfeb10bd3',['Ten quiet minutes before bed','A bedside page for when a cramp hits','Small daytime habits','A diary for your doctor'])]
D=dict(img={n:loc(n,'webp') for n in imgs},vid={k:dict(t=a,d=d,p=p,u=loc(k,'mp4')) for k,(a,_,d,p) in VID.items()},libs=G,dias=DIAS,laps=LAPS,quiz=QUIZ,exo=EXO,exow=EXOW,shop=SHOP,faq=FAQ,ups=[dict(t=a,s=b,p=c,u=ST+i,img=f'{CI}/{i}-mockup.jpg',b=l) for a,b,c,i,l in UPS])
used=set(re.findall(r'"img": "(\w+)"',json.dumps(G)));assert used<=set(imgs)|{'walter'},used-set(imgs)
for v in re.findall(r'data-v=\\?"([\w-]+)',json.dumps(G)): assert v in VID,v
libs={g['key']:len(g['items']) for g in G}
js=open('app2/app.js').read()
for k,i in re.findall(r'#/i/(\w+)/(\d+)',json.dumps(G)+js): assert int(i)<libs[k],(k,i)
for k in re.findall(r'#/l/(\w+)',json.dumps(G)+js): assert k in libs,k
dj=json.dumps(D,ensure_ascii=False).replace('</','<\\/')
h=('<!-- The Jericho Protocol: app de entrega -->\n<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex">'
 '<style>'+css+'</style><div id="ra-app"></div><div id="ra-pr"></div><script>window.RA_D='+dj+';</script><script>'+js+'</script>')
assert '{{' not in h and '}}' not in dj or '{{' not in h
o='app2/local.html' if 'local' in sys.argv else 'app2/app.html'
open(o,'w').write(('<!doctype html><meta charset=utf8>' if 'local' in sys.argv else '')+h);print(o,len(h.encode()),len(imgs),'fotos')
