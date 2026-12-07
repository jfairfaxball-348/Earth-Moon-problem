import itertools as it
import json
from pathlib import Path
import runpy
import networkx as nx

HERE=Path(__file__).resolve().parent
CHECK=runpy.run_path(str(HERE.parent/'2026-12-07-single-centre-spare-filters'/'check.py'))
edge=CHECK['edge']

def check(f):
    z=json.loads(f.read_text())
    q=z['target']
    P=[set(map(tuple,z['edges_part'+str(j)]))for j in (1,2)]
    n=z['n']
    c=z['colouring9']
    assert not P[0]&P[1] and len(c)==n and set(c)==set(range(9))
    for W in P:
        g=nx.Graph()
        g.add_nodes_from(range(n))
        g.add_edges_from(W)
        ok,embedding=nx.check_planarity(g)
        assert ok
        embedding.check_structure()
        assert all(c[u]!=c[v]for u,v in W)
    M=z['quotient_map']
    E=set(map(tuple,q['edges']))
    assert sorted(set(M))==list(range(q['n'])) and len(set.union(*P))==len(E)
    assert {edge(M[u],M[v])for u,v in set.union(*P)}==E
    t=q['colouring10']
    assert len(t)==q['n'] and set(t)==set(range(10)) and all(t[u]!=t[v]for u,v in E)
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))<9

    D=q['core']
    F=q['frame']
    d=q['core_chromatic']
    k=10-d
    assert q['core_type']=='clique' and len(D)==d
    G=set(it.combinations(D,2))
    h=q['emergency_regulator']
    assert h in D
    u,v=q['emergency_frame_sites']
    b=edge(u,v)
    frame={edge(F[i],F[j])for i,j in q['frame_edges']}
    R=q['frame_blocks']
    assert len(R)==2
    i=0
    for item,x in zip(R,(u,v),strict=True):
        j=i+item['length']
        L=F[i:j]
        assert x in L
        A=[(L.index(s),L.index(t)) for s,t in sorted(frame) if s in L and t in L]
        data=dict(frame_colouring=q['frame_colouring'][i:j],frame_edges=A,ore=item['ore'])
        G|=CHECK['check_frame'](data,L,k)
        i=j
    assert i==len(F)
    G.add(b)
    assert G&frame==frame
    assert {t['centre']for t in q['shells']}==set(F)
    for s in q['shells']:
        R=s['donor']
        v0=s['centre']
        B=set(s['misses'])
        assert B<=set(R)
        A=set(s['active_regulators'])
        deficiency=set(s['escape_regulators'])
        assert deficiency==({h}if v0 in b else set()) and not A&deficiency and A<=set(D)
        G|=CHECK['donor'](R)|{edge(v0,u0)for u0 in set(R)-B}
        G|={edge(v0,u0)for u0 in A}|{edge(u0,w)for u0,w in it.product(set(D)-A-deficiency,B)}
    assert E==G
    c=z['without_emergency_bridge_nine']
    assert len(c)==q['n'] and set(c)==set(range(9)) and c[b[0]]==c[b[1]]
    assert all(c[u0]!=c[v0]for u0,v0 in E-{b})
    print(f.name,n,list(map(len,P)),q['n'],len(E),'bridge',b,'literal nine ablation verified.')

if __name__=='__main__':
    for f in sorted(HERE.glob('control-*.json')):
        check(f)
