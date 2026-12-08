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
    assert n==21+8*(len(d['steps'])-1) and len(E)==99+35*(len(d['steps'])-1) and not P[0]&P[1] and V==set(range(n))
    assert P==[edges(d['edges_part1']),edges(d['edges_part2'])]
    for L,R in zip(P,d['rotations'],strict=True):planar(n,L,R)
    assert list(map(set,d['panels']))==panels
    assert all(not clique(t)<=E for A in panels for t in it.combinations(A,8))
    # The only edge newly connecting two non-shared parts of a splice
    # cannot belong to a triangle across the splice: neither end is
    # adjacent to u, and no other cross edge exists. Every K8 would
    # have to be contained in a panel, so none survives.
    assert any(clique(K)<=E for A in panels for K in it.combinations(A,7))
    proper(E,d['colouring9'],n,9)
    print(n,len(E),list(map(len,P)),'exact rank nine, clique number seven')
    return E

def geometry(a):
    n=a['n']
    E=edges(a['edges'])
    P=list(map(edges,[a['edges_part1'],a['edges_part2']]))
    assert not P[0]&P[1] and P[0]|P[1]==E and all(0<=u<v<n for u,v in E)
    for F,R in zip(P,a['rotations'],strict=True):
        planar(n,F,R)
    return n,E,list(map(len,P))

def data(d):
    E=donor(d)
    panels=list(map(set,d['panels']))
    steps=d['steps']
    assert len(panels)>=4 and len(steps)==len(panels)-1
    quiet=edge(*d['outgoing'])
    for F in map(edges,[d['edges_part1'],d['edges_part2']]):
        assert quiet[1] not in component(F,quiet[0])
    assert quiet==edge(*steps[-1]['old_edge'])
    incoming=[]
    outgoing=[]
    for k,A in enumerate(panels[1:-1],start=1):
        s,t=steps[k-1:k+1]
        m=dict(s['new_map'])
        u,v=s['local_gap']
        f=edge(m[u],m[v])
        z=edge(*t['old_edge'])
        assert clique(A)-E=={f,z}
        assert not set(f)&set(z)
        incoming.append(f)
        outgoing.append(z)
    assert edge(*d['incoming'])==incoming[0]
    assert quiet==outgoing[-1]
    assert not set(incoming[0])&set(quiet)
    # Under a common probe colour, every middle lobe has at most
    # eight ordinary hues, so at least one of its two gaps agrees.
    # A real bridge forbids agreement of the two comparisons touching
    # that bridge. If the left end lacks the common hue, its own old
    # gap agrees and turns the first incoming comparison off. The bit
    # propagates across the chain. If the right end lacks it, run the
    # same induction backward. Opposite ends give opposite polarities.
    return E,panels,incoming[0],outgoing[-1]

def max_clique_at_most(n,E,k):
    # Enumerate only ordered adjacent tuples; a clique of size k+1
    # necessarily has every prefix visited by this recursion.
    N=[set()for _ in range(n)]
    for u,v in E:
        N[u].add(v)
    def test(A,remaining):
        if remaining==0:return False
        if len(A)<remaining:return True
        return all(test(A&N[u],remaining-1) for u in A)
    return test(set(range(n)),k+1)

def main():
    root=Path(__file__).parent
    ds=json.loads((root/'quiet-donors.json').read_text())
    a=json.loads((root/'native-ring.json').read_text())
    assert len(ds)==3
    n,E,counts=geometry(a)
    maps=list(map(dict,a['maps']))
    T=set(a['probe_labels'])
    p=min(T)
    S=[]
    inputs=[]
    outputs=[]
    H=set()
    omit=[]
    for d,m,w in zip(ds,maps,a['real_private_residual_rectangles'],strict=True):
        F,P,u,v=data(d)
        assert set(m)==set(range(d['n'])) and len(set(m.values()))==d['n']
        inputs.append(project({u},m).pop())
        outputs.append(project({v},m).pop())
        S.append(set(m.values()))
        H.update(project(F,m))
        L=set(w['left'])
        R=set(w['right'])
        assert len(L)==len(R)==2
        assert L<={m[u] for u in P[0]-P[1]} and R<={m[u] for u in P[-1]-P[-2]}
        rect={edge(u,v) for u,v in it.product(L,R)}
        assert rect<=E
        H.update(rect)
        omit.append(L|R)
    for i in range(3):
        j=(i+1)%3
        assert set(outputs[i])==set(inputs[j])==S[i]&S[j]
        assert (omit[i]|omit[j]).isdisjoint(S[i]&S[j])
    assert not set.intersection(*S)
    assert set.union(*S)==set(range(p)) and T==set(range(p,n))
    assert {f for f in E if max(f)<p}==H
    exposed={u for u in range(p) if not any(edge(u,v) in E for v in T)}
    assert exposed==set.union(*omit)
    assert not (E&clique(T))
    # If probes are monochromatic at nine, their hue occurs in every
    # rank-nine donor. Each opposing residual rectangle prevents it
    # from occurring in both ends of that donor. Thus each bit flips
    # at a donor. Three physical output-input identifications close
    # an odd ring, which is impossible for a two-valued comparison.
    Q=a['exact_target']
    J=edges(Q['edges'])
    assert Q['n']==154 and n==179 and len(J)==len(E)==870
    assert J==project(E,{u:p for u in T})
    assert max_clique_at_most(Q['n'],J,8)
    proper(E,a['nine'],n,9)
    proper(J,Q['colouring10'],Q['n'],10)
    for d,m in zip(ds,maps,strict=True):
        for A in [d['panels'][0],d['panels'][-1]]:
            V={m[u] for u in A}|{p}
            assert len(J&clique(V))==58
    print(n,len(E),counts,'native exact nine;',len(T),'real probes')
    print(Q['n'],len(J),'exact ten, K9-free; six end caps have 58 edges; nonbiplanar; see shared-hinge replay')
if __name__=='__main__':
    main()
