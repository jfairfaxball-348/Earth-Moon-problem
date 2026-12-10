"""Standard-library replay for physical phase restrictions on sparse boards."""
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


def check_record(item):
    original=item['parent']
    N=original['n']
    old=verify_pages(original)
    donor0=item['source']
    assert donor(donor0)=={p for p in old if p[1]<donor0['n']}
    p=[]
    for t in donor0['steps']:
        a,b=map(int,t['old_edge'])
        M=dict(t['new_map'])
        q,r=(M[x] for x in t['local_gap'])
        assert len({a,b}&{q,r})==1
        u=next(iter({a,b}-{q,r}));v=next(iter({q,r}-{a,b}))
        assert edge(u,v)==edge(*t['bridge']) and edge(u,v) in old
        p.extend((edge(a,b),edge(q,r)))
    assert len(set(p))==len(p) and not set(p)&old
    modes={tuple(x for pair in word for x in pair)
           for word in product(((0,0),(0,1),(1,0)),repeat=len(p)//2)}
    got=set()
    for pattern,w in item['source_modes']:
        proper(w,N,old)
        S=tuple(w[a]==w[b] for a,b in p)
        assert S==tuple(pattern)
        got.add(S)
    assert got==modes
    t=item['result']
    G=verify_pages(t)
    g=dict(t['fold_map'])
    assert set(g)==set(range(N)) and set(g.values())==set(range(t['n']))
    eq=[(a,b) for a,b,both in t['conditions'] if both]
    neq=[(a,b) for a,b,both in t['conditions'] if not both]
    assert all(edge(a,b) in p for a,b in eq+neq)
    root=list(range(N))
    for a,b in eq:
        x,y=root[a],root[b]
        root=[x if v==y else v for v in root]
    assert all((root[a]==root[b])==(g[a]==g[b]) for a,b in combinations(range(N),2))
    assert G=={edge(g[a],g[b]) for a,b in old|set(neq)}
    passed={S for S in modes if all(S[p.index(edge(a,b))]==both for a,b,both in t['conditions'])}
    assert passed=={tuple(q) for q in t['compatible_modes']}
    proper(t['word9'],t['n'],G)
    for S,w in item['source_modes']:
        if tuple(S) not in passed:
            continue
        word=[None]*t['n']
        for u,c in enumerate(w):
            assert word[g[u]] in (None,c)
            word[g[u]]=c
        proper(word,t['n'],G)
    print('Exact native quotient',t['n'],len(G),'parent modes',len(modes),'surviving',len(passed))

if __name__=='__main__':
    for item in json.loads(Path(__file__).with_name('certificate.json').read_text()):
        check_record(item)
