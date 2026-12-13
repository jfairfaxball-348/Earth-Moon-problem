"""Check compact paired-hue openings from actual false twins."""
from itertools import combinations,product
import json
from pathlib import Path
from rotation_replay import edge,verify_pages
D=json.loads(Path(__file__).with_name("certificate.json").read_text())
def E(Q):return {edge(*e) for e in Q}
def K(V):return set(combinations(sorted(V),2))
def seed(H):
    G=K(range(11))-H;U=set(sum((list(e)for e in G),[]))
    assert H<=K(range(11)) and len(G)==len(U)==5
    assert all(sum(u in e for e in G)==2 for u in U)
    # Complement of a five-cycle on the rim is again a five-cycle.
def donor(s):
    P=E(s['base_pages'][0])|E(s['base_pages'][1]);V=set(range(11));seed(P)
    for d in s['steps']:
        Q=E(d['local_pages'][0])|E(d['local_pages'][1])
        a,b=d['local_gap'];q=edge(a,b);uv=edge(*d['old_edge'])
        assert uv in P and q not in Q
        if d['local_order']==9:assert Q|{q}==K(range(9))
        else:assert d['local_order']==11;seed(Q|{q})
        M=dict(d['new_map']);Z=set(M.values())
        assert set(M)==set(range(d['local_order'])) and len(M)==len(Z)
        x,=V&Z
        assert x in set(uv)&{M[a],M[b]}
        u,=set(uv)-{x};v,={M[a],M[b]}-{x}
        assert edge(u,v)==edge(*d['bridge'])
        P=(P-{uv})|{edge(M[a],M[b])for a,b in Q}|{edge(u,v)};V|=Z
        # Both deleted-edge endpoints would have to agree in any 8-word;
        # their displayed real Hajós bridge therefore prevents an 8-word.
    assert P==E(s['edges_part1'])|E(s['edges_part2']) and len(V)==29 and len(P)==134
    return P

F=donor(D['source'])
for item in D['charts']:
    H=item['chart'];n=H['n'];Z=set.union(*verify_pages(H));v,w=H['actual_twins']
    assert w==n-1 and edge(v,w) not in Z
    A={a if b==v else b for a,b in Z if v in (a,b)}
    B={a if b==w else b for a,b in Z if w in (a,b)}
    assert A==B
    U=E(H['old_pages'][0])|E(H['old_pages'][1])
    assert U=={e for e in Z if w not in e}
    m=item['rank_pullback'];assert len(m)==29 and len(set(m))==n-1
    assert {edge(m[a],m[b])for a,b in F}==U
    u=H['word9'];assert len(u)==n and set(u)==set(range(9))
    assert {a for a in range(n)if u[a]==8}=={v,w}
    assert all(u[a]!=u[b]for a,b in Z)
    # Removing either twin leaves an actual rank-nine copy. Removing both
    # leaves an eight-word by restriction of the displayed paired word.
    print(n,len(Z),'native, paired support',v,w,'layers',list(map(len,H['pages'])))
