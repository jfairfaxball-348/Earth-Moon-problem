"""Independently replay the two shared-apex threshold controls."""
import itertools as it
import json
import runpy
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
b=p.parent/'2026-12-07-threshold-crown'
x=runpy.run_path(str(b/'check.py'))
edge,edges,rotation,colour=[x[v]for v in ('edge','edges','rotation','colour')]
o=json.loads((b/'control.json').read_text())['target'];n0=o['n'];F0=edges(o['edges'],n0);apex=10
for f in sorted(p.glob('actual-threshold-anchored-*.json')):
    z=json.loads(f.read_text());q=z['target'];M=q['crown_map'];A=set(q['shared_into_apex']);N=q['n'];C=o['colouring10']
    assert len(M)==n0 and set(M)==set(range(N))and all(v==M[v]for v in range(11))
    assert {v for v in range(n0)if M[v]==M[apex]}==A|{apex}
    assert n0-N==len(A)
    assert all(C[v]==C[apex]for v in A)
    assert all(any(v in t['port_map'].values()for t in o['attachments']) for v in A)
    assert len({i for i,w in enumerate(o['attachments'])if A.intersection(w['port_map'].values())})==len(A)
    Q=edges(q['edges'],N);assert {edge(M[u],M[v])for u,v in F0}==Q and len(F0)-len(Q)==2*len(A)
    if len(A)==3:assert all(edge(apex,u)in Q for u in range(N)if u!=apex)
    # Any nine-colouring would pull back to the exact-ten crown just
    # replayed. Identifying its vertices of one existing hue keeps ten.
    colour(q['colouring10'],N,10,Q)
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(Q)))))==8
    n=z['n'];J=z['quotient_map'];P=[edges(z[f'edges_part{i}'],n)for i in (1,2)]
    assert not P[0]&P[1]and len(J)==n and set(J)==set(range(N))
    for W in P:rotation(n,W)
    F=P[0]|P[1];assert {edge(J[u],J[v])for u,v in F}==Q and len(F)==len(Q)
    colour(z['colouring9'],n,9,F)
    print('Verified',len(A),'gate apex copies:',n,len(F),list(map(len,P)),'→',N,len(Q),'exact ten')
