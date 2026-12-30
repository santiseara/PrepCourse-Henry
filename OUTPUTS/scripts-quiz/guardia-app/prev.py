# prev.py: vista previa local. prev.py <tienda> <salida.png> <hash> [ancho] [alto] [js]
import sys,subprocess,os,time
B=os.path.dirname(os.path.abspath(__file__))+'/'
def wrap(s,js=''): return '<!doctype html><html><head><meta charset="utf-8"></head><body>'+open(B+'out/'+s+'.html',encoding='utf8').read()+('<script>'+js+'</script>' if js else '')+'</body></html>'
if __name__=='__main__':
    s,out,h=sys.argv[1:4]; w=sys.argv[4] if len(sys.argv)>4 else '390'; a=sys.argv[5] if len(sys.argv)>5 else '1600'; js=sys.argv[6] if len(sys.argv)>6 else ''
    p=out+'.html'; open(p,'w',encoding='utf8').write('<!doctype html><html><head><meta charset="utf-8"></head><body style="margin:0"><iframe style="border:0;width:%spx;height:%spx" src="%s"></iframe></body></html>'%(w,a,os.path.basename(p)+'.in.html'+h)); open(p+'.in.html','w',encoding='utf8').write(wrap(s,js))
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--user-data-dir='+os.path.dirname(out)+'/prof'+os.path.basename(out),'--window-size=%s,%s'%(max(500,int(w)),a),'--virtual-time-budget=6000','--screenshot='+out,'file://'+p],stderr=subprocess.DEVNULL,timeout=60)
