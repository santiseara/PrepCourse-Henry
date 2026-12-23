import json
from guion import G
C=[[0,14],[14,28],[28,39],[39,53],[53,len(G)]]
json.dump({f"b{i}":"\n\n".join(t for *_,t in G[a:b]) for i,(a,b) in enumerate(C)},open("bloques.json","w"),ensure_ascii=False)
for i,(a,b) in enumerate(C): print(i,sum(len(t.split()) for *_,t in G[a:b]))
