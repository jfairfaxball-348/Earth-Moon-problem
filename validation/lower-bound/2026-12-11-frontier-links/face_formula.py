"""Necessary conditions on the triangular faces of the saturated 14-site frame."""
from itertools import combinations, permutations
from pathlib import Path
import sys

from check_cores import REPRESENTATIVES
import networkx as nx


def edges_of_frame(code):
    body = nx.from_graph6_bytes(code.encode("ascii"))
    ports = set(combinations(range(6), 2)) - {(0, 2), (0, 4), (1, 3), (1, 5)}
    edges = ports | {(u + 6, v + 6) for u, v in body.edges}
    edges.update((u, v + 6) for u in range(6) for v in body)
    return 6 + len(body), {tuple(sorted(e)) for e in edges}


def exactly_two(choices):
    # At least one outside each singleton, and no three simultaneously.
    if len(choices) < 2:
        return [[]]
    lower = [[v for v in choices if v != u] for u in choices]
    return lower + [[-a, -b, -c] for a, b, c in combinations(choices, 3)]


def formula():
    n, edges = edges_of_frame(REPRESENTATIVES[-1])
    owner = {e: i for i, e in enumerate(sorted(edges), 1)}
    facets = {e: [] for e in edges}
    clauses = []
    top = len(edges)
    for triangle in combinations(range(n), 3):
        boundary = list(combinations(triangle, 2))
        if triangle[0] >= 6 or triangle[-1] < 6 or not edges.issuperset(boundary):
            continue
        top += 1
        first = owner[boundary[0]]
        for e in boundary:
            facets[e].append(top)
            if owner[e] != first:
                clauses.extend([[-top, -first, owner[e]], [-top, first, -owner[e]]])
    for choices in facets.values():
        clauses.extend(exactly_two(choices))

    # Neither planar layer contains a literal K3,3.
    for a in combinations(range(6), 3):
        for b in combinations(range(6, n), 3):
            grid = [owner[u, v] for u in a for v in b]
            clauses.extend([grid, [-z for z in grid]])

    # Both cross-only graphs and both full pages attain their individual
    # Euler capacities. Encode each exact count by a unary prefix counter.
    def exact_half(seq):
        nonlocal top
        # The sequential at-most encoding is imposed in both polarities.
        for signs in (seq, [-v for v in seq]):
            prev = []
            k = len(seq) // 2
            for val in signs:
                curr = list(range(top + 1, top + 1 + min(k, len(prev) + 1)))
                top += len(curr)
                clauses.append([-val, curr[0]])
                for pos, flag in enumerate(prev):
                    clauses.append([-flag, curr[pos]])
                    if pos + 1 < k:
                        clauses.append([-val, -flag, curr[pos + 1]])
                    else:
                        clauses.append([-val, -flag])
                prev = curr

    exact_half([owner[e] for e in sorted(edges) if e[0] < 6 <= e[1]])
    exact_half([owner[e] for e in sorted(edges) if e[1] < 6 or e[0] >= 6])
    for v in range(n):
        cross = [owner[e] for e in sorted(edges) if e[0] < 6 <= e[1] and v in e]
        for sign in (1, -1):
            clauses.extend([[sign * x for x in cross if x != u] for u in cross])

    # Relabel the six ports and interchange the two pages so that the
    # first body vertex has the smallest possible six-bit first-page mask.
    ports = {e for e in edges if e[1] < 6}
    perms = [p for p in permutations(range(6))
             if {tuple(sorted((p[u], p[v]))) for u, v in ports} == ports]
    for mask in range(64):
        orbit = {sum(1 << p[v] for v in range(6) if mask & (1 << v)) for p in perms}
        orbit.update(63 ^ value for value in list(orbit))
        # Each cross-only page is a quadrangulation, with minimum degree two.
        if not 2 <= mask.bit_count() <= 4 or mask != min(orbit):
            clauses.append([(-1 if mask & (1 << v) else 1) * owner[v, 6] for v in range(6)])
    return top, clauses


def write(path):
    top, clauses = formula()
    with path.open("w", encoding="ascii", newline="\n") as handle:
        handle.write(f"p cnf {top} {len(clauses)}\n")
        for row in clauses:
            handle.write(" ".join(map(str, row)) + " 0\n")


if __name__ == "__main__":
    write(Path(sys.argv[1]))
