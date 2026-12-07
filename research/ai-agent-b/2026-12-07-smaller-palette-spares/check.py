"""Verify exact spare counts, both explicit colourings, and both physical pages."""
import itertools as it
import json
import runpy
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
b=runpy.run_path(str(p.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[b[k]for k in ('uv','edges','rotation','colour')]
def fundamental_donor(k):
    d=k+2
    return {e for e in it.combinations(range(d),2)if e[0]<k-3 or (e[1]-e[0])%5 in (1,4)}
for f in sorted(p.glob('actual-spare-capacity-*.json')):
    z=json.loads(f.read_text());q=z['target'];N=q['n'];c=q['colouring10']
    k=q['donor_chromatic'];r=q['host_alpha'];h=q['host_n'];d=q['donor_n']
    D=edges(q['donor_edges'],d);b=q['donor_build'];H=edges(q['host_edges'],h);W=edges(q['omitted_host_edges'],h)
    assert H|W==set(it.combinations(range(h),2)) and not H&W and h+d==N
    if b['style']==0:
        assert k==d and D==set(it.combinations(range(k),2))
    elif b['style']==1:
        assert d==k+2 and D==fundamental_donor(k)
    else:
        assert b['style']==2 and d==2*(k+2)-1
        A,B=[{int(u):v for u,v in W.items()}for W in b['pieces']]
        assert set(A)==set(B)==set(range(k+2)) and set(A.values())&set(B.values())=={A[0]} and A[0]==B[0]
        assert len(set(A.values()))==len(set(B.values()))==k+2
        u,v=b['removed'];assert u==0 and (u,v)in fundamental_donor(k)
        D0=fundamental_donor(k)-{(u,v)}
        assert {edge(J[s],J[t])for J in (A,B)for s,t in D0}|{edge(A[v],B[v])}==D
        # The missing-edge endpoints agree in any (k-1)-colouring of
        # each piece, so the joined endpoint edge forbids (k-1).
    colour(q['donor_colour_word'],d,k,D)
    assert len(set(q['donor_colour_word']))==k
    G0=nx.Graph();G0.add_nodes_from(range(h));G0.add_edges_from(W)
    assert max(map(len,nx.find_cliques(G0)))<=r
    C=set(q['ordinary_centres']);U=edges(q['ordinary_nonedges'],h);R=edges(q['marked_nonedges'],h)
    assert W==R|U and not R&U and all(set(e)&C for e in U)
    t=len(C);assert not t or r==2
    assert h==10+(r-1)*(9-k)+t
    J=[set(w)for w in q['nonneighbour_sets']];assert len(J)==d and all(A<=set(range(h))for A in J)
    assert all(not any(u in A and v in A for u,v in R)for A in J)
    F=H|{(h+u,h+v)for u,v in D}|{(u,h+j)for j,A in enumerate(J)for u in set(range(h))-A}
    assert F==edges(q['edges'],N)
    # Repeat on a marked pair forces the hue outside the donor palette.
    # For t=0 this gives k+r(9-k) <= h-1 labels maximum. With r=2
    # the unmarked repeats are disjoint pairs meeting t distinct centres,
    # so at most t of them can use a hue present on the donor.
    assert (k+r*(9-k)+t)==h-1
    colour(c,N,10,F);assert len(set(c))==10
    G=nx.Graph(sorted(F));assert max(map(len,nx.find_cliques(G)))<=8
    n=z['n'];P=[edges(z[f'edges_part{i}'],n)for i in (1,2)];assert not P[0]&P[1]
    for B in P:rotation(n,B)
    E=P[0]|P[1];M=z['quotient_map'];assert len(M)==n and set(M)==set(range(N))
    assert {edge(M[u],M[v])for u,v in E}==F and len(E)==len(F)
    colour(z['colouring9'],n,9,E)
    print('Verified donor',k,'ordinary centres',t,'physical',n,len(E),list(map(len,P)),'→',N,len(F),'exact ten')
