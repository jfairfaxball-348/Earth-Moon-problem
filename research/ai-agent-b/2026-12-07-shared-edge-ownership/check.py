"""Check contact ownership, opposite local apertures, and the resulting physical folds."""
import gzip
import itertools as it
import json
import runpy
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
base=runpy.run_path(str(p.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[base[k]for k in ('uv','edges','rotation','colour')]
refs=json.loads(gzip.decompress((p.parent/'2026-12-07-cyclic-virtual-stars'/'controls.json.gz').read_bytes()))
for z in json.loads(gzip.decompress((p/'controls.json.gz').read_bytes())):
    q=z['target'];N=q['n'];n=z['n'];F=edges(q['edges'],N);old=z['parent_exact'];E=edges(old['edges'],old['n'])
    assert any(E==edges(a['target']['edges'],old['n'])for a in refs if a['target']['n']==old['n'])
    J={int(u):v for u,v in q['map'].items()}
    if z['kind']=='one':
        rem={edge(*q['old_removed'])};L=q['local_pages'];S=set(q['local_shared']);k=13
        forms=[(11,12)]
        child=set(map(tuple,q['shared_contacts_from_new']));parent=set(map(tuple,q['shared_contacts_from_old']))
    else:
        rem={edge(*e)for e in q['removed']};L=q['local']['pages'];S=set(q['local']['anchors']);k=14
        forms=[(11,12),(11,13)]
        child=set(map(tuple,q['strip']['overlap_from_new']));parent=set(map(tuple,q['strip']['overlap_from_old']))
    assert set(J)==set(range(k)) and len(set(J.values()))==k and rem=={edge(J[u],J[v])for u,v in forms}<=E
    L=[edges(W,k)for W in L];assert not L[0]&L[1]
    D=set(range(11));T=L[0]|L[1];g=nx.Graph();g.add_nodes_from(D);g.add_edges_from(e for e in T if set(e)<=D)
    K={u for u in D if g.degree(u)==10};C=g.subgraph(D-K)
    assert len(K)==6 and len(C)==5 and nx.is_connected(C) and set(dict(C.degree()).values())=={2}
    for W in L:
        G=rotation(k,W);G.remove_nodes_from(S)
        assert all(not nx.has_path(G,u,v)for u,v in forms)
    A={edge(J[u],J[v])for u,v in T}
    assert child|parent==A&(E-rem) and not child&parent
    assert F==(E-rem)|A
    for u,v in forms:
        assert all(edge(J[u],J[w])in F or edge(J[v],J[w])in F for w in D)
    # The donor argument restores each removed contact, and E is an
    # already proved exact-ten cyclic target.
    colour(q['colouring10'],N,10,F);assert max(map(len,nx.find_cliques(nx.Graph(sorted(F)))))==8
    P=[edges(z[f'edges_part{j}'],n)for j in (1,2)];assert not P[0]&P[1]
    for W in P:rotation(n,W)
    M=z['quotient_map'];U=P[0]|P[1];assert len(M)==n and set(M)==set(range(N)) and {edge(M[u],M[v])for u,v in U}==F
    colour(z['colouring9'],n,9,U)
    print('Verified',z['kind'],'contact ownership:',n,len(U),list(map(len,P)),'→',N,len(F),'exact ten')
