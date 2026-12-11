"""Exact small standard-library replay of the native partial ninth-hue lifts."""
from pathlib import Path
import itertools as I,json
from rotation_replay import verify_pages
D=Path(__file__).parent
def good(E,c,k):
 return len(c)==16 and all(0<=u<k for u in c) and all(c[u]!=c[v]for u,v in E)
def mask(c,F):return sum((c[a]==c[b])<<i for i,(a,b)in enumerate(F))
V=range(15)
def partitions(E,k):
 A=[set()for _ in V]
 for u,v in E:A[u].add(v);A[v].add(u)
 O=sorted(V,key=lambda u:(-len(A[u]),u));c=[-1]*15
 def visit(i,used):
  if i==15:yield tuple(c);return
  u=O[i];B={c[v]for v in A[u]}
  for j in range(min(used+1,k)):
   if j not in B:c[u]=j;yield from visit(i+1,max(used,j+1))
  c[u]=-1
 return list(visit(0,0))
L=json.loads((D/'drawings.json').read_text());F=L[0]['flags'];root={tuple(e)for p in L[0]['pages']for e in p if 15 not in e}
W9=partitions(root,9);W8=partitions(root,8)
assert len(W9)==18640 and W8 and not partitions(root,7)
assert {mask(c,F)for c in W9}=={0,1,2,4,6,8,9,16,17,18,20,24}
for d in L:
 P=verify_pages(d);E=set.union(*P);assert d['n']==16 and d['flags']==F
 X={u for u in V if (u,15)in E};assert X==set(V)-set(d['omitted'])
 assert E==root|{(u,15)for u in X}
 M={}
 for c in W9:
  k=next(iter(set(range(9))-{c[u]for u in X}),None)
  if k is not None:M.setdefault(mask(c,F),list(c)+[k])
 assert set(M)==set(d['modes'])
 if d['claim']=='all':assert set(M)=={0,1,2,4,8,16}
 if d['claim']=='inside':
  assert not any(a&3 and a&12 for a in M)
 assert all(good(E,w,9)and mask(w,F)==m for m,w in M.items())
 assert good(E,d['word8'],8)
 print(d['claim'],16,len(E),list(map(len,P)),'chi=8; ordinary-nine masks',sorted(M),'omissions',d['omitted'])
