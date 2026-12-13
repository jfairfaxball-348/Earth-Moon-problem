"""Check all literal premises of the short-return contradiction and its geometry exclusion."""
from itertools import combinations,product
from pathlib import Path
import json
from rotation_replay import verify_pages,edge
K=lambda X:set(combinations(sorted(X),2))
D=json.loads(Path(__file__).with_name('graph.json').read_text())
d=D['local'];P=verify_pages(d);F=P[0]|P[1];r=(10,11)
L=list(range(5,10));B=set(range(10))
assert d['n']==12 and len(F)==58 and r in F
assert F&K(B)==K(range(5))|{(a,b)for a,b in product(range(5),L)}|{edge(L[j],L[(j+1)%5])for j in range(5)}
assert all((u,10)in F for u in B)
T=sorted(v for v in B if (v,11)not in F);assert T==D['holes'] and len(T)==3 and K(T)<=F
X=[{int(u):v for u,v in q.items()}for q in D['maps']]
assert len(X)==4 and all(set(M)==set(range(12)) and len(set(M.values()))==12 and M[10]==0 and M[11]==1 for M in X)
assert set().union(*(set(M.values())for M in X))==set(range(42))
cross={edge(X[0][v],X[j+1][u])for j,v in enumerate(T)for u in T}
assert cross==set(map(tuple,D['cross']))
G={edge(M[u],M[v])for M in X for u,v in F}|cross
assert G==set(map(tuple,D['edges'])) and D['n']==42 and len(G)==238
W=D['word10'];assert len(W)==42 and all(0<=v<10 for v in W) and all(W[u]!=W[v]for u,v in G)
# The 8-chromatic induced body excludes a's hue. Since ab is real,
# b must be returned to exactly one of T in every copy in nine colours.
# Its central returning site is adjacent to every possible return of
# its corresponding child. Therefore a proper ordinary nine-word fails.
p=D['central_sealed'];assert p in T
assert any(K(S)<=F|{edge(11,p)}for S in combinations(range(12),9))
# The README proves that this sealed vertex can have at most one cross
# edge into the other copy under an arbitrary globally valid layer split.
j=T.index(p)+1
assert {edge(X[0][p],X[j][v])for v in T}<=cross and len(T)>1
print('42/238: exact ten by four explicit short-return bodies; nonbiplanar by the sealed-star lemma.')
