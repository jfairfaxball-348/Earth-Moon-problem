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

def check_path(d,E,old):
    assert d['n']==old+3
    u,v,w=range(old,old+3)
    r=edge(*d['reserve'])
    assert r==edge(v,w)
    assert {f for f in E if f[0]>=old}=={edge(u,v),edge(v,w)}
    W=d['rank9_before']
    proper(W,d['n'],E-{r})
    assert W[v]==W[w]
    lists=[set(range(9))-{W[a] for a in range(old) if edge(a,p) in E} for p in (u,v,w)]
    assert lists==[set(x) for x in d['lists']]
    assert [len(s) for s in lists]==[1,2,1]
    left,middle,right=lists
    assert left.isdisjoint(right) and left|right==middle
    assert all(a==b or b==c for a,b,c in product(*lists))
    assert any(edge(u,v) in p and edge(v,w) not in p or edge(v,w) in p and edge(u,v) not in p
               for p in [{tuple(f) for f in S} for S in d['pages']])

def run():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    donors={k:donor(v) for k,v in D['donors'].items()}
    cnt={}
    for d in D['charts']:
        E=verify_pages(d)
        src=D['donors'][d['source']]; n0=src['n']; n=d['n']
        assert {f for f in E if f[1]<n0}==donors[d['source']]
        assert (n-n0)%3==0
        P=[{edge(*f) for f in q} for q in d['pages']]
        for head in range(n0,n,3):
            x,y,z=range(head,head+3)
            assert {f for f in E if head<=f[0]<f[1]<=z}=={edge(x,y),edge(y,z)}
            assert any(edge(x,y) in S and edge(y,z) not in S for S in P)
            assert [sum(edge(v,p) in E for v in range(head)) for p in (x,y,z)]==[8,7,8]
        proper(d['word9'],n,E)
        check_path(d,E,n-3)
        if 'cross_edges' in d:
            assert d['parent_order']==n-3
            cross={f for f in E if n0<=f[0]<n-3<=f[1]}
            assert cross=={edge(*f) for f in d['cross_edges']}
            assert cross
        cnt[n,len(E)]=cnt.get((n,len(E)),0)+1
    print('Verified sparse Hajós donors, ordinary rank nine, and last split-sheet critical paths:',cnt)

if __name__=='__main__':
    run()
