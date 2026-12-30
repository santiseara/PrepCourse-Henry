import subprocess,re,os,sys
S=set(open('mostrados.txt').read().split()) if os.path.exists('mostrados.txt') else set()
bad='hu\.[a-z]*shop|clinique|immobilier|drama|novel|short|amazon|skool|edu\\.|\\.gov|temu|shein|reel|play\\.|estrategia|clinic|yeda'
for l in subprocess.run(['python3','agr.py',sys.argv[1]],capture_output=True,text=True).stdout.split('\n'):
    p=l.split(' ')
    if len(p)<3: print(l);continue
    if p[1] in S or re.search(bad,p[1]): continue
    S.add(p[1]); print(l[:230])
open('mostrados.txt','w').write('\n'.join(S))
