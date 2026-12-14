"""Generate every labelled simple sphere triangulation for 4 through 7 vertices."""
from itertools import combinations, permutations
from functools import lru_cache

counts = {4:(1,1), 5:(10,1), 6:(195,2), 7:(5712,5)}

def order(x):
    return tuple(sorted(x))

@lru_cache(None)
def spheres(n):
    if n == 4:
        return {tuple(combinations(range(4),3))}
    assert 5 <= n <= 7
    out = set()
    for p in spheres(n-1):
        # Inverse of deleting a vertex of degree three.
        for face in p:
            out.add(order((set(p)-{face}) | {e+(n-1,) for e in combinations(face,2)}))
        # Inverse of deleting a vertex of degree four and adding a diagonal.
        for a,b in combinations(p,2):
            if len(set(a)&set(b)) != 2:
                continue
            rim = set(combinations(a,2)) ^ set(combinations(b,2))
            out.add(order((set(p)-{a,b}) | {e+(n-1,) for e in rim}))
    # The deleted vertex need not have had the largest label.
    for f in list(out):
        for v in range(n-1):
            swap = {v:n-1, n-1:v}
            out.add(order(order(swap.get(a,a) for a in t) for t in f))
    assert len(out) == counts[n][0]
    return out

def prepare(n):
    edges = list(combinations(range(n),2))
    triples = list(combinations(range(n),3))
    S = sorted(spheres(n))
    first, covered = [], set()
    for j,p in enumerate(S):
        if p in covered:
            continue
        first.append(j)
        for pi in permutations(range(n)):
            covered.add(order(order(pi[x] for x in f) for f in p))
    assert covered == set(S) and (len(S),len(first)) == counts[n]
    print(n, 'labelled',len(S),'unlabelled',len(first))
    with open(f'tri{n}.in','w') as f:
        print(n,len(S),len(first),*first,file=f)
        for t in triples:
            print(sum(1<<edges.index(e) for e in combinations(t,2)),file=f)
        for p in S:
            print(sum(1<<triples.index(t) for t in p),file=f)

if __name__ == '__main__':
    for n in range(4,8):
        prepare(n)
