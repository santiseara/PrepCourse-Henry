import re,sys
for f in sys.argv[1:]:
    o=[]
    for l in open(f+'.txt'):
        l=l.rstrip('\n')
        if re.search('[א-ת]',l): l=' '.join(l.split(' ')[::-1])
        if l.strip(): o.append(l)
    open(f+'_d.txt','w').write('\n'.join(o))
