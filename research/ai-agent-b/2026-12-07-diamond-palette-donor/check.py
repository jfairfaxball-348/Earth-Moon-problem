"""Replay the joined four-colour diamond core and its physical palette donor."""
import itertools as it
import json
import runpy
from pathlib import Path
import networkx as nx
d=Path(__file__).resolve().parent
base=runpy.run_path(str(d.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[base[x]for x in ('uv','edges','rotation','colour')]
H0={(0,1),(0,2),(1,2),(1,3),(2,3),(0,4),(0,5),(4,5),(4,6),(5,6),(3,6)}
for f in sorted(d.glob('donor-*.json')):
    z=json.loads(f.read_text());n=z['n'];t=z['source']
    if 'double_bags' in t:
        m=10;bags=[tuple(B)for B in t['double_bags']]
        assert bags==[(2*k,2*k+1)for k in range(5)]
        H=set(bags)|{edge(u,v)for k in range(5)for u,v in it.product(bags[k],bags[(k+1)%5])}
        assert H==edges(t['core_edges'],m)
        G=nx.Graph(sorted(H))
        assert not any(all(edge(u,v)not in H for u,v in it.combinations(T,2))for T in it.combinations(range(10),3))
        # Ten vertices at most two per colour need five hues; the four
        # joined vertices add four different hues.
        P=[edges(z[f'edges_part{i}'],n)for i in (1,2)];assert not P[0]&P[1]
        for W in P:rotation(n,W)
        E=H|set(it.product(range(m),range(m,n)))|set(it.combinations(range(m,n),2))
        assert n==14 and len(E)==71 and E==P[0]|P[1]
        colour(z['colouring9'],n,9,E);print('Verified double-pentagon donor:',n,len(E),list(map(len,P)))
        continue
    m=t['nH'];H=edges(t['H'],m)
    if m==7:
        assert H==H0
    else:
        a,b=t['hajos_ports'];u,v=t['removed_spoke'];assert edge(u,v)==edge(a,b)and edge(u,v)in H0
        K=[a,7,8,9];assert H==H0-{edge(u,v)}|{edge(K[i],K[j])for i,j in it.combinations(range(4),2)if (i,j)!=(0,1)}|{edge(b,7)}
    # Each diamond forces its opposite endpoints to agree if it has only
    # three colours. The opposed edge excludes a 3-colouring of H0.
    # Deleting an edge of H0 and imposing endpoint difference recovers
    # H0; the new split K4 forces that difference in a 3-colouring.
    P=[edges(z[f'edges_part{i}'],n)for i in (1,2)];assert not P[0]&P[1]
    for W in P:rotation(n,W)
    E=H|set(it.product(range(m),range(m,n)))|set(it.combinations(range(m,n),2))
    assert n==m+5 and E==P[0]|P[1]
    colour(z['colouring9'],n,9,E)
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==8
    print('Verified alternative nine-colour donor:',n,len(E),list(map(len,P)))
for f in sorted(d.glob('positive-*.json')):
    z=json.loads(f.read_text());n=z['n'];v=z['virtual_donor'];B=json.loads((d/'donor-12.json').read_text())
    Q=[edges(v[f'edges_part{i}'],v['n'])for i in (1,2)];assert not Q[0]&Q[1]
    for W in Q:rotation(v['n'],W)
    X=Q[0]|Q[1];G={e for e in X if e[1]<12};assert G==edges(B['edges_part1']+B['edges_part2'],12)
    a,b=v['guards'];assert {a,b}=={12,13}and (12,13)not in X
    assert all(edge(u,a)in X or edge(u,b)in X for u in range(12))
    colour(v['colouring9'],v['n'],9,X)
    h=z['host'];J={int(k):v for k,v in z['host_map'].items()}
    V=[tuple(e)for e in h['flags']];i=h['seam_index']
    assert {J[u]for u in V[i]}=={a,b}and set(J.values())&set(range(14))=={a,b}
    W=[edges(e,10)for e in h['pages']]
    assert W[0]|W[1]==set(it.combinations(range(10),2))-set(V)
    E=[edges(z[f'edges_part{j}'],n)for j in (1,2)];assert not E[0]&E[1]
    for R in E:rotation(n,R)
    assert E[0]|E[1]==X|{edge(J[u],J[v])for R in W for u,v in R}
    U=[edge(J[u],J[v])for j,(u,v)in enumerate(V)if j!=i]
    assert U==list(map(tuple,z['terminal_pairs']))
    assert set(z['phase_projection'])=={'01','10','11'}
    for s,c in z['phase_projection'].items():
        colour(c,n,9,E[0]|E[1])
        assert s==''.join(str(int(c[u]==c[v]))for u,v in U)
    # The seam differs because its two terminals jointly see the full
    # palette donor. If the other two pairs also differ, the ten host
    # labels need ten hues. Hence the missing 00 phase is impossible.
    print('Verified actual diamond-backed positive gate:',n,len(E[0]|E[1]),list(map(len,E)))
