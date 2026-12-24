#!/usr/bin/env python3
"""Tests Theorem 12 of FOUR_HIGH_VERTICES.md: an independent set L and disjoint K8s in a biplanar graph.

Theorem: some independent set contains L and meets all the K8s except at most 2(|L| - 1).

1. Sharpness.  Builds biplanar graphs with |L| = 2, 3, 4 and 2(|L| - 1) K8s in which every vertex of every K8 has a neighbour
   in L.  So no independent set that contains L meets any of them.
2. Random test.  Builds random biplanar graphs from K8s and a set L, adding edges to the two layers as long as they stay planar.
   Finds the largest number of K8s that can be met, by going through all choices, and compares it with the theorem.
3. The process in the proof, on the same graphs: it must never drop more than 2(|L| - 1) K8s.

Needs networkx.  About 40 seconds.
"""
import itertools
import random
import sys
import time

import networkx as nx


def planar(graph):
    return nx.check_planarity(graph)[0]


def random_split(vertices, missing, rng):
    """A random split of the complete graph on the vertices, without the edge `missing`, into two planar graphs."""
    pairs = [e for e in itertools.combinations(vertices, 2) if set(e) != set(missing)]
    while True:
        rng.shuffle(pairs)
        one, two = nx.Graph(), nx.Graph()
        one.add_nodes_from(vertices), two.add_nodes_from(vertices)
        for e in pairs:
            one.add_edge(*e)
            if not planar(one):
                one.remove_edge(*e)
                two.add_edge(*e)
        if planar(two):
            return one, two


def union(graphs):
    out = nx.Graph()
    for g in graphs:
        out.add_nodes_from(g)
        out.add_edges_from(g.edges)
    return out


def most_met(graph, L, cliques):
    """The largest number of cliques that an independent set containing L can meet."""
    free = [[q for q in Q if not any(graph.has_edge(q, w) for w in L)] for Q in cliques]
    best = 0

    def go(i, chosen):
        nonlocal best
        if len(chosen) + len(cliques) - i <= best:
            return
        if i == len(cliques):
            best = len(chosen)
            return
        for q in free[i]:
            if not any(graph.has_edge(q, c) for c in chosen):
                go(i + 1, chosen + [q])
        go(i + 1, chosen)
    go(0, [])
    return best


def process(layers, L, cliques):
    """The process in the proof of the theorem.  Returns the chosen vertices and the number of dropped cliques."""
    layers, left = [g.copy() for g in layers], [list(Q) for Q in cliques]
    parts, dropped = {w: [w] for w in L}, 0
    with_L = lambda: sum(any(w in c for w in L) for g in layers for c in nx.connected_components(g))
    p = with_L()
    while left:
        for Q in left:
            for x in Q:
                rest = [g.subgraph(set(g) - (set(Q) - {x})) for g in layers]
                if not any(nx.node_connected_component(g, x) & set(L) for g in rest):
                    break                                                   # x is not linked to L
            else:
                continue
            w = L[0]
            parts[w].append(x)
            layers = [nx.contracted_nodes(nx.Graph(g), w, x, self_loops=False, copy=True) for g in rest]
            left.remove(Q)
            assert all(planar(g) for g in layers) and with_L() >= p
            break
        else:
            Q = left.pop()                                                  # all are linked: drop any one
            layers = [nx.Graph(g.subgraph(set(g) - set(Q))) for g in layers]
            dropped += 1
            assert with_L() > p
        p = with_L()
    return [x for xs in parts.values() for x in xs], dropped


def sharp(size, rng):
    """A path w_0, ..., w_{size-1}.  For consecutive u, v there are two K8s: u is joined to seven vertices and v to the eighth."""
    L = [("w", i) for i in range(size)]
    layers, cliques = [[], []], []
    for i in range(size - 1):
        for swap in (0, 1):
            Q = [("q", i, swap, k) for k in range(8)]
            split = random_split(Q + [L[i]], (L[i], Q[0]), rng)
            layers[swap] += [split[0], nx.Graph([(Q[0], L[i + 1])])]       # both ends are attached in one layer only
            layers[1 - swap].append(split[1])
            cliques.append(Q)
    layers = [union(g) for g in layers]
    for g in layers:
        g.add_nodes_from(L)
    G = union(layers)
    assert all(planar(g) for g in layers) and not any(G.has_edge(*e) for e in itertools.combinations(L, 2))
    assert all(G.subgraph(Q).number_of_edges() == 28 and all(any(G.has_edge(q, w) for w in L) for q in Q) for Q in cliques)
    return layers, L, cliques


def random_graph(rng):
    L = [("w", i) for i in range(rng.choice((1, 2, 2, 3)))]
    cliques = [[("q", i, k) for k in range(8)] for i in range(rng.choice((2, 3, 4)))]
    splits = [random_split(Q, (), rng) for Q in cliques]
    layers = [union([s[i] for s in splits]) for i in (0, 1)]
    for g in layers:
        g.add_nodes_from(L)
    side = {q: i for i, Q in enumerate(cliques) for q in Q}
    pairs = [(q, w) for q in side for w in L] * rng.choice((1, 3)) + [e for e in itertools.combinations(side, 2) if side[e[0]] != side[e[1]]]
    rng.shuffle(pairs)
    for e in pairs[:rng.choice((60, 120, 200))]:
        for g in rng.sample(layers, 2):
            if not any(h.has_edge(*e) for h in layers):
                g.add_edge(*e)
                if not planar(g):
                    g.remove_edge(*e)
    return layers, L, cliques


if __name__ == "__main__":
    start, rng = time.time(), random.Random(12)
    for size in (2, 3, 4):
        layers, L, cliques = sharp(size, rng)
        assert most_met(union(layers), L, cliques) == 0 and process(layers, L, cliques)[1] == len(cliques) == 2 * size - 2
        print(f"|L| = {size}: a biplanar graph with {len(cliques)} K8s, none of which can be met")
    count = {}
    for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 else 150):
        layers, L, cliques = random_graph(rng)
        G = union(layers)
        missed = len(cliques) - most_met(G, L, cliques)
        chosen, dropped = process(layers, L, cliques)
        assert missed <= dropped <= 2 * len(L) - 2 and set(L) <= set(chosen) and len(chosen) == len(L) + len(cliques) - dropped
        assert G.subgraph(chosen).number_of_edges() == 0
        count[len(L), missed] = count.get((len(L), missed), 0) + 1
    print("random graphs by (|L|, number of K8s that must be missed):", dict(sorted(count.items())), f"{time.time() - start:.0f} s")
