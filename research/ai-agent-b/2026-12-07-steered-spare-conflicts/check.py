"""Check arbitrary endpoint steering, exact palette lower and eight full ablations."""
import itertools as it
import json
import runpy
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
h=runpy.run_path(str(p.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[h[e]for e in ('uv','edges','rotation','colour')]
for f in sorted(p.glob('actual-endpoint-steered-*.json')):
    z=json.loads(f.read_text());q=z['target'];n,N=z['n'],q['n'];E=edges(q['edges'],N);A=set(q['spare_core'])
    assert len(A)==8 and set(it.combinations(sorted(A),2))<=E
    flags=[tuple(w)for w in q['flags']];D=q['demands'];dd={edge(*w)for w in D}
    R=set().union(*map(set,flags));assert len(R)==2*len(flags) and not R&A
    assert len(set().union(*map(set,D)))==len(flags)==2*len(D)
    assert all(all(any(edge(u,v)in E for v in f1)for u in A)for f1 in flags)
    assert all(tuple(w)not in E for w in flags)
    for t in q['positive_maps']:
        a,b=t['phase_pair']
        assert t['type']==0 and edge(a,b) in dd
        W=set(t['map'].values());assert len(W)==10 and W&R==set(flags[a]+flags[b])
        assert set(it.combinations(sorted(W),2))-{flags[a],flags[b]}<=E
    p0=edges(q['original_base'],N);new={}
    for (i,j),(u,v) in q['chosen_cross_links']:
        assert (i,j)not in dd and edge(u,v) in E-p0
        assert set((u,v)) in [set((a,b))for a,b in it.product(flags[i],flags[j])]
        assert (i,j)not in new;new[i,j]=(u,v)
    assert set(new.values())==E-p0
    assert all(any(edge(u,v)in new for u,v in it.combinations(c,2))for c in it.product(*D))
    # Any positive tile needs one equal flag. All equal flags must use
    # the unique ninth hue left by the common K8, at either endpoint.
    # Every possible selection uses a routed conflicting pair.
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==8
    colour(q['colouring10'],N,10,E)
    P=[edges(z[f'edges_part{j}'],n)for j in (1,2)];assert not P[0]&P[1]
    for W in P:rotation(n,W)
    M=z['quotient_map'];F=P[0]|P[1]
    assert len(M)==n and set(M)==set(range(N)) and {edge(M[u],M[v])for u,v in F}==E and len(F)==len(E)
    colour(z['colouring9'],n,9,F)
    assert {tuple(w['removed'])for w in z['ablations']}==set(new.values())
    for a in z['ablations']:
        y=tuple(a['removed']);c=a['colouring9'];colour(c,N,9,E-{y})
        assert len({c[u]for i in a['original_flags']for u in flags[i]})==1
    print('Verified',len(D),'demands:',n,len(F),list(map(len,P)),'→',N,len(E),'exact ten;',len(new),'reroutable essential links')
