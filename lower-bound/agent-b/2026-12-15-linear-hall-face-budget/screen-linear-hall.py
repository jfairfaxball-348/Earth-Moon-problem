"""Safe packet-driven screen; no inference from a missing or invalid packet.

  python screen-linear-hall.py linear-latin-103.json octahedral-55.json
"""
from itertools import combinations
import json,sys

def screen(D):
 n=D['n'];A=D.get('anchors',[]);W=D.get('local',[])
 if not A or len(A)!=len(W):return 'NOT APPLICABLE: no module map'
 Q=set(sum(A,[]));I=sum(W,[])
 if (sorted(I+sorted(Q))!=list(range(n)) or
     any(len(set(row))!=3 for row in A) or any(len(row)!=7 for row in W)):
  return 'NOT APPLICABLE: invalid module map'
 if any(len(set(a)&set(b))>1 for a,b in combinations(A,2)):
  return 'NOT APPLICABLE: nonlinear overlap'
 key=lambda a,b:tuple(sorted((a,b)))
 L=set();owner={}
 for a,w in zip(A,W):
  L|={key(u,v)for u,v in combinations(a+w,2)}-{key(u,v)for u,v in zip(a,w)}
  owner.update(zip(w[:3],a))
 E=set(map(tuple,D['edges']))
 if not L<=E:return 'NOT APPLICABLE: missing module edges'
 B=E-L
 if any(u not in owner or v not in owner or owner[u]!=owner[v] or u==v for u,v in B):
  return 'NOT APPLICABLE: foreign edges'
 active=set(u for edge in B for u in edge)
 needed=sum(max(0,len(set(w[:3])&active)-1)for w in W)
 slack=6*n-12-len(E)
 if needed>slack:return f'NOT BIPLANAR: required corner deficit {needed} > slack {slack}'
 return f'NO HIT: required corner deficit {needed} <= slack {slack}'
if __name__=='__main__':
 for f in sys.argv[1:]:
  with open(f)as h:print(f,screen(json.load(h)))
