"""Optional test of the all-order lifting inequality on the four-join rows."""

from collections import Counter
from itertools import combinations, product
from certify import HERE, get_seals, pair, recover, stream
from proof import complete, first_join, labels


def compare(g, m):
    recover(g, m)
    x, b, r, a, mask, V, Z, c, s, k, h, t, u, d, l, Y = m
    V, Z, Y = map(labels, (V, Z, Y))
    e = tuple(sorted(labels(mask)))
    H = set(g.edges) | {e}
    F = first_join(t)[1]
    U = (F - {pair(u, d)}) | (complete(Y) - {pair(u, l)}) | {pair(d, l)}
    A = (U - {pair(x, b)}) | (complete(V) - {pair(x, c)}) | {pair(b, c)}
    frames = {}
    for X, W in combinations(get_seals(g, 0)[e], 2):
        B = {*e, *X, *W}
        if len(B) == 10:
            (gap,) = complete(B) - H
            assert gap not in frames or frames[gap] == B
            frames[gap] = B
    D = sorted(frames)
    assert 1 <= len(D) <= 3 and frames[pair(r, s)] == Z
    assert len(set().union(*D)) == 2 * len(D)
    for P, Q in combinations(D, 2):
        assert sum(pair(i, j) in H for i in P for j in Q) == 3
    # Read the longest terminal string of surviving leaf supports, down to F.
    length = 0
    for B, gap, prefix in [(Z, pair(r, s), A), (V, pair(x, c), U), (Y, pair(u, l), F)]:
        if complete(B) - {gap} <= H:
            assert frames[gap] == B
            P = prefix
            length += 1
        else:
            break
    assert 1 <= length <= 3
    assert len(P - H) == length

    # Include both permutations and identifications. Even if a separate
    # frame lies earlier in the tree, its missing pair might help.
    def liftable(E):
        for i, j in E:
            if not any(
                (i in p and j not in p and pair(j, sum(p) - i) in H)
                or (j in p and i not in p and pair(i, sum(p) - j) in H)
                for p in D
            ):
                return False
        return True

    assert liftable(P - H)
    movable = {v for gap in D for v in gap}
    free = [gap for gap in D if gap not in P]
    best = length
    for maps in product(*[list(product(gap, repeat=2)) for gap in free]):
        phi = {x: y for gap, images in zip(free, maps) for x, y in zip(gap, images)}
        E = {
            pair(phi.get(i, i), phi.get(j, j))
            for i, j in P
            if i in movable or j in movable
        } - H
        if len(E) < best and liftable(E):
            best = len(E)
    return length, len(D), best


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    table = Counter(compare(g, m) for g, m in stream(HERE / "residuals.txt"))
    print("Suffix length, frame pairs, minimum repairs and row count")
    for key in sorted(table):
        print(*key, table[key])
    print("Shortcuts", sum(v for (m, t, r), v in table.items() if r < m))
