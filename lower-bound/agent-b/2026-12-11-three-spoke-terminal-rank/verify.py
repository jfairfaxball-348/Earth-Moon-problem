import json,itertools as I
from pathlib import Path
from rotation_replay import verify_pages
def edge(a,b):return tuple(sorted((a,b)))
def cl(A):return {edge(a,b)for a,b in I.combinations(A,2)}
d=json.loads(Path(__file__).with_name('graph.json').read_text())
P=verify_pages(d);n=d['n'];assert n==24 and len(P)==96
K=set(d['clique6']);G=list(map(set,d['groups']));T=list(map(set,d['terminals']))
assert list(map(len,G))==[2,2,2] and list(map(len,T))==[6,6,6]
assert set.union(*G)==K and len(K)==6 and not K&set.union(*T)
assert P==cl(K)|set.union(*(cl(g|t)for g,t in zip(G,T)))
w=d['word8'];assert len(w)==n and set(w)==set(range(8)) and all(w[a]!=w[b]for a,b in P)
assert {w[u]for s in T for u in s}==set(range(8))
assert max(len(s)for s in T)==6 and not any(edge(u,v)in P for i in range(3)for j in range(i+1,3)for u,v in I.product(T[i],T[j]))
print('24/96: both drawings checked, exactly eight-chromatic, three disjoint terminal K6s require eight hues in every nine-word')
