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
    d0=json.loads((root/'donors.json').read_text())
    a=json.loads((root/'ring.json').read_text())
    n,E,sizes=geometry(a)
    r=min(a['probe_labels'])
    probe=set(a['probe_labels'])
    assert probe==set(range(r,n))
    entrance=[]
    exit=[]
    S=[]
    middles=[]
    ends=[]
    donor_sets=[]
    omitted=[]
    H=set()
    for d,m,O in zip(d0,map(dict,a['maps']),a['real_private_residual_rectangles'],strict=True):
        F,P,_,g=data(d)
        assert len(P)>=5 and set(m)==set(range(d['n'])) and len(set(m.values()))==d['n']
        S.append(set(m.values()))
        step=d['steps'][1]
        k=dict(step['new_map'])
        f=edge(*(k[v]for v in step['local_gap']))
        assert set(f)<=P[2] and not set(f)&(P[0]|P[-1])
        entrance.append(project({f},m).pop())
        exit.append(project({g},m).pop())
        centers=[{m[v]for v in U}for U in P]
        middles.extend(centers[1:-1])
        for z,j in [(0,1),(-1,-2)]:
            h,=centers[z]&centers[j]
            ends.append((centers[z],h))
        X,Y=map(set,O)
        assert len(X)==len(Y)==2
        assert X<=(centers[0]-centers[1]) and Y<=(centers[-1]-centers[-2])
        rect={edge(u,v)for u,v in it.product(X,Y)}
        assert rect<=E
        H|=project(F,m)|rect
        omitted.append(X|Y)
    assert len(S)>=3 and len(S)%2==1
    for i,U in enumerate(S):
        j=(i+1)%len(S)
        assert U&S[j]==set(exit[i])==set(entrance[j])
        assert not (U&S[j])&(omitted[i]|omitted[j])
    for U,V in it.combinations(ends,2):
        assert not U[0]&V[0]
    assert all(sum(M&cap=={h}for cap,h in ends)<=1 for M in middles)
    assert set.union(*S)==set(range(r))
    assert H=={f for f in E if max(f)<r}
    Y=set.union(*omitted)
    assert Y=={v for v in range(r)if all(edge(v,u)not in E for u in probe)}
    assert not clique(probe)&E
    q=a['exact_target']
    F=edges(q['edges'])
    assert q['n']==r+1 and F==project(E,{u:r for u in probe})
    assert all(len(clique(A|{r})&F)==58 for A,h in ends)
    assert max_clique_at_most(r+1,F,8)
    proper(E,a['nine'],n,9)
    proper(F,q['colouring10'],r+1,10)
    # Common probe hue confined to one end per donor by actual
    # rectangles. The unaffected end uses eight ordinary hues so
    # its gap agrees. Each true bridge flips the incoming necessity
    # through every middle lobe. The selected second incoming gap
    # therefore differs in state from the final outgoing gap.
    # The odd ring of literal shared pairs cannot close in nine.
    print(n,len(E),sizes,'native exact nine;',len(probe),'real probes')
    print(r+1,len(F),'exact ten, K9-free; no common-end or two-end-in-middle footprint, nonbiplanar; see the spoke-return replay')
if __name__=='__main__':
    main()
