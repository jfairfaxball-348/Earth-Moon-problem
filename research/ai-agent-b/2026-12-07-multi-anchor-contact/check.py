"""Replay actual shared-anchor separation, physical layers and the exact contact quotient."""
import gzip
import itertools as it
import json
import runpy
from pathlib import Path
import networkx as nx

root=Path(__file__).resolve().parent
base=runpy.run_path(str(root.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[base[k]for k in ('uv','edges','rotation','colour')]
p=json.loads((root.parent/'2026-12-07-cooperative-donor-edge'/'cycle6-refined.json').read_text())['target']
OLD=edges(p['edges'],p['n'])
for z in json.loads(gzip.decompress((root/'controls.json.gz').read_bytes())):
    q=z['target'];N=q['n'];n=z['n'];Q=edges(q['edges'],N)
    a,b=q['old_removed'];rem=edge(a,b);assert rem in OLD
    S=set(q['local_shared']);J={int(u):v for u,v in q['map'].items()}
    assert set(J)==set(range(13)) and len(set(J.values()))==13
    T={J[u]for u in S};assert T==set(q['anchors'])
    D=set(range(11));assert S<=D and {J[11],J[12]}=={a,b}
    assert {J[u]for u in D}==set(q['new_donor'])
    assert {J[u]for u in D}&set(range(p['n']))==T
    L=[edges(P,13)for P in q['local_pages']];assert not L[0]&L[1]
    E=L[0]|L[1];G=nx.Graph();G.add_nodes_from(D);G.add_edges_from(e for e in E if set(e)<=D)
    U={u for u in D if G.degree(u)==10};C=G.subgraph(D-U)
    assert len(U)==6 and len(C)==5 and nx.is_connected(C) and set(dict(C.degree()).values())=={2}
    assert all(edge(u,11)in E or edge(u,12)in E for u in D)
    for W in L:
        g=rotation(13,W);g.remove_nodes_from(S);assert not nx.has_path(g,11,12)
    assert {edge(u,v)for u,v in it.combinations(sorted(T),2)}<=OLD
    assert all(edge(u,w)in OLD for u in (a,b)for w in T)
    assert OLD-{rem}|{edge(J[u],J[v])for u,v in E}==Q
    # Any nine-colouring gives the two terminals different hues since
    # their combined contacts see a K6 joined to an odd cycle. Thus
    # the same colouring would colour OLD with nine hues.
    colour(q['colouring10'],N,10,Q)
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(Q)))))==8
    P=[edges(z[f'edges_part{i}'],n)for i in (1,2)];assert not P[0]&P[1]
    for W in P:rotation(n,W)
    F=P[0]|P[1];colour(z['colouring9'],n,9,F)
    M=z['quotient_map'];assert len(M)==n and set(M)==set(range(N)) and {edge(M[u],M[v])for u,v in F}==Q
    assert len(F)==len(Q)
    G=z['phase_groups'];assert sorted(G)==sorted([[u for u in range(n)if M[u]==v]for v in range(N)if M.count(v)>1])
    for h,c in z['phase_projection'].items():
        if c is None:assert h=='1'*len(G);continue
        colour(c,n,9,F);assert h==''.join(str(int(len({c[u]for u in W})==1))for W in G)
    print('Verified',len(T),'anchors:',n,len(F),list(map(len,P)),'and exact-ten quotient',N,len(Q))
