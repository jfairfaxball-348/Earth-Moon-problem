"""Check the light diamond graft and its exact-ten edge image."""
import itertools as it
import json
import runpy
from pathlib import Path
import networkx as nx
d=Path(__file__).resolve().parent
h=runpy.run_path(str(d.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[h[k]for k in ('uv','edges','rotation','colour')]
parent=json.loads((d.parent/'2026-12-07-spare-capacity-star'/'lighter-cycle.json').read_text())['target']
old=edges(parent['edges'],parent['n'])
donor=json.loads((d.parent/'2026-12-07-diamond-palette-donor'/'donor-12.json').read_text())
D=set(range(12));assert donor['n']==12
DE=edges(donor['edges_part1'],12)|edges(donor['edges_part2'],12)
H={(0,1),(0,2),(0,4),(0,5),(1,2),(1,3),(2,3),(3,6),(4,5),(4,6),(5,6)}
assert DE==H|{(u,v) for u,v in it.combinations(range(12),2) if v>=7}
# The two diamonds force both opposed tips to coincide with 0 in any
# body-three colouring; their joining edge forbids this. Joined K5 adds five.
z=json.loads((d/'control.json').read_text());q=z['target'];n,N=z['n'],q['n']
F=edges(q['edges'],N);x,y=q['old_removed'];a={int(u):v for u,v in q['map'].items()}
assert set(a)==set(range(14)) and len(set(a.values()))==14 and {a[12],a[13]}=={x,y}
S=set(q['local_shared']);A={a[u]for u in S};assert len(S)==4 and A==set(q['anchors'])
assert {a[u]for u in D}==set(q['new_donor']) and {a[u]for u in D}&set(range(parent['n']))==A
assert all(edge(u,v)in old for u,v in it.combinations(A,2))
L=[edges(W,14)for W in q['local_pages']];assert not L[0]&L[1]
assert {e for e in L[0]|L[1] if set(e)<=D}==DE
for W in L:
    R=rotation(14,W);R.remove_nodes_from(S);assert not nx.has_path(R,12,13)
assert all(edge(u,12)in L[0]|L[1] or edge(u,13)in L[0]|L[1] for u in D)
assert edge(x,y)in old and F==old-{edge(x,y)}|{edge(a[u],a[v])for u,v in L[0]|L[1]}
# Equal terminal hues would be excluded from a nine-chromatic subgraph.
# Thus a target nine-colouring would restore the parent's missing edge.
colour(q['colouring10'],N,10,F)
assert max(map(len,nx.find_cliques(nx.Graph(sorted(F)))))==8
def physical(s):
    w=s['n'];P=[edges(s[f'edges_part{i}'],w)for i in (1,2)];M=s['quotient_map']
    assert not P[0]&P[1]and len(M)==w and set(M)==set(range(N))
    for W in P:rotation(w,W)
    E=P[0]|P[1];assert len(E)==len(F)and {edge(M[u],M[v])for u,v in E}==F
    colour(s['colouring9'],w,9,E);return E,P,M
E,P,M=physical(z)
assert 6*N-12-len(F)==3
print('Verified alternative diamond graft with three spare edges:',n,len(E),list(map(len,P)),'→',N,len(F))
