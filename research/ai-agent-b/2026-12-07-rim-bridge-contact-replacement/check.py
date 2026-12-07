import itertools as it
import json
import runpy
from pathlib import Path
import networkx as nx

P=Path(__file__).resolve().parent
M=runpy.run_path(str(P.parent/'2026-12-07-rim-offset-donor-routing'/'check.py'))
e,clique,donor,drawing=(M[k]for k in ('e','clique','donor','drawing'))

for f in sorted(P.glob('control-*.json')):
    z=json.loads(f.read_text());q,E,R=drawing(z);C=q['colouring10']
    assert len(C)==q['n']==72 and set(C)==set(range(10)) and all(C[u]!=C[v]for u,v in E)
    H=clique(range(8));n=8
    for a in q['trace']:
        u,v=a['removed'];I,J=set(a['first']),set(a['second'])
        assert I and J and not I&J and I|J==set(range(n,n+7))
        H.remove(e(u,v));H|=clique(range(n,n+7))|{e(u,w)for w in I}|{e(v,w)for w in J};n+=7
    assert H==set(map(tuple,q['frame_edges'])) and H<=E
    assert e(*q['regulators']) in E
    for g,d in zip(q['regulators'],q['donors'],strict=True):
        K,S,D=donor(d);assert D<=E
        assert all(e(x,g)in E or all(e(g,y)in E or e(x,y)in E for y in K|S) for x in range(n))
    A=set(map(tuple,z['original_edges']));O=set(map(tuple,z['deleted_exact_edges']));B=set(map(tuple,z['new_cross_contacts']))
    assert O=={(15,64)} and B in (set(),{(40,50)}) and E==A-O|B
    G=nx.Graph(sorted(A));G.remove_nodes_from(z['old_separator'])
    assert not nx.has_path(G,40,50)
    print(f.name,'exact-ten image',q['n'],len(E),'physical',z['n'],list(map(len,R)))
