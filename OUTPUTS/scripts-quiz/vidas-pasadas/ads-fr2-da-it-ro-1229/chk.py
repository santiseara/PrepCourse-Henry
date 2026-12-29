import sys,json,re,difflib,unicodedata,os
from faster_whisper import WhisperModel
from guiones import G,VOZ
n=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower().replace('ø','o').replace('æ','ae')).encode('ascii','ignore').decode())
if __name__=="__main__":
  m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
  for k in sys.argv[1:]:
      L,b=k.split('_'); us=VOZ[b][1]; t=' '.join(G[L][u] for u in us)
      s,_=m.transcribe(f'voz/web/{k}.wav',language=L.lower(),word_timestamps=True,condition_on_previous_text=False)
      w=[(x.start,x.end,x.word.strip()) for q in s for x in q.words]; json.dump(w,open(f'voz/t/{k}.json','w'))
      a=[n(x) for x in t.split()]; c=[n(x[2]) for x in w]; sm=difflib.SequenceMatcher(None,a,c,autojunk=False)
      print(k,f'{w[-1][1]:.1f}s ratio {sm.ratio():.2f}',[(' '.join(t.split()[i:j]),' '.join(x[2] for x in w[p:q])) for o,i,j,p,q in sm.get_opcodes() if o!='equal'][:25])
