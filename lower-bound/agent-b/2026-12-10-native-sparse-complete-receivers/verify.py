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

def replay(d):
    row=d['chart'];n=row['n'];m=row['old_order'];Q=set(row['clique_receiver'])
    assert Q==set(range(m,n))
    F=verify_pages(row);G=donor(d['donor']);g=dict(d['donor_map'])
    assert {edge(g[a],g[b]) for a,b in G}<=F
    proper(row['word9'],n,F)
    r=edge(*row['reserve']);W=row['rank9_before']
    assert r in F and W[r[0]]==W[r[1]]
    proper(W,n,F-{r})
    K={f for f in F if set(f)<=Q}
    assert K==set(combinations(sorted(Q),2))
    B=set(row['excluded_hues']);L=sorted(set(range(9))-B)
    assert len(B)==10-len(Q) and len(L)==len(Q)-1
    E={f for f in F if f[1] in Q and f[0] not in Q}
    for u in Q:
        S=[W[v] for v in range(m) if edge(u,v) in E]
        assert set(S)==B and len(S)==len(B)
    # Whole receiver is not list-colourable. After deleting one seat,
    # distinct L-hues colour every remaining private vertex. After
    # deleting one receiver edge, replay the explicit local repair.
    for a,b in K:
        w=W[:m]+[None]*len(Q)
        w[a]=w[b]=L[0]
        for u,c in zip(sorted(Q-{a,b}),L[1:],strict=True):
            w[u]=c
        proper(w,n,F-{(a,b)})
    for a,b in E:
        w=W[:m]+[None]*len(Q)
        w[b]=W[a]
        for u,c in zip(sorted(Q-{b}),L,strict=True):
            w[u]=c
        proper(w,n,F-{(a,b)})
    print('actual complete receiver',n,len(F),len(Q),len(E|K),'all receiver edges essential in marked mode')

if __name__=='__main__':
    for d in json.loads(Path(__file__).with_name('certificate.json').read_text()):replay(d)
