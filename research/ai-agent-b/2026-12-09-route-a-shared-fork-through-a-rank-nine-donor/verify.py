"""Independent standard-library replay: geometry, rank, and complete port projection."""
from itertools import combinations
from pathlib import Path
import json

D = Path(__file__).parent

def load(name):
    return json.loads((D / name).read_text())

def edge(a, b):
    return tuple(sorted((a, b)))

def pages(obj):
    return [set(map(tuple, p)) for p in obj['pages']]

def geometry(obj):
    n = obj['n']
    P = pages(obj)
    assert all(len(raw) == len(q) for raw, q in zip(obj['pages'], P))
    assert not P[0] & P[1]
    for q, r in zip(P, obj['rotations'], strict=True):
        assert len(r) == n
        darts = {(a,b) for a,L in enumerate(r) for b in L}
        assert len(darts) == sum(map(len,r))
        assert {edge(a,b) for a,b in darts} == q
        assert all(0 <= a < b < n for a,b in q)
        assert all((b,a) in darts for a,b in darts)
        remaining = set(range(n))
        while remaining:
            root = remaining.pop()
            Q = [root]
            for a in Q:
                for b in r[a]:
                    if b in remaining:
                        remaining.remove(b)
                        Q.append(b)
            left = {(a,b) for a in Q for b in r[a]}
            count, faces = len(left)//2, int(not left)
            while left:
                a,b = end = min(left)
                while True:
                    left.remove((a,b))
                    L = r[b]
                    a,b = b,L[(L.index(a)+1)%len(L)]
                    if (a,b) == end:
                        break
                faces += 1
            assert len(Q)-count+faces == 2
    return set.union(*P)

def proper(E, w, n, k):
    assert len(w) == n and set(w) <= set(range(k))
    assert all(w[a] != w[b] for a,b in E)

def donor19(b):
    r = json.loads((D.parent/'2026-12-09-share-five-reservation-anchors'/'31-148.json').read_text())['donor']
    P = [set(map(tuple,q)) for q in r['base_pages']]
    K = set(combinations(range(11),2))
    missing = K - set.union(*P)
    S = set().union(*(set(e) for e in missing))
    assert len(S) == len(missing) == 5
    assert all(sum(a in e for e in missing) == 2 for a in S)
    # A simple 2-regular graph on five vertices is C5. Its complement
    # on those vertices is C5 as well; six other vertices form a joined K6.
    a = r['steps'][0]
    R = [set(map(tuple,q)) for q in a['local_pages']]
    gap = tuple(a['local_gap'])
    assert gap not in set.union(*R) and set.union(*R)|{gap} == set(combinations(range(9),2))
    f = dict(a['new_map'])
    assert set(f) == set(range(9)) and set(f.values()) == {0,*range(11,19)}
    assert tuple(a['old_edge']) == (0,2) and edge(*(f[t] for t in gap)) == (0,18)
    assert tuple(a['bridge']) == (2,18)
    j = a['active_sheet']
    P[j].remove((0,2))
    P[j].add((2,18))
    P = [q | {edge(f[u],f[v]) for u,v in R[i^a['phase']]} for i,q in enumerate(P)]
    assert P == [set(map(tuple,q)) for q in b['donor_pages']]
    E = set.union(*P)
    assert len(E) == 85
    proper(E,b['donor_word9'],19,9)
    # With only eight colours, the old gap forces 0=2 and
    # the new gap forces 0=18. Their actual bridge contradicts this.
    return E

def all_patterns(V,F,M):
    L = {v:{u for u in V if u<v and (u,v) in F} for v in V}
    w = {}
    P = set()
    def rec(i,t):
        if i==len(V):
            P.add(sum((w[a]==w[b])<<j for j,(a,b) in enumerate(M)))
            return
        v=V[i]
        forbidden={w[u] for u in L[v]}
        for c in range(min(t+1,9)):
            if c not in forbidden:
                w[v]=c
                rec(i+1,max(t,c+1))
    rec(0,0)
    return P

def main():
    s = load('11-50.json')
    E = geometry(s)
    S = set(combinations(range(9),2))-{(7,8)}
    assert E == S|{(i,9) for i in range(1,9)}|{(j,10) for j in (3,4,5,6,7,8,9)}
    proper(E,list(range(8))+[7,0,1],11,8)
    # Under 7 != 8 all nine support sites differ; 9 copies seat 0,
    # and 10 can choose exactly either colour from seats 1 and 2.
    assert all_patterns(list(range(11)),E,[(7,8),(0,9),(1,10),(2,10)]) == {1,3,5,6,7,9,10,11}
    b = load('26-120.json')
    D0 = donor19(b)
    f = {int(a):v for a,v in b['map'].items()}
    assert set(f) == set(range(1,11)) and len(set(f.values()))==10
    assert {k for k,v in f.items() if v<19} == {1,2,10}
    F = {edge(f[a],f[v]) for a,v in combinations((1,2,10),2)}
    assert F <= D0
    releases = [set(map(tuple,q)) for q in b['cuts']]
    assert all(q <= p for q,p in zip(releases,pages(s)))
    shell = {e for e in E if 0 not in e} - set.union(*releases)
    shell |= set(combinations((1,2,10),2))
    M = [tuple(t) for t in b['pairs']]
    assert M == sorted(set(combinations(range(1,9),2))-shell)
    assert {edge(i,j) for i in range(1,9) for j in (9,10)}|{(9,10)} <= shell
    project = lambda F: {edge(f[a],f[b]) for a,b in F}
    M1 = [edge(f[a],f[v]) for a,v in M]
    E0 = geometry(b)
    assert E0 == D0|project(shell) and len(E0)==120
    base_patterns = all_patterns(list(range(1,11)),shell,M)
    assert len(base_patterns)==21 and {1<<i for i in range(7)} <= base_patterns and 0 not in base_patterns
    for name,count,remaining in [('26-120.json',120,7),('26-124.json',124,3),('26-124-open.json',124,3),('26-125.json',125,2)]:
        x = load(name)
        E = geometry(x)
        m = x.get('restored_mask',0)
        assert E == E0|{u for i,u in enumerate(M1) if m>>i&1} and len(E)==count
        Q = pages(b)
        seen = set()
        for i,j,h in x.get('returns',[]):
            assert i not in seen
            seen.add(i)
            Q[j].add(M1[i])
            if h is not None:
                h = tuple(h)
                Q[j].remove(h)
                Q[1-j].add(h)
        assert m == sum(1<<i for i in seen) and Q == pages(x)
        exact = {s for s in base_patterns if not s&m}
        assert exact == set(map(int,x['words']))
        for s,w in x['words'].items():
            proper(E,w,26,9)
            assert sum((w[a]==w[v])<<j for j,(a,v) in enumerate(M1)) == int(s)
        if remaining<7:
            U = [e for i,e in enumerate(M1) if not m>>i&1]
            assert len(U)==remaining and len(set().union(*(set(u) for u in U)))==2*remaining
            assert len(exact)==2**remaining-1
        if "open_pair" in x:
            u = tuple(x["open_pair"])
            assert u in U
            for j in (0,1):
                aug = [list(q) for q in x["pages"]]
                aug[j].append(list(u))
                assert geometry(dict(n=26,pages=aug,rotations=[x["access"][i] if i==j else x["rotations"][i] for i in (0,1)])) == E|{u}
        print(count, list(map(len,pages(x))), 'exact nine; exact agreement modes:', len(exact))

if __name__ == '__main__':
    main()
