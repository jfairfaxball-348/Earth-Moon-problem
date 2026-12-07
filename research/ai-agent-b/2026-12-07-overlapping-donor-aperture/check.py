"""Rebuild the exact-ten edge image from two independently verified donors."""
import itertools as it
import json
import runpy
from pathlib import Path
import networkx as nx

d=Path(__file__).resolve().parent
g=d.parent/'2026-12-07-shared-rectangle'
helper=runpy.run_path(str(g/'check.py'))
edge,edges,rotation,colour=(helper[x] for x in ('uv','edges','rotation','colour'))
r=json.loads((g/'control.json').read_text());z=json.loads((d/'control.json').read_text());q=z['target']
N=q['n'];n=z['n'];assert N==32 and n==35
U=[edges(z[f'edges_part{j}'],n)for j in (1,2)]
assert not U[0]&U[1] and sum(map(len,U))==177
for W in U:rotation(n,W)
H=U[0]|U[1];colour(z['colouring9'],n,9,H)
M=z['quotient_map'];assert len(M)==n and set(M)==set(range(N))
T=edges(q['edges'],N);assert T=={edge(M[u],M[v])for u,v in H}
a,b,c=q['star'];assert 4<=a<10 and {b,c} in ({0,1},{2,3})
T0=edges(r['abstract_edges'],21);R=T0-{edge(a,b),edge(a,c)}
assert len(R)==111
S=T-R;D=set(range(21,32))
assert {e for e in T if e[1]<21}==R
GG=nx.Graph();GG.add_nodes_from(D);GG.add_edges_from(e for e in S if set(e)<=D)
K={u for u in D if GG.degree(u)==10};J=GG.subgraph(D-K)
assert len(K)==6 and len(J)==5 and nx.is_connected(J) and set(dict(J.degree()).values())=={2}
S0={y for x,y in S if x==a and y in D};S1=D-S0;assert len(S0)==6 and len(S1)==5
assert {e for e in S if e[0]<21}==set(it.product((a,),S0))|set(it.product((b,c),S1))
assert len(S)==66
# Each donor sees all nine hues. Equalities along a missing cross-spoke
# remove a hue from its donor. Hence 10 host vertices must differ.
colour(q['colouring10'],N,10,T)
assert max(map(len,nx.find_cliques(nx.Graph(sorted(T)))))==8
groups=z['phase_groups'];assert len(groups)==3 and sorted(groups)==sorted([sorted(v for v,x in enumerate(M)if x==i)for i in range(N)if M.count(i)>1])
for x in it.product((0,1),repeat=3):
    key=''.join(map(str,x));word=z['phase_projection'][key]
    if key=='111':
        assert word is None
    else:
        colour(word,n,9,H);assert x==tuple(int(len({word[v]for v in s})==1)for s in groups)
SR=set(range(4));ST={a,b,c};G=nx.Graph(sorted(T))
for S0 in (SR,ST):
    assert nx.is_forest(G.subgraph(S0))
    assert not nx.is_connected(G.subgraph(set(range(N))-S0))
B=(SR-{b,c})|{a}
assert set(G.subgraph(SR|ST).edges())==set(it.combinations(sorted(B),2))|{edge(b,c)}
assert len(G.subgraph(set(range(10))-{b,c}).edges())==28
D1=set(range(10,21));D2=set(range(21,32))
options=[(u,v)for u,v in it.product(sorted(D1),sorted(D2))if set(G[u])&set(G[v])=={b,c}]
assert options
print(f'Verified {n}/177 drawing ({list(map(len,U))}), exact-ten {N}/177 quotient, 7 literal phases and {len(options)} eligible first-fill donor pairs')
