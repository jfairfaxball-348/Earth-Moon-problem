"""Independently replay five actual boards and exact colour-mask tables."""
import functools
import itertools as it
import json
from pathlib import Path

def edge(u,v): return (min(u,v), max(u,v))
def edges(items): return {edge(*e) for e in items}
def clique(V): return set(it.combinations(sorted(V),2))
def project(F,m): return {edge(m.get(u,u),m.get(v,v)) for u,v in F}
def collapse(F,groups):
    m={v:g[0] for g in groups for v in g}
    return project(F,m)

def planar(n,F,rotation):
    assert len(rotation)==n
    darts={(u,v) for u,adj in enumerate(rotation) for v in adj}
    assert len(darts)==sum(map(len,rotation))
    assert all(u!=v and (v,u) in darts for u,v in darts)
    assert {edge(u,v) for u,v in darts}==F
    components=set(range(n))
    while components:
        root=components.pop()
        queue=[root]
        for u in queue:
            for v in rotation[u]:
                if v in components:
                    components.remove(v)
                    queue.append(v)
        pending={(u,v) for u in queue for v in rotation[u]}
        m=len(pending)//2
        f=int(m==0)
        while pending:
            first=min(pending)
            u,v=first
            while (u,v) in pending:
                pending.remove((u,v))
                L=rotation[v]
                u,v=v,L[(L.index(u)+1)%len(L)]
            assert (u,v)==first
            f+=1
        assert len(queue)-m+f==2

def proper(E,w,n,k):
    assert len(w)==n and set(w)<=set(range(k))
    assert all(w[u]!=w[v] for u,v in E)

def compact(E):
    V=set(range(11))
    D=clique(V)-E
    T={u for f in D for u in f}
    assert len(T)==len(D)==5 and all(sum(u in f for f in D)==2 for u in T)
    # A simple 2-regular graph on five labels is C5. The complement
    # is again C5, joined here to six universal vertices. Rank is nine.

def component(E,r):
    Q=[r]
    S={r}
    for u in Q:
        for x,y in E:
            v=y if x==u else x if y==u else None
            if v is not None and v not in S:
                Q.append(v)
                S.add(v)
    return S

def donor(d):
    P=list(map(edges,d['base_pages']))
    compact(P[0]|P[1])
    V=set(range(11))
    panels=[V.copy()]
    for s in d['steps']:
        old=edge(*s['old_edge'])
        j=s['active_sheet']
        assert old in P[j] and old not in P[1-j]
        m=dict(s['new_map'])
        n=s['local_order']
        assert set(m)==set(range(n)) and len(set(m.values()))==n
        a,b=s['local_gap']
        gap=edge(a,b)
        Q=list(map(edges,s['local_pages']))
        assert not Q[0]&Q[1] and gap not in Q[0]|Q[1]
        if n==9:
            assert (Q[0]|Q[1]|{gap})==clique(range(9))
            assert len(set(s['next_bridge']))==2 and set(s['next_bridge']).isdisjoint(gap)
            f=edge(*s['next_bridge'])
            assert f in Q[0] and f[1] not in component(Q[0]-{f},f[0])
        else:
            assert n==11 and s['next_bridge'] is None
            compact(Q[0]|Q[1]|{gap})
        W=set(m.values())
        u,=W&V
        assert u in old and u in (m[a],m[b])
        v,=set(old)-{u}
        z,={m[a],m[b]}-{u}
        assert v not in W and edge(v,z)==edge(*s['bridge'])
        P[j].remove(old)
        assert v not in component(P[j],u)
        P=[P[i]|project(Q[i^s['phase']],m) for i in (0,1)]
        P[j].add(edge(v,z))
        V.update(W)
        panels.append(W)
        # Below nine hues, the missing old edge and missing new gap
        # must both have equal ends. The two equalities share u; the
        # new proper edge v-z contradicts the resulting equality.
    E=P[0]|P[1]
    n=d['n']
    assert n==29 and len(E)==134 and not P[0]&P[1] and V==set(range(n))
    assert P==[edges(d['edges_part1']),edges(d['edges_part2'])]
    for L,R in zip(P,d['rotations'],strict=True):planar(n,L,R)
    assert list(map(set,d['panels']))==panels
    assert all(not clique(t)<=E for A in panels for t in it.combinations(A,8))
    # The only edge newly connecting two non-shared parts of a splice
    # cannot belong to a triangle across the splice: neither end is
    # adjacent to u, and no other cross edge exists. Every K8 would
    # have to be contained in a panel, so none survives.
    k=set(d['actual_K7'])
    assert len(k)==7 and clique(k)<=E
    proper(E,d['colouring9'],n,9)
    print(n,len(E),list(map(len,P)),'exact rank nine, clique number seven')
    return E

def main():
    p=Path(__file__).parent
    d=donor(json.loads((p/'donor-29-134.json').read_text()))
    a=json.loads((p/'native-96-and-quotient-84.json').read_text())
    V=[]
    K=set()
    for mm in a['donor_map']:
        m=dict(mm)
        assert set(m)==set(range(29)) and len(set(m.values()))==29
        K.update(project(d,m))
        V.append(set(m.values()))
    X=set(a['common'])
    assert len(V)==3 and len(X)==2 and clique(X)<=K
    assert all(x&y==X for x,y in it.combinations(V,2))
    W=a['omissions']
    assert len(W)==3 and all(len(t)==2 and set(t)<=u-X for t,u in zip(W,V,strict=True))
    C=clique([w[0] for w in W])|clique([w[1] for w in W])
    assert len(C)==6 and not C&K and C==edges(a['parity_links'])
    joined=set.union(*V)
    O=joined-set(it.chain.from_iterable(W))
    t=a['exact_target']
    n=t['n']
    E=edges(t['edges'])
    r,=set(range(n))-joined
    assert n==84 and len(E)==483 and n-1==r
    assert K|C|{edge(r,v) for v in O}==E
    proper(E,t['ten'],n,10)
    # A putative proper nine-word uses all nine hues in each donor.
    # The apex hue must therefore occur in each separate residual
    # pair. Select one position (0 or 1) per pair. Two of the three
    # positions are identical and those vertices have a literal edge.
    assert all(any(edge(v,w) in C for v,w in it.combinations(z,2)) for z in it.product(*W))
    for i,j in it.combinations(range(3),2):
        assert any(edge(u,v) not in C for u,v in it.product(W[i],W[j]))
    # In the body every cross-donor clique has at most one private
    # vertex per donor, plus the two common labels: size <=5.
    # The donors contain no K8, so adding the apex cannot create K9.
    L=edges(a['edges'])
    Q=list(map(edges,[a['edges_part1'],a['edges_part2']]))
    v=a['n']
    assert v==96 and len(L)==483 and not Q[0]&Q[1] and Q[0]|Q[1]==L
    for F,R in zip(Q,a['rotations'],strict=True):planar(v,F,R)
    prob=set(a['all_probe_labels'])
    assert prob==set(range(v))-joined and len(prob)==13
    assert {u for u in joined if any(edge(u,w) in L for w in prob)}==O
    assert {f for f in L if set(f)<=joined}==K|C
    assert not clique(prob)&L
    assert project(L,{q:r for q in prob})==E
    proper(L,a['nine'],v,9)
    print(v,len(L),list(map(len,Q)),'native exact rank nine')
    print(n,len(E),'exact rank ten, K9-free; see independent end-cut verdict')

if __name__=='__main__': main()
