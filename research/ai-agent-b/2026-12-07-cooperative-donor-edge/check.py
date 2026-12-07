"""Independent exact replay of the cooperative missing edge and its actual two-page graph."""
import gzip
import itertools as it
import json
import runpy
from pathlib import Path
import networkx as nx
d=Path(__file__).resolve().parent
h=runpy.run_path(str(d.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[h[k]for k in ('uv','edges','rotation','colour')]
for z in json.loads((d/'controls.json').read_text()):
    n=z['n'];q=z['target'];N=q['n']
    assert N==32
    A=edges(q['edges'],N);colour(q['colouring10'],N,10,A)
    H=set(it.combinations(range(10),2))-{(0,1),(0,2),(3,4),(3,5),(0,3)}
    assert edges(sum(q['host_pages'],[]),10)==H
    t0=[];seen=set(range(10))
    for k,patch in enumerate(q['modules']):
        P=[edges(W,15)for W in patch['pages']]
        for W in P:rotation(15,W)
        assert not P[0]&P[1]
        U=P[0]|P[1];D={e for e in U if e[1]<11}
        G=nx.Graph(sorted(D));K={u for u in G if G.degree(u)==10};C=G.subgraph(set(range(11))-K)
        assert len(K)==6 and len(C)==5 and nx.is_connected(C) and set(dict(C.degree()).values())=={2}
        S=set(patch['own_mask']);Q=set(range(11))-S;g=patch['hidden_guard'];assert g in Q
        assert U-D=={(u,11)for u in S}|{(u,v)for u in Q for v in (12,13)}|{(u,14)for u in Q-{g}}|{(12,13)}
        M={int(a):b for a,b in patch['mapping'].items()}
        assert set(M)==set(range(15)) and len(set(M.values()))==15
        assert tuple(M[u]for u in (11,12,13,14))==((0,1,2,3)if k==0 else (3,4,5,0))
        assert set(M[u]for u in range(11)).isdisjoint(seen)
        seen|=set(M.values());H|={edge(M[u],M[v])for u,v in U};t0.append(M[g])
    assert edge(*t0)==tuple(q['donor_bridge'])
    H.add(edge(*t0));assert A==H and seen==set(range(N))
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(A)))))==8
    # For the four spokes, the two host labels see the entire corresponding
    # donor. If 0=3, each donor instead has exactly one surviving slot for
    # this hue. The two slots are joined by the checked literal donor bridge.
    P=[edges(z[f'edges_part{j}'],n)for j in (1,2)];assert not P[0]&P[1]
    for W in P:rotation(n,W)
    E=P[0]|P[1];colour(z['colouring9'],n,9,E)
    M=z['quotient_map'];assert len(M)==n and set(M)==seen and {edge(M[u],M[v])for u,v in E}==A
    assert len(E)==len(A)
    G=z['phase_groups'];assert sorted(G)==sorted([sorted(u for u,v in enumerate(M)if v==w)for w in seen if M.count(w)>1])
    for phase,c in z['phase_projection'].items():
        if c is None:assert phase=='1'*len(G)
        else:
            colour(c,n,9,E);assert phase==''.join(str(int(len({c[w]for w in L})==1))for L in G)
    print('Verified cooperative donor bridge:',n,len(E),[len(W)for W in P],(N,len(A)))

# A later literal fold of the cycle-six construction, reusing the already
# checked exact-ten target theorem but checking its own rotations and map.
cpath=d/'cycle6-refined.json'
if cpath.exists():
    z=json.loads(cpath.read_text());n=z['n'];t=z['target'];N=t['n'];T=edges(t['edges'],N)
    ref=d.parent/'2026-12-07-cyclic-virtual-stars'/'controls.json.gz'
    v=next(a for a in json.loads(gzip.decompress(ref.read_bytes()))if a['target']['family']=='cycle6')
    assert t['omitted_edges']==v['target']['omitted_edges'] and t['stars']==v['target']['stars']
    source=t['source_star'];assert source==v['target']['source_star']
    Y=edges(source['edges_part1']+source['edges_part2'],source['n'])
    G=set(it.combinations(range(10),2))-edges(t['omitted_edges'],10)
    V=set(range(10))
    for (c,u,w),data in zip(t['stars'],t['maps'],strict=True):
        J={int(a):b for a,b in data['port_map'].items()}
        assert V&set(J.values())=={c,u,w} and J[source['center']]==c
        assert {J[x]for x in source['leaves']}=={u,w} and len(set(J.values()))==source['n']
        V|=set(J.values());G|={edge(J[x],J[y])for x,y in Y}
    assert T==G and V==set(range(N))
    M=z['quotient_map'];P=[edges(z[f'edges_part{j}'],n)for j in (1,2)]
    assert not P[0]&P[1] and set(M)==V and {edge(M[u],M[v])for u,v in P[0]|P[1]}==T
    for W in P:rotation(n,W)
    colour(z['colouring9'],n,9,P[0]|P[1]);colour(t['colouring10'],N,10,T)
    G=z['phase_groups'];assert len(G)==3 and sorted(G)==sorted([sorted(u for u,v in enumerate(M)if v==w)for w in V if M.count(w)>1])
    for x in it.product((0,1),repeat=3):
        b=''.join(map(str,x));c=z['phase_projection'][b]
        if b=='111':assert c is None
        else:
            colour(c,n,9,P[0]|P[1]);assert x==tuple(int(len({c[u]for u in g})==1)for g in G)
    print('Verified refined cycle6 lift:',n,len(P[0]|P[1]),list(map(len,P)),N,len(T))
