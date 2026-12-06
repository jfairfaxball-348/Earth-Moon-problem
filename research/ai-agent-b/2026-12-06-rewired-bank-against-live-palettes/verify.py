"""Independent literal proof of the palette changes. Requires NetworkX."""
import itertools
import json
from pathlib import Path
import networkx as nx
D=Path(__file__).parent
a=json.loads((D.parent/'2026-12-06-three-routed-banks-seven-active'/'control.json').read_text())
b=json.loads((D/'control.json').read_text())
n=95
def edge(u,v):return tuple(sorted((u,v)))
def norm(C):
    M={}
    return tuple(M.setdefault(c,len(M))for c in C)
def edges(z):
    P=[list(map(tuple,z[f'edges_part{j}']))for j in (1,2)]
    for A in P:
        assert len(set(A))==len(A)and all(0<=u<v<n for u,v in A)
        H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(A)
        ok,R=nx.check_planarity(H);assert ok;R.check_structure()
    X,Y=map(set,P);assert not X&Y
    return X|Y
def check(C,E):
    assert len(C)==n and all(c in range(9)for c in C)and all(C[u]!=C[v]for u,v in E)
E0=edges(a);E=edges(b)
assert min(sum(u in e for e in E)for u in range(n))>=9
assert len(E)==556
check(a['colouring9'],E0)
check(b['colouring9'],E)
B=b['routed_bank'];assert B==list(range(90,95))and set(itertools.combinations(B,2))<=E
F={e for e in E if not set(e)&set(B)}
G=[]
for x in b['live_blocker_certificates']:
    C=x['colouring'];U=x['bank_subset'];H=set(x['hues'])
    check(C,E0);check(C,F)
    assert set(U)<=set(B)and len(H)>=10-len(U)
    assert all(H<={C[v]for v in range(n)if v not in B and edge(u,v)in E}for u in U)
    G.append(norm(C))
assert len(set(G))==len(G)==7
A=b['inherited_deletion_certificates']
assert len(A)==6
for q in A:
    B=q['bank'];C=q['blocked'][0]['colouring'];H=set(q['blocked'][0]['blocked_hues'])
    check(C,{e for e in E if not set(e)&set(B)})
    assert set(itertools.combinations(B,2))<=E
    assert len(H)>=10-len(B)and all(H<={C[u]for u in range(n)if u not in B and edge(u,v)in E}for v in B)
print('Checked: seven previously legal colourings newly blocked, all six earlier deletion witnesses retained, complete rebuilt graph properly nine-colourable.')
