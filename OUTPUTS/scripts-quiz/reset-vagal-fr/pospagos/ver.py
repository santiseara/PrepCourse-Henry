import sys,os,time
sys.path.insert(0,'app')
from cdp import C
from PIL import Image
c=C(9933);ims=[]
for k in ['UP1','UP2','UP3','UP4','DS1','DS2','DS3','DS4']:
    h=open(f'../pospagos/{k}.html').read().replace('{price}','US$59,90').replace('{compare}','US$59,90').replace('{product-title}','Produit').replace('{product-image}','')
    open('pospagos/v.html','w').write('<!doctype html><meta charset=utf8><meta name=viewport content="width=device-width">'+h);c.go('file://'+os.path.abspath('pospagos/v.html'),4 if k[0]=='U' else 1.5)
    H=c.js('document.documentElement.scrollHeight');print(k,H,'desborde',c.js('document.documentElement.scrollWidth>innerWidth'),'acepta',c.js("document.querySelectorAll('[data-pp-accept]').length"),'rechaza',c.js("document.querySelectorAll('[data-pp-decline]').length"))
    for y in ((0,800,1600,2400) if k[0]=='U' else (0,)):
        if k[0]=='U' and k not in('UP1','UP4') and y: break
        c.js(f'scrollTo(0,{y})');time.sleep(.7);c.shot('pospagos/t.jpg');ims.append(Image.open('pospagos/t.jpg').convert('RGB').resize((250,541)))
print(c.err);c.end();W=Image.new('RGB',(254*len(ims),541));[W.paste(m,(254*i,0)) for i,m in enumerate(ims)];W.save('pospagos/v.jpg')
