"""Random test of Lemma 2 of FOUR_HIGH_VERTICES.md, with smaller numbers.

    python3 check_partition.py [seconds]

Needs networkx. It takes 40 seconds unless told otherwise. This is a test, not a proof: Lemma 2 rests
on a published theorem of Borodin, Kostochka and Toft, and the test guards against misreading it.

In the note there are three sets A2, A3, A4, and the rest should have degree at most 8. Here there are
k sets A_1, ..., A_k of high vertices, and the rest should have degree at most r. The set I1 is left
out, so the other vertices have degree at most k + r. For random graphs of this kind, every component
B of the graph on the other vertices is searched exhaustively:

1. Look for a division of B into V_1, ..., V_k and V_R, where V_j is independent and has no neighbour
   in A_j, and every subgraph of V_R has a vertex of degree less than r.
2. If there is none, some end block D of B must be complete with at least r + 2 vertices, or all of its
   vertices except a cut vertex must have degree r in B and a neighbour in every A_j.
3. In the second case take a vertex x of D that is not a cut vertex, divide B - x, put x into V_R, and
   move vertices into the sets as in the proof. Every r-regular component of V_R without a cut vertex
   must be D.
"""

import itertools
import random
import sys
import time
from collections import Counter

import networkx as nx


def random_graph(rng, low, high, k, top):
    """High vertices 0..high-1 with a proper k-colouring; the others have degree at most top."""
    colour = [rng.randrange(k) for _ in range(high)]
    graph = nx.empty_graph(high + low)
    graph.add_edges_from((a, b) for a, b in itertools.combinations(range(high), 2)
                         if colour[a] != colour[b] and rng.random() < 0.6)
    others = range(high, high + low)
    classes = [[a for a in range(high) if colour[a] == j] for j in range(k)]
    if rng.random() < 0.5:                      # most vertices get a neighbour in every class
        for v in others:
            if rng.random() < 0.85:
                graph.add_edges_from((rng.choice(c), v) for c in classes if c)
    else:
        p = rng.choice([0.2, 0.5])
        for v in others:
            for a in range(high):
                if rng.random() < p and graph.degree(v) < top:
                    graph.add_edge(a, v)
    pairs = list(itertools.combinations(others, 2))
    rng.shuffle(pairs)
    for u, v in pairs:
        if graph.degree(u) < top and graph.degree(v) < top:
            graph.add_edge(u, v)
    return graph, colour


def sparse(near, part, r):
    """Does every nonempty subgraph on part have a vertex of degree less than r?"""
    part = set(part)
    while part:
        v = next((v for v in part if len(near[v] & part) < r), None)
        if v is None:
            return False
        part.discard(v)
    return True


def divide(near, component, free, r):
    """Exhaustive search for step 1. free[v] lists the sets in which v has no neighbour."""
    order, place = sorted(component, key=lambda v: len(free[v])), {}

    def extend(i, rest):
        if not sparse(near, rest, r):
            return False
        if i == len(order):
            return True
        v = order[i]
        for j in free[v]:
            if all(place.get(u) != j for u in near[v]):
                place[v] = j
                if extend(i + 1, rest):
                    return True
                del place[v]
        place[v] = "R"
        if extend(i + 1, rest | {v}):
            return True
        del place[v]
        return False

    return place if extend(0, frozenset()) else None


def test(graph, colour, r, k, count):
    high = len(colour)
    near = {v: set(graph[v]) for v in graph}
    free = {v: [j for j in range(k) if all(colour[a] != j for a in near[v] if a < high)] for v in graph}
    rest = graph.subgraph(range(high, len(graph)))
    for component in nx.connected_components(rest):
        count["components"] += 1
        if divide(near, component, free, r):
            continue
        count["not divisible"] += 1
        piece = rest.subgraph(component)
        cut = set(nx.articulation_points(piece))
        ends = [d for d in nx.biconnected_components(piece) if len(d & cut) <= 1]
        full = [d for d in ends if len(d) > 2 and all(len(near[v] & component) == r and not free[v] for v in d - cut)]
        if not full:
            assert any(len(d) >= r + 2 and all(d - {v} <= near[v] for v in d) for d in ends)
            count["large clique"] += 1
            continue
        block = full[0]
        x = min(block - cut)
        place = divide(near, component - {x}, free, r)
        assert place is not None
        left = {v for v in place if place[v] == "R"} | {x}
        while True:
            move = next(((v, j) for v in left for j in free[v] if all(place.get(u) != j for u in near[v])), None)
            if move is None:
                break
            place[move[0]] = move[1]
            left.discard(move[0])
        assert all(len(near[v] & left) <= r for v in left)
        for part in nx.connected_components(graph.subgraph(left)):
            if all(len(near[v] & part) == r for v in part) and nx.is_biconnected(graph.subgraph(part)):
                assert part == block
                count["regular part left, equal to D"] += 1


if __name__ == "__main__":
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 40
    for r, k, biggest in ((3, 1, 10), (3, 2, 10), (2, 3, 10), (4, 3, 10)):
        rng, count, start = random.Random(100 * r + k), Counter(), time.time()
        while time.time() - start < seconds / 4:
            graph, colour = random_graph(rng, rng.randint(4, biggest), rng.randint(0, 5), k, r + k)
            test(graph, colour, r, k, count)
            count["graphs"] += 1
        print(f"r = {r}, k = {k}:", ", ".join(f"{count[name]} {name}" for name in (
            "graphs", "components", "not divisible", "large clique", "regular part left, equal to D")))
    print("no exception found")
