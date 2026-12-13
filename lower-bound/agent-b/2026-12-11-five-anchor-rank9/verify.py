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
for d in json.loads((D/'receiver.json').read_text()):
 F=verify_pages(d);n=d['n'];assert (n,len(F))==(13,64)
 p=d['probe'];B=set(d['body']);K=set(d['anchor']);H=F&set(I.combinations(sorted(B),2))
 O=set(d['omitted']);c,=d['hue_options']
 assert set(I.combinations(sorted(O),2))<=H
 assert {u for u,v in F if v==p}==B-O|(K-{c})
 w=d['word9'];assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in F)
 A=set()
 for v in I.product(range(4),repeat=7):
  if len(set(v))<4 or any(v[i-5]==v[j-5]for i,j in H):continue
  C={x:i for i,x in enumerate(sorted(K))};C.update(zip(sorted(B),(x+5 for x in v)))
  M=set(range(9))-{C[u]for u in B-O|(K-{c})}
  H0={z for z in range(5,9)if sum(C[u]==z for u in B)==1 and any(C[u]==z for u in O)}
  assert M==H0|{C[c]}
  A.add(len(M))
 assert A=={1,2}
 print('13/64 native: the receiver gets the real clique marker or the unique singleton in its omitted body triangle')
