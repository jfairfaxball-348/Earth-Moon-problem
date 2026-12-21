"""Computational checks of the two steps of the low-K8 theorem that a reviewer was asked to look at.

    python check_low_k8.py [SECONDS]

1. Identification. In random biplanar graphs that contain a K8 Q, every vertex s outside Q has an
   x in Q such that identifying x with s in G - (Q - x) keeps both layers planar, and in the
   result s sees every neighbour of x outside Q.
2. Hall count. For every excess vector with e_j <= j - 2 (j = 2..8), ties included, lists of size
   7 - e(q) whose union has at least eight colours always have distinct representatives. All
   vectors are tried, with random lists drawn from few colours so that they overlap heavily. For
   each vector that breaks the condition at some j, a list family without representatives exists.

These are sanity checks of a hand proof, not a replacement for it.
"""

from itertools import combinations, combinations_with_replacement
import random
import sys
import time

import networkx as nx

Q = range(8)
# Two planar graphs on 0..7 whose union is K8: a triangulation and its complement.
FIRST = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (1, 2), (1, 5), (1, 6), (2, 3), (2, 6), (2, 7),
         (3, 4), (3, 7), (4, 5), (4, 7), (5, 6), (5, 7), (6, 7)]


def planar(graph):
    return nx.check_planarity(graph)[0]


def random_layers(n, rng):
    """Two planar layers on 0..n-1 whose union contains K8 on 0..7, filled greedily at random."""
    order = list(Q)
    rng.shuffle(order)
    layers = [nx.Graph(), nx.Graph()]
    for layer in layers:
        layer.add_nodes_from(range(n))
    first = {tuple(sorted(e)) for e in FIRST}
    for u, v in combinations(Q, 2):
        layers[(u, v) not in first].add_edge(order[u], order[v])
    assert all(map(planar, layers))
    pairs = [e for e in combinations(range(n), 2) if e[1] > 7]
    rng.shuffle(pairs)
    for u, v in pairs[:rng.randrange(len(pairs) // 2, len(pairs) + 1)]:
        for i in rng.sample((0, 1), 2):
            layers[i].add_edge(u, v)
            if planar(layers[i]):
                break
            layers[i].remove_edge(u, v)
    return layers


def identify(layers, s, x):
    """The layers of G - (Q - x) with x identified with s, or None if one is not planar."""
    out = []
    for layer in layers:
        part = layer.subgraph(set(layer).difference(Q) | {x})
        joined = nx.contracted_nodes(part, s, x, self_loops=False, copy=True)
        if not planar(joined):
            return None
        out.append(joined)
    return out


def separated(layers, s, x):
    """x and s lie in different components of L_i - (Q - x) for both i."""
    return not any(nx.has_path(layer.subgraph(set(layer).difference(Q) | {x}), s, x) for layer in layers)


def check_identification(seconds, seed=1):
    rng, stop = random.Random(seed), time.time() + seconds
    graphs = pairs = tight = 0
    while time.time() < stop:
        n = rng.randrange(9, 17)
        layers = random_layers(n, rng)
        graphs += 1
        union = nx.compose(*layers)
        tight = max(tight, union.number_of_edges() - (6 * n - 12))
        for s in range(8, n):
            good = [x for x in Q if separated(layers, s, x)]
            assert good, "the K9 contraction step fails"
            for x in good:
                assert not union.has_edge(s, x)
                merged = identify(layers, s, x)
                assert merged is not None, "identifying x with s broke planarity"
                f = nx.compose(*merged)
                assert set(f) == set(range(8, n))
                assert all(f.has_edge(*e) for e in union.subgraph(range(8, n)).edges)
                assert set(union[x]).difference(Q) <= set(f[s])
            pairs += 1
    print(f"identification: {graphs} random biplanar graphs with a K8 (9-16 vertices, edge count "
          f"at best {-tight} below 6n - 12), {pairs} outside vertices, all with a valid x")


def representatives(lists):
    match = {}

    def place(q, seen):
        for c in lists[q]:
            if c not in seen:
                seen.add(c)
                if c not in match or place(match[c], seen):
                    match[c] = q
                    return True
        return False

    return all(place(q, set()) for q in range(len(lists)))


def check_hall(per_vector=400, seed=1):
    rng = random.Random(seed)
    good = bad = 0
    for e in combinations_with_replacement(range(8), 8):
        if all(e[j - 1] <= j - 2 for j in range(2, 9)):
            good += 1
            tried = 0
            while tried < per_vector:
                colours = range(rng.choice((8, 8, 8, 9, 10, 11)))
                lists = [rng.sample(colours, 7 - x) for x in e]
                if len(set().union(*lists)) < 8:
                    continue
                tried += 1
                assert representatives(lists), (e, lists)
        else:
            bad += 1
            # The first j with e_j >= j - 1: the 9 - j vertices of largest excess get lists inside
            # one set of max(0, 8 - j) colours, one too few.
            j = next(j for j in range(2, 9) if e[j - 1] >= j - 1)
            lists = [list(range(10, 17))[:7 - x] if i < j - 1 else list(range(7 - x)) for i, x in enumerate(e)]
            assert not representatives(lists), (e, lists)
    print(f"Hall count: {good} excess vectors satisfy the condition, {per_vector} list families each, "
          f"all with representatives; each of the other {bad} vectors (entries 0..7) has a family without")


if __name__ == "__main__":
    check_identification(float(sys.argv[1]) if len(sys.argv) > 1 else 30)
    check_hall()
