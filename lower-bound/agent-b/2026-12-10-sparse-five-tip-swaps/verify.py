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

def receives(lists,E,sites):
    for values in product(*(lists[v] for v in sites)):
        w=dict(zip(sites,values))
        if all(w[a]!=w[b] for a,b in E if a in w and b in w):
            return True
    return False

def check_receiver(d,src):
    F=verify_pages(d)
    n=d['n']
    assert {f for f in F if f[1]<src['n']}==donor(src)
    proper(d['word9'],n,F)
    r=edge(*d['reserve'])
    assert r in F
    B=d['rank9_before']
    proper(B,n,F-{r})
    assert B[r[0]]==B[r[1]]
    if 'tip_hues' in d:
        n0=d['marker_n'];u,v=d['fixed_end'],d['variable_end'];H=dict(d['tip_hues'])
        S=[u,v,*H]
        assert set(S)==set(range(n0,n))
        a=d['fixed_hue']
        expected={u:{a},v:set(H.values()),**{w:{a,b} for w,b in H.items()}}
        assert a not in H.values() and len(set(H.values()))==len(H)
        assert {f for f in F if f[0]>=n0}=={edge(u,w) for w in H}|{edge(v,w) for w in H}
        assert B[:n0]==d['marker_word']
        previous=edges(d['parent_pages'])
        removed={edge(*f) for f in d['removed']}
        assert removed<=previous
        assert r==edge(v,n-1) and n-1 in H
        assert removed=={edge(v,w) for w in range(n0) if B[w]==H[n-1] and edge(v,w) in previous}
        assert {f for f in F if f[1]<n-1}==previous-removed
        assert len(F-previous)==9
        k=len(H)
    else:
        n0=d['parent_source_order'];S=d['ordered_receivers']
        assert set(S)==set(range(n0,n)) and len(S)==6
        x,y,z,w,a,b=S
        expect_edges={edge(r,s) for r,s in [(x,y),(y,z),(z,w),(a,x),(a,w),(b,x),(b,w)]}
        assert {f for f in F if f[0]>=n0}==expect_edges
        expected={u:set(L) for u,L in zip(S,d['lists'])}
        Parent={edge(*f) for f in d['before_native_edges']}
        assert Parent-{edge(*f) for f in d['removed']}|{edge(*f) for f in d['added']}==F
        k='theta'
    L={u:set(range(9))-{B[v] for v in range(n0) if edge(u,v) in F} for u in S}
    assert L==expected
    R={f for f in F if f[0]>=n0}
    assert not receives(L,R,S)
    assert all(receives(L,R,[v for v in S if v!=u]) for u in S)
    print('Verified genuine conditional receiver',k,n,len(F),'ordinary nine still extends')

def verify_swaps(d,old,s):
    E=verify_pages(old)
    proper(old['word9'],old['n'],E)
    assert d['n']==old['n']+1
    assert old['marker_word']==d['marker_word']
    assert old['fixed_hue']==d['fixed_hue']
    assert old['fixed_end']==d['fixed_end'] and old['variable_end']==d['variable_end']
    assert dict(old['tip_hues'])=={v:c for v,c in d['tip_hues'] if v<old['n']}
    assert {f for f in E if f[1]<s['n']}==donor(s)
    X=E.copy()
    for prev,new in d['hue_preserving_rep_moves']:
        a,r=prev; b,t=new
        assert r==t and a<d['marker_n']<=r and b<d['marker_n']
        assert d['marker_word'][a]==d['marker_word'][b]
        assert edge(a,r) in X and edge(b,r) not in X
        X.remove(edge(a,r))
        X.add(edge(b,r))
    assert X==edges(d['parent_pages'])
    print('Verified',len(d['hue_preserving_rep_moves']),'literal same-hue representative swaps')

if __name__=='__main__':
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for d in D['charts']:
        s=D['donors'][d['source']]
        verify_swaps(d,D['original_parent'],s)
        check_receiver(d,s)
