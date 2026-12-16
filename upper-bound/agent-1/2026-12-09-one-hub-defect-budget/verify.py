"""Independent list-colouring checks of the single-hub local forbidden sets."""
from itertools import combinations, product

COLORS = frozenset(range(5))
# Blocks are vertex cycles unless explicitly complete; K2, K3 and K4 are complete.
CASES = [
    [(0,1)],
    [(0,1),(1,2),(2,3),(3,4)],
    [(0,1,2),(2,3),(3,4,5)],
    [(0,1,2),(0,3),(1,4),(2,5)],
    [(0,1,2,3),(3,4)],
    [(0,1,2,3,4),(4,5),(5,6)],
    [(0,1,2),(2,3,4),(4,5)],
]


def solves(G, lists):
    def search(part, left):
        if not left:
            return True
        free = {v: lists[v] - {part[w] for w in G[v] if w in part} for v in left}
        v = min(left, key=lambda u: len(free[u]))
        return any(search(part | {v:c}, left-{v}) for c in free[v])
    return search({}, set(G))


def bridge_distance(bridges, u, v):
    reached = {u: 0}
    todo = [u]
    for x in todo:
        for y in bridges[x] - reached.keys():
            reached[y] = 1+reached[x]
            todo.append(y)
    return reached.get(v, 0)


count = 0
for blocks in CASES:
    V = sorted(set().union(*map(set, blocks)))
    G = {v:set() for v in V}
    bridges = {v:set() for v in V}
    for B in blocks:
        edges = list(combinations(B,2)) if len(B) <= 4 else list(zip(B, B[1:]+B[:1]))
        for u,v in edges:
            G[u].add(v)
            G[v].add(u)
        if len(B)==2:
            u,v=B
            bridges[u].add(v)
            bridges[v].add(u)
    for P in product(*(combinations(COLORS, min(len(B)-1,2) if len(B)==5 else len(B)-1)
                       for B in blocks)):
        base = {v:frozenset(c for B,PB in zip(blocks,P) if v in B for c in PB) for v in V}
        if any(len(base[v]) != len(G[v]) for v in V):
            continue
        assert not solves(G, base)
        for alpha in COLORS:
            candidates = [v for v in V if alpha not in base[v]]
            for n in range(1, len(candidates)+1):
                for entries in combinations(candidates, n):
                    S=set(entries)
                    pre = {v:base[v] | ({alpha} if v in S else set()) for v in V}
                    F = {c for c in COLORS if not solves(
                        G, {v:pre[v]-({c} if v in S else set()) for v in V})}
                    assert alpha in F and len(F) <= n
                    if len(F)==n==2:
                        assert bridge_distance(bridges,*entries) % 2 == 1
                    if len(F)==n and n>=3:
                        assert any(len(B)<=4 and set(B)==S for B in blocks)
                    if n>=3 and not any(len(B)<=4 and set(B)==S for B in blocks):
                        assert n-2 <= 2*(n-len(F))
                    count += 1
assert count > 1000
print(f"{count} independent single-hub local list checks")
