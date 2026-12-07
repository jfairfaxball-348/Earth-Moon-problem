"""Replay the mixed nine-palette peer bridge and all six literal ablations."""
import itertools as it
import json
import runpy
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent;h=runpy.run_path(str(p.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[h[e]for e in ('uv','edges','rotation','colour')]
D12=json.loads((p.parent/'2026-12-07-diamond-palette-donor'/'donor-12.json').read_text())
D=edges(D12['edges_part1'],12)|edges(D12['edges_part2'],12)
H={(0,1),(0,2),(0,4),(0,5),(1,2),(1,3),(2,3),(3,6),(4,5),(4,6),(5,6)}
assert D==H|{(u,v)for u,v in it.combinations(range(12),2)if v>=7}
for f in sorted(p.glob('peer-*.json')):
    z=json.loads(f.read_text());q=z['target'];n,N=z['n'],q['n']
    F=edges(q['edges'],N);M=z['quotient_map'];P=[edges(z[f'edges_part{j}'],n)for j in (1,2)]
    assert not P[0]&P[1]and len(M)==n and set(M)==set(range(N))
    for W in P:rotation(n,W)
    E=P[0]|P[1];colour(z['colouring9'],n,9,E)
    assert {edge(M[u],M[v])for u,v in E}==F and len(E)==len(F)
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(F)))))==8
    colour(q['colouring10'],N,10,F)
    miss={(0,1),(0,2),(1,2),(0,3)}
    assert {e for e in F if e[1]<10}==set(it.combinations(range(10),2))-miss
    X={int(u):v for u,v in q['agent_a_unchanged_map'].items()}
    sets={};S=set()
    for w in q['diamond_module_metadata']:
        u=w['center'];i,j=w['peers'];assert u not in sets
        J={int(u):v for u,v in w['map'].items()};A=[edges(W,15)for W in w['pages']]
        assert set(J)==set(range(15)) and len(set(J.values()))==15 and [J[x]for x in (12,13,14)]==[u,i,j]
        assert not A[0]&A[1]
        for a in A:rotation(15,a)
        assert D=={e for e in A[0]|A[1] if e[1]<12}
        assert {edge(J[v],J[w])for v,w in A[0]|A[1]}<=F
        assert [J[x]for x in w['local_guards']]==w['guards']
        sets[u]={J[v]for v in range(12)};S|=sets[u]
    for u in set(range(3))-sets.keys():
        B={X[v]for v in range(10+11*u,21+11*u)};sets[u]=B
        G=nx.Graph([e for e in F if set(e)<=B]);A={v for v in B if G.degree(v)==10};C=G.subgraph(B-A)
        assert len(A)==6 and len(C)==5 and nx.is_connected(C) and set(dict(C.degree()).values())=={2}
    assert set.union(*sets.values())==set(range(10,N))and sum(map(len,sets.values()))==N-10
    used=set()
    for u,v,a,b in q['guard_bridges']:
        used.add((u,v));l=edge(a,b);assert l in F
        assert (u,v) in miss and {(a,b)} <= set(it.product(sets[u],sets[v]))
        for x,g in ((u,a),(v,b)):
            assert {y for y in sets[x] if not any(edge(w,y)in F for w in (u,v))}=={g}
        word=z['bridge_ablations'][str((u,v))]
        assert tuple(word['edge'])==l
        c=word['colouring9'];colour(c,N,9,F-{l});assert len({c[w]for w in (u,v,a,b)})==1
    assert used=={(0,1),(0,2),(1,2)}
    assert all(any(edge(u,w)in F for u in (0,3))for w in sets[0])
    # In nine colours all donor hues occur; equal centres would have to
    # place their common hue at each unique hidden guard, contrary to the
    # literal bridge. The fourth missing host edge sees an entire donor.
    print('Verified',len(S)//12,'diamond bodies:',n,len(E),list(map(len,P)),'→',N,len(F),'exact ten, three individually necessary bridges')
