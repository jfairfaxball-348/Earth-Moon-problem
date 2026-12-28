#!/usr/bin/env python3
"""Exact forced-rainbow tests for small high-vertex graphs.

Input: optional JSON {"n": number of vertices, "edges": [[u,v], ...]}.
Without a file, run two hand-constructed controls. Enumerates all proper
colourings modulo global colour permutation. This is a test of H only,
not a search for a counterexample to Earth–Moon.
"""
import argparse
import itertools
import json


def analyse(n, edge_list):
    adj = [set() for _ in range(n)]
    for u, v in edge_list:
        if not (0 <= u < n and 0 <= v < n and u != v):
            raise ValueError((u, v))
        adj[u].add(v)
        adj[v].add(u)
    order = sorted(range(n), key=lambda v: (-len(adj[v]), v))
    colour = [-1] * n
    forced = set(itertools.combinations(range(n), 2))
    singleton = set()
    count = 0
    minimum_colours = 5

    def visit(i, used):
        nonlocal count, minimum_colours
        if i == n:
            count += 1
            minimum_colours = min(minimum_colours, used)
            forced.difference_update(
                (u, v) for u, v in tuple(forced) if colour[u] == colour[v]
            )
            if used == 4:
                sizes = [colour.count(j) for j in range(4)]
                singleton.update(v for v in range(n) if sizes[colour[v]] == 1)
            return
        v = order[i]
        blocked = {colour[w] for w in adj[v]}
        # First appearance of a colour fixes its canonical label.
        for j in range(min(4, used + 1)):
            if j not in blocked:
                colour[v] = j
                visit(i + 1, max(used, j + 1))
                colour[v] = -1

    visit(0, 0)
    e = sum(map(len, adj)) // 2
    rainbow = [
        q for q in itertools.combinations(range(n), 4)
        if all(p in forced for p in itertools.combinations(q, 2))
    ] if count else []
    return {
        "h": n, "e": e, "6h-e": 6*n-e, "colour_partitions": count,
        "chromatic_number_at_most_4": minimum_colours if count else None,
        "forced_difference_edges": sorted(forced) if count else [],
        "possible_singleton_vertices": sorted(singleton),
        "forced_rainbow_4sets": rainbow,
        "fixed_obstruction_lemma_applies": minimum_colours == 4 and 6*n-e <= 70,
        "overlap_forced_by_corollary": minimum_colours == 4 and 6*n-e <= 70 and (
            not rainbow or len(singleton) >= 3
        ),
    }


def wheel(offset):
    return [(offset+i, offset+(i+1)%5) for i in range(5)] + [
        (offset+5, offset+i) for i in range(5)
    ]


def main():
    p = argparse.ArgumentParser(__doc__)
    p.add_argument("graph", nargs="?")
    a = p.parse_args()
    if a.graph:
        with open(a.graph) as f:
            g = json.load(f)
        print(json.dumps(analyse(g["n"], g["edges"]), indent=2))
        return
    two = analyse(12, wheel(0) + wheel(6))
    assert two["chromatic_number_at_most_4"] == 4
    assert len(two["forced_difference_edges"]) == 20
    assert two["forced_rainbow_4sets"] == []
    assert two["possible_singleton_vertices"] == []
    assert two["overlap_forced_by_corollary"]
    k4 = analyse(9, list(itertools.combinations(range(4), 2)))
    assert k4["chromatic_number_at_most_4"] == 4
    assert k4["forced_rainbow_4sets"] == [(0, 1, 2, 3)]
    assert k4["possible_singleton_vertices"] == [0, 1, 2, 3]
    assert k4["overlap_forced_by_corollary"]
    print(json.dumps({"two_odd_wheels": two, "K4_plus_5_isolates": k4}, indent=2))


if __name__ == "__main__":
    main()
