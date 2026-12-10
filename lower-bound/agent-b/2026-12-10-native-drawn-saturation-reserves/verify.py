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
    d=s['chart'];n=d['n'];t=n-1;E=verify_pages(d)
    G=donor(s['donor']);x,y=d['reserve'];S=set(d['views'])
    assert y==t and {p for p in E if p[1]<t}==G
    assert {p for p in E if p[1]==t}=={(u,t) for u in S|{x}}
    assert {edge(x,u) for u in S}<=G
    proper(d['word9'],n,E)
    r=edge(x,t);W=tuple(d['rank9_before'])
    proper(W,n,E-{r})
    assert W[x]==W[t] and len({W[u] for u in S})==8
    A=old_adjacency(n,E-{r})
    first={}
    for _,__,___,w in moves(W,A):
        assert w[x]==w[t]
        if canonical(w)!=canonical(W):
            first[canonical(w)]=w
    escape={canonical(w) for p in first.values() for _,__,___,w in moves(p,A) if w[x]!=w[t]}
    assert len(escape)==s['short_escapes']
    # Relabel the full proper nine-colouring so that the two reserve endpoints
    # use 0 and 1. Its restriction witnesses the exact projected equality
    # condition's failure, rather than relying on a count of missing edges.
    w=d['word9'];rho={w[x]:0,w[t]:1}
    rho.update(zip(sorted(set(range(9))-set(rho)),range(2,9)))
    z=[rho[c] for c in w[:-1]]
    proper(z,t,G)
    assert z[x]==0 and all(z[u]!=1 for u in S)
    print('actual drawn reserve',n,len(E),len(S),'support, immediate escapes 0, exact two-swap escapes',len(escape))
if __name__=='__main__':
    for d in json.loads(Path(__file__).with_name('certificate.json').read_text()):replay(d)
