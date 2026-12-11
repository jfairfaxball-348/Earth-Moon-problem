import json,itertools as I
from pathlib import Path
from rotation_replay import verify_pages
D=Path(__file__).parent
X=json.loads((D/'charts.json').read_text())
assert len(X)==2
for i,d in enumerate(X):
 F=verify_pages(d);n=d['n'];assert (n,len(F))==(12,56+i)
 A=set(range(5));B=set(range(5,12))
 Q={e for e in F if set(e)<=B}
 assert F==Q|set(I.combinations(sorted(A),2))|{(u,v)for u,v in I.product(A,B)}
 w=d['word9'];assert len(w)==12 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in F)
 assert not any(all(p[u-5]!=p[v-5]for u,v in Q)for p in I.product(range(3),repeat=7))
 if i==0:
  assert all(any(e in Q for e in I.combinations(S,2))for S in I.combinations(sorted(B),3))
 H={e for e in I.combinations(sorted(B),2)if e not in Q and any(all(tuple(sorted((v,a)))in Q for v,a in I.product(e,p)) and p in Q for p in I.combinations(sorted(B-set(e)),2))}
 print('12/'+str(len(F))+': exact nine; five actual universal anchors; body diamond conflicts',sorted(H))
