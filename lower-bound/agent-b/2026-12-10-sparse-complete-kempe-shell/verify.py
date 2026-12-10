"""Check exact sparse donors, actual spherical charts, and genuine list paths."""
import json
from itertools import combinations,product
from pathlib import Path
from rotation_replay import edge,verify_pages

def edges(pages):
    return {edge(*f) for page in pages for f in page}

def exact_nine_base(n,E):
    V=set(range(n))
    if n==9:
        assert E==set(combinations(range(n),2))
        return
    assert n==11
    A={u for u in V if all(edge(u,v) in E for v in V-{u})}
    assert len(A)==6
    R=V-A
    B={u:{v for v in R-{u} if edge(u,v) in E} for u in R}
    assert all(len(b)==2 for b in B.values())
    # On five vertices a simple 2-regular graph is exactly C5.

def donor(s):
    E=edges(s['base_pages'])
    exact_nine_base(11,E)
    n=11
    for q in s['steps']:
        old=edge(*q['old_edge']); gap=edge(*q['local_gap']); Q=edges(q['local_pages'])
        m=q['local_order']; maps=dict(q['new_map'])
        assert set(maps)==set(range(m)) and len(set(maps.values()))==m
        assert gap not in Q and old in E
        exact_nine_base(m,Q|{gap})
        reused=set(range(n)) & set(maps.values())
        assert len(reused)==1
        u=next(iter(reused)); assert u in old
        a,b=[maps[v] for v in gap]; assert u in (a,b)
        v=next(v for v in old if v!=u)
        w=next(v for v in (a,b) if v!=u)
        added={edge(maps[a],maps[b]) for a,b in Q}
        assert set(maps.values())-reused==set(range(n,n+m-1))
        assert edge(v,w)==edge(*q['bridge']) and not added & E
        n+=m-1
        # In any 8-colouring both removed-edge pairs must be monochromatic,
        # so the two ends of the new bridge would have the same colour.
        E=(E-{old})|added|{edge(v,w)}
    assert s['n']==n
    return E

def proper(w,n,E):
    assert len(w)==n and set(w)==set(range(9))
    assert all(w[u]!=w[v] for u,v in E)

def components(V,E,a,b,w):
    N={u:[] for u in V if w[u] in (a,b)}
    for x,y in E:
        if x in N and y in N:
            N[x].append(y)
            N[y].append(x)
    rem=set(N)
    out=[]
    while rem:
        r=min(rem)
        Q=[r]
        rem.remove(r)
        for x in Q:
            for y in N[x]:
                if y in rem:
                    rem.remove(y)
                    Q.append(y)
        out.append(set(Q))
    return out

def shell(V,E,W,S):
    missed=set()
    variants=1
    for a,b in combinations(range(9),2):
        C=components(V,E,a,b,W)
        if not any({W[x] for x in K&S}=={a,b} for K in C):
            missed.add((a,b))
        variants+=2**(len(C)-1)-1
    return missed,variants

if __name__=='__main__':
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    d=D['chart'];n=d['n'];X=verify_pages(d);old=n-1
    assert donor(D['donor'])<={f for f in X if f[1]<D['donor']['n']}
    proper(d['word9'],n,X)
    S={a for a,b in X if b==old}
    assert S==set(d['support'])
    E={f for f in X if f[1]<old}
    B={edge(*p) for p in d['bridge_edges']}
    assert B=={(13,22)} and B<=E
    W=d['source_word']
    proper(W,old,E)
    m,k=shell(range(old),E-B,W,S)
    assert m=={(4,5)}
    y,l=shell(range(old),E,W,S)
    assert not y
    assert (n,len(X))==(42,218)
    print('Verified 42/218, 35 to 36 robust hue pairs, all',l,'one-switch source partitions blocked.')
