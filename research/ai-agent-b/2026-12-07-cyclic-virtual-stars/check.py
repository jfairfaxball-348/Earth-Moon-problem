"""Independently reconstruct the cyclic palettes and check their actual drawings."""
import gzip
import itertools as it
import json
import runpy
from pathlib import Path
import networkx as nx

root=Path(__file__).resolve().parent
tools=runpy.run_path(str(root.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[tools[k]for k in ('uv','edges','rotation','colour')]
data=json.loads(gzip.decompress((root/'controls.json.gz').read_bytes()))
for z in data:
    n=z['n'];t=z['target'];N=t['n'];T=edges(t['edges'],N)
    source=t['source_star'];ns=source['n']
    Y=edges(source['edges_part1']+source['edges_part2'],ns)
    r,*leaves= (source['center'],*source['leaves'])
    D=set(range(ns))-{r,*leaves};assert len(D)==11
    G=nx.Graph();G.add_nodes_from(D);G.add_edges_from(e for e in Y if set(e)<=D)
    K={u for u in D if G.degree(u)==10};P=G.subgraph(D-K)
    assert len(K)==6 and len(P)==5 and nx.is_connected(P) and set(dict(P.degree()).values())=={2}
    for leaf in leaves:
        assert edge(leaf,r) not in Y
        assert all(edge(r,u)in Y or edge(leaf,u)in Y for u in D)
    assert edge(*leaves)in Y
    S=edges(t['omitted_edges'],10)
    assert S=={edge(a,b)for a,b,c in t['stars']}|{edge(a,c)for a,b,c in t['stars']}
    H=set(it.combinations(range(10),2))-S
    assert edges(sum(t['host_pages'],[]),10)==H
    for P0 in t['host_pages']:
        rotation(10,edges(P0,10))
    V=set(range(10))
    for (c,a,b),j in zip(t['stars'],t['maps'],strict=True):
        J={int(u):v for u,v in j['port_map'].items()}
        assert set(J)==set(range(ns)) and len(set(J.values()))==ns
        assert J[r]==c and {J[u]for u in leaves}=={a,b}
        assert V&set(J.values())=={a,b,c}
        V|=set(J.values());H|={edge(J[u],J[v])for u,v in Y}
    assert H==T and V==set(range(N))
    assert len(T)==45-len(S)+66*len(t['maps'])
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(T)))))==8
    # In a proper nine-colouring an equal centre and leaf would exclude
    # their hue from all nine-colour donor vertices. So all ten host
    # labels must differ. A literal upper colouring makes it exact.
    colour(t['colouring10'],N,10,T)
    P=[edges(z[f'edges_part{i}'],n)for i in (1,2)];assert not P[0]&P[1]
    for W in P:rotation(n,W)
    U=P[0]|P[1];colour(z['colouring9'],n,9,U)
    M=z['quotient_map'];assert len(M)==n and set(M)==V and {edge(M[u],M[v])for u,v in U}==T
    assert len(U)==len(T)
    J=z['phase_groups'];assert sorted(J)==sorted([sorted(u for u,v in enumerate(M)if v==w)for w in V if M.count(w)>1])
    for word,c in z['phase_projection'].items():
        if c is None:assert word=='1'*len(J);continue
        colour(c,n,9,U);assert word==''.join(str(int(len({c[u]for u in X})==1))for X in J)
    print(t['family'],(n,len(U)),(N,len(T)),len(J))
