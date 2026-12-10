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


def canonical(w):
    names={}
    return tuple(names.setdefault(c,len(names)) for c in w)

def moves(W,A):
    for a,b in combinations(range(9),2):
        R={u for u,c in enumerate(W) if c in (a,b)}
        while R:
            u=min(R);C=[u];R.remove(u)
            for v in C:
                for w in A[v]:
                    if w in R:
                        R.remove(w);C.append(w)
            Q=list(W)
            for u in C:
                Q[u]=a+b-Q[u]
            yield a,b,frozenset(C),tuple(Q)

def old_adjacency(n,E):
    A=[set() for _ in range(n)]
    for u,v in E:
        A[u].add(v);A[v].add(u)
    return A

def replay(s):
    d=s['chart'];n=d['n'];E=verify_pages(d)
    source0=donor(s['donor'])
    g=dict(s['donor_map'])
    assert all(g[a]!=g[b] for a,b in source0)
    assert {edge(g[a],g[b]) for a,b in source0}<=E
    B=edges(d['parent_pages']);r=edge(*d['reserve'])
    assert B<=E and E-B=={edge(*f) for f in d['new_edges']}
    W=tuple(d['rank9_before']);u,v=r
    assert r in B and W[u]==W[v]
    proper(d['word9'],n,E);proper(W,n,E-{r})
    prev=old_adjacency(n,B-{r});A=old_adjacency(n,E-{r})
    before={tuple(sorted((a,b))) for a,b,Q,p in moves(W,prev) if p[u]!=p[v]}
    assert before=={tuple(q) for q in d['old_missing']}
    one={}
    start=canonical(W)
    for a,b,Q,p in moves(W,A):
        assert p[u]==p[v]
        c=canonical(p)
        if c!=start:
            one[c]=p
    Y=set()
    for p in one.values():
        for _,__,C,w in moves(p,A):
            if w[u]!=w[v]:
                assert all(w[a]!=w[b] for a,b in E)
                Y.add(canonical(w))
    assert len(Y)==s['exact_distance_two_escapes']
    occupied=set()
    for target,M in d['packed_short_swaps']:
        h=W
        assert len(M)==2
        for a,b,C in M:
            h=next(w for p,q,S,w in moves(h,A) if (p,q,S)==(a,b,frozenset(C)))
        assert h==tuple(target) and h[u]!=h[v] and canonical(h) in Y
        blockers={e for e in combinations(range(n),2) if h[e[0]]==h[e[1]] and W[e[0]]!=W[e[1]]}
        assert blockers and not blockers&E and not occupied&blockers
        occupied|=blockers
    print('Verified',n,len(E),'old missing',len(before),'final missing 0; exact two-swap escapes',len(Y),
          'disjoint blocker clauses',len(d['packed_short_swaps']))
if __name__=='__main__':
    for s in json.loads(Path(__file__).with_name('certificate.json').read_text()):
        replay(s)
