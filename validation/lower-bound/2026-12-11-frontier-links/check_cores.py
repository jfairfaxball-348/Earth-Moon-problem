"""Enumerate minimal four-chromatic bodies of the six-terminal frame."""
from collections import Counter
from itertools import combinations, combinations_with_replacement

import networkx as nx


# The strings encode only the five comparison representatives. The
# enumeration below does not read an atlas or a census of unlabelled graphs.
REPRESENTATIVES = ["C~", "Ehfw", "F{cZG", "FEl~?", "GF}@IK"]


def graph_rows(degrees):
    """All labelled simple graphs with this fixed degree at each label."""
    n = len(degrees)
    remaining = list(degrees)
    neighbours = [0] * n

    def extend(v):
        if v == n:
            yield neighbours
            return
        if max(remaining[v:]) > n - v - 1:
            return
        available = [u for u in range(v + 1, n) if remaining[u]]
        for row in combinations(available, remaining[v]):
            for u in row:
                remaining[u] -= 1
                neighbours[v] |= 1 << u
                neighbours[u] |= 1 << v
            yield from extend(v + 1)
            for u in row:
                remaining[u] += 1
                neighbours[v] ^= 1 << u
                neighbours[u] ^= 1 << v

    yield from extend(0)


def three_colourable(neighbours):
    # Fix the first colour up to a permutation. Subsequent colours can first
    # appear in numerical order. The order of the vertices is fixed.
    n = len(neighbours)
    classes = [0, 0, 0]

    def extend(v):
        if v == n:
            return True
        for col, occupied in enumerate(classes):
            if neighbours[v] & occupied:
                continue
            classes[col] |= 1 << v
            if extend(v + 1):
                return True
            classes[col] = occupied
            if occupied == 0:
                break
        return False

    return extend(0)


def minimal(neighbours):
    if three_colourable(neighbours):
        return False
    for u, row in enumerate(neighbours):
        for v in range(u):
            if row & (1 << v):
                neighbours[u] ^= 1 << v
                neighbours[v] ^= 1 << u
                possible = three_colourable(neighbours)
                neighbours[u] |= 1 << v
                neighbours[v] |= 1 << u
                if not possible:
                    return False
    return True


def main():
    cores = {s: nx.from_graph6_bytes(s.encode("ascii")) for s in REPRESENTATIVES}
    counts = Counter()
    for n in range(4, 9):
        for seq in combinations_with_replacement(range(3, n), n):
            if sum(seq) > 26 or sum(seq) % 2:
                continue
            for rows in graph_rows(seq[::-1]):
                if not minimal(rows):
                    continue
                g = nx.empty_graph(n)
                g.add_edges_from((u, v) for u in range(n) for v in range(u) if rows[u] & (1 << v))
                matches = [s for s, h in cores.items()
                           if len(h) == n and h.number_of_edges() == sum(seq) // 2
                           and nx.is_isomorphic(g, h)]
                if len(matches) != 1:
                    raise ValueError(f"Unclassified critical graph: {sorted(g.edges)}")
                counts[matches[0]] += 1
    if set(counts) != set(cores):
        raise ValueError("A listed representative was not found")
    print("Critical graphs by representative, with labels ordered by degree:", dict(counts))


if __name__ == "__main__":
    main()
