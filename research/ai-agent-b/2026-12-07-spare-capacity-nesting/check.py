"""Recover both internal contacts through a complementary donor and old shared anchors."""
import gzip
import itertools as it
import json
import runpy
from pathlib import Path
import networkx as nx

d=Path(__file__).resolve().parent
base=runpy.run_path(str(d.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[base[k]for k in ('uv','edges','rotation','colour')]
g=d.parent/'2026-12-07-cyclic-virtual-stars'/'controls.json.gz'
parents=[z['target']for z in json.loads(gzip.decompress(g.read_bytes()))]
parents.append(json.loads((d.parent/'2026-12-07-spare-capacity-star'/'lighter-cycle.json').read_text())['target'])
for z in json.loads(gzip.decompress((d/'controls.json.gz').read_bytes())):
    q=z['target'];src=z['parent_exact'];N=q['n'];n=z['n'];R=edges(src['edges'],src['n'])
    assert any(R==edges(s['edges'],s['n'])for s in parents if s['n']==src['n'])
    F=edges(q['edges'],N);x,y,w=q['old_terminals'];rem={edge(x,y),edge(x,w)}
    assert rem==edges(q['removed'],src['n']) and rem<=R and edge(y,w)in R
    J={int(u):v for u,v in q['map'].items()};assert tuple(J[u]for u in (11,12,13))==(x,y,w)
    assert set(J)==set(range(14))and len(set(J.values()))==14
    local=q['local'];S=set(local['anchors']);olds={J[i]for i in S};assert olds==set(q['shared_anchors'])
    assert {J[i]for i in range(11)}&set(range(src['n']))==olds
    assert all(edge(u,v)in R for u,v in it.product((x,y,w),olds))
    assert all(edge(u,v)in R for u,v in it.combinations(olds,2))
    P=[edges(W,14)for W in local['pages']];D=set(range(11));U=P[0]|P[1];assert not P[0]&P[1]
    H=nx.Graph();H.add_nodes_from(D);H.add_edges_from(e for e in U if set(e)<=D)
    K={u for u in D if H.degree(u)==10};C=H.subgraph(D-K)
    assert len(K)==6 and len(C)==5 and nx.is_connected(C) and set(dict(C.degree()).values())=={2}
    for W in P:
        G=rotation(14,W);G.remove_nodes_from(S)
        assert not any(nx.has_path(G,11,u)for u in (12,13))
    assert R-rem|{edge(J[u],J[v])for u,v in U}==F
    for t in (y,w):
        assert all(edge(x,J[u])in F or edge(t,J[u])in F for u in D)
    # Proper nine would force both missing inequalities and hence colour R.
    colour(q['colouring10'],N,10,F);assert max(map(len,nx.find_cliques(nx.Graph(sorted(F)))))==8
    M=z['quotient_map'];A=[edges(z[f'edges_part{j}'],n)for j in (1,2)];assert not A[0]&A[1]
    for W in A:rotation(n,W)
    E=A[0]|A[1];assert {edge(M[u],M[v])for u,v in E}==F and len(E)==len(F)
    colour(z['colouring9'],n,9,E);G=z['phase_groups'];assert sorted(G)==sorted([[u for u,v in enumerate(M)if v==w]for w in set(M)if M.count(w)>1])
    for h,c in z['phase_projection'].items():
        if c is not None:colour(c,n,9,E);assert h==''.join(str(int(len({c[u]for u in W})==1))for W in G)
        else:assert h=='1'*len(G)
    print('Verified nested star with',len(S),'old anchors:',n,len(E),list(map(len,A)),'→',N,len(F),'exact ten')

ref=runpy.run_path(str(d.parent/'2026-12-07-residual-hue-rings'/'check.py'))
r=json.loads(gzip.decompress((d/'seven-relay.json.gz').read_bytes()))
ref['verify_ring'](r)
