"""Replay the a five-colour demand frame on only four spare hues."""
import itertools as it
import json
import runpy
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
b=runpy.run_path(str(p.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[b[k]for k in ('uv','edges','rotation','colour')]
for f in sorted(p.glob('actual-overlap-spare-*.json')):
    z=json.loads(f.read_text());q=z['target'];d=q['core_n'];N=q['n'];m=q['cycle_length'];D=edges(q['core_edges'],d)
    assert m==7 and d==5 and q['core_chromatic']==5
    assert D==set(it.combinations(range(d),2))
    colour(q['core_colouring7'],d,5,D)
    G=set(range(d));F=set(D);shell_choices=[]
    for X in q['shells']:
        A=X['shell'];assert len(A)==10 and len(set(A))==10 and G.isdisjoint(A);G.update(A)
        flags=[tuple(e)for e in X['flags']]
        om={(A[0],A[1]),(A[1],A[2]),(A[2],A[3])}
        if q['local_type']==4:om.add((A[0],A[3]))
        assert set(flags)==om and len(om)==q['local_type']
        F|=set(it.combinations(A,2))-om
        L=[set(W)for W in X['core_covers']];S=set(X['cross_cover'])
        assert all(len(W)==2 and W<=set(A[:4]) and all(W.intersection(e)for e in flags)for W in L+[S])
        assert len(L)==d;shell_choices.append(S)
        F|={edge(u,v)for u,W in enumerate(L)for v in W}
    assert len(shell_choices)==m and G==set(range(N))
    K={(0,1)}|{(i,j)for i in (0,1)for j in range(2,7)}|{edge(i,i-1 if i>2 else 6)for i in range(2,7)}
    assert K==set(map(tuple,q['frame_edges']))
    X={edge(u,v)for i,j in K for u,v in it.product(shell_choices[i],shell_choices[j])}
    assert len(X)==4*len(K) and X==edges(q['cycle_cross_edges'],N)
    F|=X;assert F==edges(q['edges'],N)
    # Each ten-label shell must repeat on some marked pair. Those
    # contacts forbid every regulator hue and each cross cover
    # touches this pair. Any choice across a cycle adjacency has
    # a cross edge. The frame is K2 joined to an odd 5-cycle, so five
    # spare hues are necessary.
    colour(q['colouring10'],N,10,F)
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(F)))))<=8
    n=z['n'];A=[edges(z[f'edges_part{i}'],n)for i in (1,2)];assert not A[0]&A[1]
    for W in A:rotation(n,W)
    E=A[0]|A[1];M=z['quotient_map'];assert len(M)==n and set(M)==set(range(N))
    assert len(E)==len(F)and {edge(M[u],M[v])for u,v in E}==F
    colour(z['colouring9'],n,9,E)
    print('Verified',m,'shells:',n,len(E),list(map(len,A)),'→',N,len(F),'exact ten; omitted shell edges',q['local_type'])
