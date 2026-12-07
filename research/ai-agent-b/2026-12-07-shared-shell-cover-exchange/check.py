"""Verify the compact new routing against the old overlapping shell shape."""
import itertools as it
import json
import runpy
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
b=runpy.run_path(str(p.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[b[k]for k in ('uv','edges','rotation','colour')]
z=json.loads((p/'control.json').read_text());q=z['target'];old=json.loads((p/'prior-target.json').read_text())
N=q['n'];n=z['n'];E=edges(q['edges'],N);R=edges(old['edges'],N)
assert len(E)==132 and len(R)==136
D=set(q['core']);H=[set(W)for W in q['shells']]
assert q['core']==old['core'] and q['shells']==old['hosts'] and q['flags']==old['flags'] and q['competition']==old['competition']
assert len(D)==8 and set(it.combinations(sorted(D),2))<=E and H[0].isdisjoint(D) and H[1].isdisjoint(D)
assert len(H)==2 and len(H[0]&H[1])==3
for V,flags in zip(H,q['flags'],strict=True):
    assert len(V)==10
    assert set(it.combinations(sorted(V),2))-edges(flags,N)=={e for e in E if set(e)<=V}
    assert all(any(edge(u,v)in E for v in pair)for u in D for pair in flags)
for i,j in q['competition']:
    assert all(any(edge(u,v)in E for u,v in it.product(A,B)if u!=v)for A,B in it.product(q['flags'][i],q['flags'][j]))
# Any repeat in a shell uses the sole hue not on the K8. All pairs
# of possible repeats in the competing shells meet a real edge.
C=lambda V:{e for e in V if len(set(e)&D)==1}
assert len(C(R))==24 and len(C(E))==20
G=nx.Graph(sorted(E))
assert max(map(len,nx.find_cliques(G)))==8 and min(dict(G.degree()).values())==9
colour(q['colouring10'],N,10,E)
M=z['quotient_map'];P=[edges(z[f'edges_part{i}'],n)for i in (1,2)]
assert not P[0]&P[1] and len(M)==n and set(M)==set(range(N))
for W in P:rotation(n,W)
F=P[0]|P[1];assert len(F)==len(E)and {edge(M[u],M[v])for u,v in F}==E
colour(z['colouring9'],n,9,F)
print('Verified',n,len(F),list(map(len,P)),'→',N,len(E),'exact ten; saved four regulator contacts.')
