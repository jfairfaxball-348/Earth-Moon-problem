#!/usr/bin/env python3
"""Exact coefficient check for the clean and one-dirty-edge fan bases.
Python standard library only. See DIRTY_FAN_UNAVOIDABILITY.md for the
all-order compression argument. Counts are generated labelled cases.
"""
from itertools import product, combinations
from collections import Counter


def fan(degrees):
    k = len(degrees)
    edges = set(combinations(range(k), 2))
    n = 2*k
    routes = [(0,2,3),(1,2,3)] if k == 2 else [(0,3,5),(1,4,3),(2,5,4)]
    private = []
    def edge(a,b):
        edges.add(tuple(sorted((a,b))))
    for h,a,b in routes:
        inner = list(range(n,n+degrees[h]-k-1))
        n += len(inner)
        private.append(inner)
        for v in [a,*inner,b]:
            edge(h,v)
        for x,y in zip([a,*inner],[*inner,b]):
            edge(x,y)
    return edges,n,private


def degrees(edges,n):
    d = [0]*n
    for a,b in edges:
        d[a] += 1
        d[b] += 1
    return d


def coefficient(edges,cap):
    """Extract an exact integer coefficient of product_{a<b}(X_a-X_b).
    Choose every subset of incident factors supplying the deleted variable.
    This differs from the earlier whole-polynomial multiplication checker.
    """
    if min(cap) < 0 or sum(cap) != len(edges):
        return 0
    def rec(es,cs):
        if not es:
            return int(not any(cs))
        adj = [[] for _ in cs]
        for a,b in es:
            adj[a].append(b)
            adj[b].append(a)
        if any(c < 0 or c > len(ns) for c,ns in zip(cs,adj)):
            return 0
        v = min((i for i,ns in enumerate(adj) if ns),
                key=lambda i:(min(cs[i],len(adj[i])-cs[i]),len(adj[i])))
        ns = adj[v]
        rem = [(a,b) for a,b in es if v not in (a,b)]
        total = 0
        for others in combinations(ns,len(ns)-cs[v]):
            o = set(others)
            nc = list(cs)
            nc[v] = 0
            if any(nc[u] == 0 for u in o):
                continue
            for u in o:
                nc[u] -= 1
            sign = sum((u < v) if u not in o else (v < u) for u in ns)
            total += (-1)**sign * rec(rem,nc)
        return total
    return rec(sorted(edges),list(cap))


def targets(cap,slack):
    assert 0 <= slack <= 2
    if not slack:
        yield tuple(cap)
        return
    for vs in combinations(range(len(cap)),slack):
        t = list(cap)
        for v in vs:
            t[v] -= 1
        if min(t) >= 0:
            yield tuple(t)
    if slack == 2:
        for v in range(len(cap)):
            if cap[v] >= 2:
                t = list(cap)
                t[v] -= 2
                yield tuple(t)


def cert(es,n,low=()):
    cap = [d-2+(v in low) for v,d in enumerate(degrees(es,n))]
    s = sum(cap)-len(es)
    if s < 0:
        return None
    for t in targets(cap,s):
        c = coefficient(es,t)
        if c:
            return t,c
    return None


def small_cases(k):
    """Mark all private endpoints of the unique extra edge. Each unmarked
    gap is reduced to 0 or 1, except a gap whose endpoints ARE the dirty
    edge, which may need length 2. The even-double case retains nonempty
    routes automatically. Iterate all reduced gap patterns and endpoints.
    """
    for marks in product(range(3),repeat=k):
        if sum(marks) > 2:
            continue
        for gaps in product(*(list(product(range(3),repeat=m+1)) for m in marks)):
            if sum(g == 2 for gs in gaps for g in gs) > 1:
                continue
            ds = tuple(k+1+m+sum(gs) for m,gs in zip(marks,gaps))
            if min(ds) < 4:
                continue
            es,n,priv = fan(ds)
            routes = [(0,2,3),(1,2,3)] if k == 2 else [(0,3,5),(1,4,3),(2,5,4)]
            marked = []
            protect = []
            for (h,a,b),vs,gs in zip(routes,priv,gaps):
                i = 0
                r = [a]
                for g in gs[:-1]:
                    i += g
                    marked.append(vs[i])
                    r.append(vs[i])
                    i += 1
                r.append(b)
                for j,g in enumerate(gs):
                    if g == 2:
                        protect.append(tuple(sorted((r[j],r[j+1]))))
            ends = [*range(2*k),*marked]
            for e in combinations(ends,2):
                if not set(marked) <= set(e) or e in es or (protect and e != protect[0]):
                    continue
                yield ds,es,n,e


def main():
    es,n,_ = fan((4,4))
    assert coefficient(es,[d-2+(i==0) for i,d in enumerate(degrees(es,n))]) == 3
    expected = {(4,4,4):(0,-6),(4,4,5):(1,1),(4,5,4):(1,1),
                (4,5,5):(1,1),(5,4,4):(1,1),(5,4,5):(2,1),
                (5,5,4):(1,1),(5,5,5):(1,-2)}
    for ds,(j,c) in expected.items():
        es,n,_ = fan(ds)
        t = [d-2+(i==0)-(i==j) for i,d in enumerate(degrees(es,n))]
        assert coefficient(es,t) == c
    print("All nine inherited signed base coefficients verified.")
    counts = Counter()
    bad = []
    for ds,es,n,e in small_cases(3):
        if all(d%2 == 0 for d in ds):
            counts['even'] += 1
            assert cert(es|{e},n), (ds,e)
        counts['low'] += 1
        if not cert(es|{e},n,(0,)):
            bad.append((ds,e))
    assert counts == {'even':60,'low':480}, counts
    assert sorted(bad) == sorted([((5,4,4),(0,4)),
                                  ((4,5,5),(6,7)),
                                  ((5,4,4),(4,6))]), bad
    print("Triple:",dict(counts),"low-hub certificate failures:",bad)
    count = 0
    for ds,es,n,e in small_cases(2):
        if all(d%2 == 0 for d in ds):
            count += 1
            assert cert(es|{e},n,(0,)), (ds,e)
    assert count == 25
    print("Double: 25 even low-hub cases certified.")
    # The octahedral (4,4,4) fan has three missing edges, a perfect matching.
    es,n,_ = fan((4,4,4))
    missing = sorted(set(combinations(range(n),2))-es)
    assert len(missing) == 3 and len(set(sum((list(e) for e in missing),[]))) == 6
    # Add two: K6 minus one edge, requiring five colours, but all d-1
    # lists can be contained in the same four-element palette.
    dirty = es|set(missing[:2])
    assert max(degrees(dirty,n)) == 5 and len(dirty) == 14
    print("Two-edge monotonicity counterexample: K6 minus an edge.")


if __name__ == '__main__':
    main()
