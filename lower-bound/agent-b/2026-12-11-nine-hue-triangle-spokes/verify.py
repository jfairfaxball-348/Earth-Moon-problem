import json,itertools as I
from pathlib import Path
from rotation_replay import verify_pages
D=Path(__file__).parent
def edge(a,b):return tuple(sorted((a,b)))
def clique(V):return {edge(*e)for e in I.combinations(V,2)}
d=json.loads((D/'graph.json').read_text());F=verify_pages(d);n=d['n'];assert (n,len(F))==(30,149)
K=set(d['center']);A=list(map(set,d['groups']));B=list(map(set,d['terminals']))
assert [len(v)for v in A]==[3,3,2] and set.union(*A)==K and len(K)==8
assert [len(v)for v in B]==[8,8,6] and set.union(*B)==set(range(n))-K
old=clique(K)
for i,(U,T) in enumerate(zip(A,B)):
 old|={edge(u,v)for u,v in I.product(U,T)}
 H=F&clique(T)
 if i==2:
  assert H==clique(T)
 else:
  S={u for u in T if len([e for e in H if u in e])==7};R=T-S
  assert len(S)==3 and len(R)==5
  J=F&clique(R);assert len(J)==5 and all(sum(x in e for e in J)==2 for x in R)
  assert H==clique(S)|{edge(u,v)for u,v in I.product(S,R)}|J
 old|=H
assert F==old
w=d['word9'];assert len(w)==n and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in F)
# Every outer set needs six colours. With an outer union of size 6, 7 or 8,
# the central K8 can use at most 9-k + 3*(k-6), so at most seven.
assert max(9-k+3*(k-6)for k in (6,7,8))==7
assert {w[v]for v in set.union(*B)}==set(range(9))
C=F|{edge(n,v)for v in set.union(*B)}; W=w+[9]
assert len(C)==171 and all(W[u]!=W[v]for u,v in C)
print('30/149: complete biplanar drawing; nine true terminal hues in every proper nine-word')
print('31/171 apex: exactly ten colours; no full drawing claimed by this verifier')
