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

def proper(E,w,n,k):
    assert len(w)==n and set(w)<=set(range(k))
    assert all(w[u]!=w[v] for u,v in E)


def geometry(a):
    n=a['n'];E=edges(a['edges'])
    P=list(map(edges,[a['edges_part1'],a['edges_part2']]))
    assert not P[0]&P[1] and P[0]|P[1]==E
    assert all(0<=u<v<n for u,v in E)
    for F,R in zip(P,a['rotations'],strict=True):
        planar(n,F,R)
    return n,E,list(map(len,P))

def clique_sets(n,E,k):
    N=[set()for _ in range(n)]
    for u,v in E:N[u].add(v)
    def fill(p,R):
        if len(p)==k:
            yield p
        elif len(R)>=k-len(p):
            for u in R:yield from fill(p+(u,),R&N[u])
    return list(fill((),set(range(n))))

def witness(n,E,link):
    a=link['a'];Y=set(link['Y'])
    assert len(Y)==8 and a not in Y and clique(Y)<=E
    Cs={u for u in Y if edge(a,u)not in E}
    W={int(c):set(V)for c,V in link['merged_cliques'].items()}
    assert set(W)==Cs
    for c,Z in W.items():
        assert len(Z)==8 and Z.isdisjoint(Y|{a}) and clique(Z)<=E
        assert all(edge(a,u)in E or edge(c,u)in E for u in Z)
    # If a links to all missing corners through same-layer paths
    # outside Y, contract its outside connected component in each
    # layer onto a. Otherwise one missing corner c is separable
    # from a in both layers of Z+{a,c} and they can be identified.
    # Either alternative produces a two-layer K9, impossible.

def no_literal_link(n,E):
    O=list(map(set,clique_sets(n,E,8)))
    for Y in O:
        for a in set(range(n))-Y:
            C={u for u in Y if edge(a,u)not in E}
            if not C:raise AssertionError('K9')
            def merged(c,Z):
                return Z.isdisjoint(Y|{a}) and all(edge(a,u)in E or edge(c,u)in E for u in Z)
            assert not all(any(merged(c,Z)for Z in O)for c in C)
    return len(O)

def main():
    x=json.loads(Path(__file__).with_name('weighted-targets.json').read_text())
    for a in x:
        n,E,L=geometry(a)
        R=a['exact_target'];m=R['n'];Q=edges(R['edges']);W=R['weights']
        assert n==33 and m==27 and len(W)==m and sum(W)==28
        assert sorted(W)==[1]*26+[2]
        M=dict(enumerate(a['projection']))
        assert set(M.values())==set(range(m))
        assert project(E,M)==Q and len(E)==len(Q)
        for k in range(1,5):
            for A in it.combinations(range(m),k):
                if sum(W[u]for u in A)>3:
                    assert clique(A)&Q
        # Every overweight independent set has a subset of at most
        # four vertices already over capacity. The tested predicates
        # therefore bound every independent set by three, not only
        # sets of a prescribed size. Nine colours cover at most 27.
        assert not clique_sets(m,Q,9)
        c=no_literal_link(m,Q)
        proper(E,a['nine'],n,9)
        proper(Q,R['ten'],m,10)
        print(n,len(E),L,'native proper nine;',m,len(Q),'exact ten; weight 28/3; K8 count',c,'geometry UNKNOWN')
if __name__=='__main__':
    main()
