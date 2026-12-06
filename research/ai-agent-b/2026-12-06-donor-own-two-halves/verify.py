"""Replay conditional failure of the donor bank when both halves are present."""
import json,itertools
from pathlib import Path
import networkx as nx
z=json.loads(Path(__file__).with_name('control.json').read_text())
n=z['n'];B=z['anchored_bank'];Q=set(B);R=z['shared_odd_cycle']
def ed(u,v):return tuple(sorted((u,v)))
E=set()
for i in (1,2):
    A={tuple(q)for q in z[f'edges_part{i}']}
    assert not A&E and nx.check_planarity(nx.Graph(sorted(A)))[0]
    E|=A
assert n==95 and min(sum(u in e for e in E)for u in range(n))>=9
act=z['colouring9'];assert all(act[u]!=act[v]for u,v in E)
P=set(map(tuple,z['host_edges'][0]+z['host_edges'][1]))
assert len(B)==len(Q)==6 and len(R)==5 and Q.isdisjoint(R)
assert set(itertools.combinations(sorted(B),2))|{ed(u,v)for u,v in zip(R,R[1:]+R[:1])}|{ed(u,v)for u in B for v in R}<=E
assert sorted(sum(z['halves'],[]))==sorted(B)
G=[]
for p in z['checked_live_palettes']:
    c=p['palette'];assert len(c)==n and all(x in range(9)for x in c)
    assert all(c[u]!=c[v]for u,v in P)and all(c[u]!=c[v]for u,v in E if u not in Q and v not in Q)
    H={c[u]for u in R};assert len(H)==3 and p['removed_spare'] and H.isdisjoint(p['removed_spare'])
    F={b:{c[v]for v in range(n)if v not in Q and ed(b,v)in E}for b in B}
    assert all(set(p['removed_spare'])|H<=F[u]for u in B)
    for U,L in zip(z['halves'],p['half_extensions']):
        assert len(U)==len(set(L))==3 and all(h not in F[u]for u,h in zip(U,L))
    A={};G.append(tuple(A.setdefault(x,len(A))for x in c))
assert len(set(G))==len(G)>=4
print('Verified',len(E),'edges and',len(G),'formerly legal palettes with two compatible halves and no simultaneous bank colouring.')
