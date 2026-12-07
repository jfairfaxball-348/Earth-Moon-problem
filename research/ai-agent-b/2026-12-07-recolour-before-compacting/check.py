"""Verify colour-safe target identifications and regenerate each exact edge image."""
import json
import itertools as it
import runpy
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
b=runpy.run_path(str(p.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[b[k]for k in ('uv','edges','rotation','colour')]
already=set()
for name,source in json.loads((p/'sources.json').read_text()).items():
    s=p.parent/source
    if s.parent not in already:
        runpy.run_path(str(s.parent/'check.py'));already.add(s.parent)
    old=json.loads(s.read_text())['target'];z=json.loads((p/name).read_text());q=z['target']
    n=z['n'];N=q['n'];R=z['base_exact_target'];n0=R['n'];F=edges(R['edges'],n0);C=R['colouring10']
    assert F==edges(old['edges'],n0);colour(C,n0,10,F)
    M=list(range(n0));m=n0
    assert any('changed_upper_before_merge' in x for x in z['compaction_steps'])
    for x in z['compaction_steps']:
        if 'changed_upper_before_merge' in x:
            C=x['changed_upper_before_merge']
            colour(C,m,10,F)
        u,v=x['pair'];assert u<v and C[u]==C[v]and x['previous_target_order']==m
        Y=[j-int(j>v)for j in range(m)];Y[v]=Y[u]
        F1={edge(Y[u],Y[v])for u,v in F};assert len(F)-len(F1)==x['dropped_duplicate_images']
        F=F1;M=[Y[u]for u in M];C=[c for j,c in enumerate(C)if j!=v];m-=1
        colour(C,m,10,F)
    assert m==N and M==z['base_to_new'] and F==edges(q['edges'],N) and C==q['colouring10']
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(F)))))<=8
    # A proper nine-colouring here would pull back through every copy
    # identification to the already verified exact-ten source.
    A=[edges(z[f'edges_part{j}'],n)for j in (1,2)];assert not A[0]&A[1]
    for W in A:rotation(n,W)
    E=A[0]|A[1];M=z['quotient_map'];assert len(M)==n and set(M)==set(range(N))
    assert len(E)==len(F)and {edge(M[u],M[v])for u,v in E}==F
    colour(z['colouring9'],n,9,E)
    print('Verified',n0,'→',N,'target labels,',len(F),'edges and actual',n,list(map(len,A)))
