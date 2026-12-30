import build,sys
o=build.J
def J(p):
    try: return o(p)
    except FileNotFoundError: return []
build.J=J
for s in sys.argv[1:]:
    t=o('tiendas.json')[s];h=build.html(build.data(t['lang'],s,t['loc'],t['title'],t['ups'],pdf=t.get('pdf')));open('out/'+s+'.html','w').write(h);print(s,len(h.encode()))
