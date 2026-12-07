import json
import runpy
from pathlib import Path

import networkx as nx

P=Path(__file__).resolve().parent
A=runpy.run_path(str(P.parent/'2026-12-07-rim-offset-donor-routing'/'check.py'))
e,clique,donor,drawing=(A[k] for k in ('e','clique','donor','drawing'))

def check(f):
    z=json.loads(f.read_text());q,E,R=drawing(z)
    C=q['colouring10'];n=q['n']
    assert len(C)==n and len(set(C))==10 and all(C[u]!=C[v]for u,v in E)
    A0=clique(range(8));k=8
    for step in q['trace']:
        u,v=step['removed'];I,J=set(step['first']),set(step['second'])
        assert I and J and not I&J and I|J==set(range(k,k+7))
        A0.remove(e(u,v));A0|=clique(range(k,k+7))|{e(u,w)for w in I}|{e(v,w)for w in J}
        k+=7
    assert A0==set(map(tuple,q['frame_edges'])) and A0<=E
    D=[donor(x)for x in q['donors']]
    common=(D[0][0]|D[0][1])&(D[1][0]|D[1][1])
    assert len(common)==9 and len(D[0][2]|D[1][2])==65
    assert len(D[0][2]&D[1][2])==35 and D[0][2]&D[1][2]<=clique(common)
    if q['mode']=='two-rim':
        assert D[0][0]==D[1][0] and len(D[0][1]&D[1][1])==3
    else:
        assert q['mode']=='hybrid' and len(D[0][0]&D[1][0])==5 and len(D[0][1]&D[1][1])==2
        x,y=q['middle_swap']
        assert x in D[0][1]&D[1][0] and y in D[1][1]&D[0][0]
    gs=q['regulators'];assert e(*gs) in E
    for g,(K,S,E0),O in zip(gs,D,q['omitted_bags'],strict=True):
        assert E0<=E and {w for w in K|S if e(g,w) not in E}==set(O)
        assert all(e(g,x)in E or all(e(x,y)in E for y in O) for x in range(k))
    Z=set.union(*[K|S for K,S,E0 in D])|set(gs)
    G=nx.Graph(sorted(E))
    assert len(Z)==15 and G.subgraph(Z).number_of_edges()==88-sum(map(len,q['omitted_bags']))<=78
    assert max(map(len,nx.find_cliques(G)))<9
    if f.stem=='control-hybrid-72-419':
        S=(Z-set(gs))|set(q['indirect_centres'])
        assert len(S)==15 and G.subgraph(S).number_of_edges()==79
        print('known overfull donor-plus-centre induced subgraph:',sorted(S))
    print(f.name,n,len(E),'physical',z['n'],list(map(len,R)),'guard zone',G.subgraph(Z).number_of_edges())

if __name__=='__main__':
    for f in sorted(P.glob('control-*.json')):check(f)
