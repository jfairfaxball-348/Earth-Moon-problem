"""Independently check concrete Kuratowski subdivisions and exhaustive eight-hue rainbow coverage."""
from itertools import product
from pathlib import Path
import json
import networkx as nx

root=Path(__file__).resolve().parent
def load(f):return json.loads((root/f).read_text())

def literal_subdivision(F):
    H=nx.Graph();H.add_edges_from(F)
    if not nx.is_connected(H) or min(dict(H.degree()).values())<2:return False
    while (v:=next((u for u,d in H.degree() if d==2),None)) is not None:
        a,b=H[v]
        if H.has_edge(a,b):return False
        H.remove_node(v);H.add_edge(a,b)
    return nx.is_isomorphic(H,nx.complete_graph(5)) or nx.is_isomorphic(H,nx.complete_bipartite_graph(3,3))

def audit(d, cert):
    n=d['n'];w=cert['word9']; assert len(w)==n and set(w)==set(range(8))
    assert all(w[u]!=w[v] for u,v in d['edges'])
    assert ''.join(str(w[v]) for v in d['ports'])==cert['pattern']=='0123456'
    P=[set(map(tuple,p)) for p in d['pages']]
    for Q in P:
        g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from(Q)
        assert nx.check_planarity(g)[0]
    tests=[]
    for j,L in cert['obstructions']:
        assert j in (0,1)
        F=set(map(tuple,L));assert len(F)==len(L)
        assert all(0<=u<v<=n for u,v in F)
        spokes={u for u,v in F if v==n}
        assert spokes and F - {(v,n) for v in spokes} <= P[j]
        assert literal_subdivision(F)
        tests.append(frozenset((j,u)for u in spokes))
    G=[[(j,v)for j in (0,1)for v in range(n)if w[v]==c] for c in range(8)]
    G.sort(key=len)
    by_last={}
    h={t:i for i,S in enumerate(G)for t in S}
    for T in set(tests):
        assert len({h[t]for t in T})==len(T)
        i=max(h[t] for t in T)
        z=next(t for t in T if h[t]==i)
        by_last.setdefault(z,[]).append(T-{z})
    draws=[0]
    def recurse(i,S):
        assert i<8,'uncovered rainbow star'
        for t in G[i]:
            draws[0]+=1
            if any(B<=S for B in by_last.get(t,())):continue
            recurse(i+1,S|{t})
    recurse(0,frozenset())
    print(f'{n}/{len(d["edges"])}: {len(tests)} literal subdivisions cover every eight-spoke assignment ({draws[0]} DFS choices)')

for n,m,filename in [(28,142,'third-private-fold-28-142.json'),(29,152,'two-private-folds-29-152.json'),(39,207,'two-private-folds-39-207.json')]:
    d=load(filename)
    c=load(f'star-bank-core-{n}.json')
    assert c['source']==[n,m] and len(d['edges'])==m
    audit(d,c)
