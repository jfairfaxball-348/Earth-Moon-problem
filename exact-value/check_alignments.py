"""Stdlib certificate of eight-colour coverage by branch counting.

A partial alignment is discharged as soon as its complement permits saving
three colours. All permutations extending that alignment inherit the saving.
"""
import json
from functools import lru_cache
from itertools import combinations
from math import factorial
from pathlib import Path

HERE = Path(__file__).resolve().parent


def direct_coverage(source):
    n = source["num_vertices"]
    earth, moon = [set(map(tuple, source[key])) for key in ("edges_part1", "edges_part2")]

    def pair(u, v):
        return min(u, v), max(u, v)

    # Expose vertices with many nonedges first to find witnesses early.
    order = sorted(range(n), key=lambda v: sum(v in e for e in earth))
    earth_gaps = [e for e in combinations(range(n), 2) if e not in earth]
    bits = {e: 1 << i for i, e in enumerate(earth_gaps)}
    flags = [[bits.get(pair(x, y), 0) for y in order] for x in order]
    moon_gaps = [[i != j and pair(i, j) not in moon for j in range(n)] for i in range(n)]

    # A partition saving exactly three has nonsingleton sizes 2+2+2, 3+2 or 4.
    demands = []
    for a, b, c in combinations(earth_gaps, 3):
        if len(set(a + b + c)) == 6:
            demands.append(bits[a] | bits[b] | bits[c])
    for triple in combinations(range(n), 3):
        triangle = list(combinations(triple, 2))
        if all(e in bits for e in triangle):
            triangle_mask = sum(bits[e] for e in triangle)
            demands.extend(triangle_mask | bits[e] for e in earth_gaps if set(triple).isdisjoint(e))
    for clique in combinations(range(n), 4):
        edges = list(combinations(clique, 2))
        if all(e in bits for e in edges):
            demands.append(sum(bits[e] for e in edges))

    # Each 8-bit slice indexes a Python bitset of demands this slice allows.
    # A demand survives all four lookups exactly when it is contained in the mask.
    tables = []
    for shift in range(0, len(bits), 8):
        table = [0] * 256
        for i, demand in enumerate(demands):
            table[(demand >> shift) & 255] |= 1 << i
        for bit in range(8):
            for mask in range(256):
                if mask & (1 << bit):
                    table[mask] |= table[mask ^ (1 << bit)]
        tables.append(table)
    a, b, c, d = tables

    @lru_cache(maxsize=65536)
    def saves_three(mask):
        return bool(a[mask & 255] & b[(mask >> 8) & 255] &
                    c[(mask >> 16) & 255] & d[mask >> 24])

    assigned = []
    missed = []
    by_depth = [0] * (n+1)

    def visit(free, allowed):
        depth = len(assigned)
        if saves_three(allowed):
            by_depth[depth] += factorial(n-depth)
            return
        if not free:
            missed.append([assigned[order.index(u)] for u in range(n)])
            return
        choices = free
        while choices:
            bit = choices & -choices
            choices ^= bit
            y = bit.bit_length()-1
            next_mask = allowed
            gaps = moon_gaps[y]
            for j, value in enumerate(assigned):
                if gaps[value]:
                    next_mask |= flags[depth][j]
            assigned.append(y)
            visit(free ^ bit, next_mask)
            assigned.pop()

    visit((1 << n) - 1, 0)
    return missed, by_depth


def disjoint_alignments(n, earth, moon):
    """Enumerate graph packings by immediately rejecting a repeated edge."""
    assigned = []

    def extend(unused):
        if not unused:
            yield tuple(assigned)
            return
        u = len(assigned)
        for v in sorted(unused):
            if any((i, u) in earth and tuple(sorted((w, v))) in moon
                   for i, w in enumerate(assigned)):
                continue
            assigned.append(v)
            yield from extend(unused - {v})
            assigned.pop()

    return extend(set(range(n)))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Replay requires ordinary Python assertions")
    source = json.loads((HERE.parent / "validation" / "sulanke.json").read_text())
    missed, covered = direct_coverage(source)
    n = source["num_vertices"]
    assert sum(covered) + len(missed) == factorial(n) and missed == [list(range(n))]
    # Compute the identity values independently from matchings in the missing cycle.
    edges = {tuple(e) for key in ("edges_part1", "edges_part2") for e in source[key]}
    gaps = set(combinations(range(n), 2)) - edges
    assert len(gaps) == 5 and sorted(sum(v in e for e in gaps) for v in range(n)) == [0]*6 + [2]*5
    doubles = sum(set(a).isdisjoint(b) for a, b in combinations(gaps, 2))
    identity = [0, doubles, doubles + len(gaps), doubles + len(gaps) + 1, doubles + len(gaps) + 1]
    recorded = json.loads((HERE / "certificates" / "sulanke_census.json").read_text())
    padding = json.loads((HERE / "certificates" / "padding.json").read_text())
    earth, moon = [set(map(tuple, source[key])) for key in ("edges_part1", "edges_part2")]
    assert list(disjoint_alignments(n, earth, moon)) == [tuple(range(n))]
    assert recorded["edge_disjoint_alignments"] == 1
    align = padding["earth_to_moon_containment_alignment"]
    assert sorted(align) == list(range(n))
    assert all(tuple(sorted((align.index(u), align.index(v)))) in earth for u, v in moon)
    words = padding["split_moon_vertex_colourings"]
    assert len(words) == n
    for split, word in enumerate(words):
        assert len(word) == n + 1 and set(word) <= set(range(8))
        assert all(word[u] != word[v] for u, v in earth)
        assert all(word[n if u == split else u] != word[n if v == split else v] for u, v in moon)
    for index, k in enumerate(range(8, 13)):
        assert recorded["k"][str(k)]["identity_F"] == identity[index]
        assert recorded["k"][str(k)]["missed"] == (len(missed) if k == 8 else 0)
    print("Labelled alignments discharged at each prefix length:", covered)
    print("Only the identity needs nine colours. Identity F_8 through F_12:", identity)
    print("Verified eleven split-vertex eight-colourings and a layer-containment alignment.")
