#!/usr/bin/env python3
"""Checks for lone K8s (README.md, Section 5).

    check_lone_k8.py face      no layer of K8 has seven vertices on one face
    check_lone_k8.py splits    every split of K8, and what one outside vertex can
                               reach in each layer (about seven minutes)
    check_lone_k8.py example   lone-k8-example.json: no two identifications are
                               possible at one vertex of its K8

An *identification* here merges two outside neighbours of the K8, or an outside
neighbour and a vertex of the K8, after deleting the other K8 vertices. It is possible
if the merged vertices are not adjacent and each of the two given layers stays planar.
Needs networkx.
"""
import functools
import itertools
import json
import pathlib
import sys
from collections import Counter

import networkx as nx

PAIRS = list(itertools.combinations(range(8), 2))


def planar(edges):
    return nx.check_planarity(nx.Graph(list(edges)))[0]


# ------------------------------------------------------------------ seven on a face

@functools.lru_cache(None)
def polygon(vs):
    """All triangulations of a convex polygon, as sets of diagonals."""
    if len(vs) <= 3:
        return [frozenset()]
    out = []
    for k in range(1, len(vs) - 1):
        cut = {frozenset(e) for e in ((vs[0], vs[k]), (vs[k], vs[-1]))}
        cut -= {frozenset(vs[:2]), frozenset(vs[-2:])}
        out += [frozenset(cut | a | b) for a in polygon(vs[:k + 1]) for b in polygon(vs[k:])]
    return out


def face():
    """If seven vertices lie on one face, join them in cyclic order and add edges until
    the layer is a triangulated heptagon 0..6 with the vertex 7 inside. The other layer
    has at least the edges of K8 that are left. They never form a planar graph."""
    k8 = {frozenset(e) for e in PAIRS}
    rim = {frozenset((i, (i + 1) % 7)) for i in range(7)}
    layers = set()
    for d in range(3, 8):
        for link in itertools.combinations(range(7), d):
            pockets = []
            for a, b in zip(link, link[1:] + link[:1]):
                side = [a]
                while side[-1] != b:
                    side.append((side[-1] + 1) % 7)
                pockets.append([t | {frozenset((a, b))} for t in polygon(tuple(side))])
            for choice in itertools.product(*pockets):
                layer = rim.union({frozenset((7, v)) for v in link}, *choice)
                if len(layer) == 14:
                    layers.add(frozenset(layer))
    good = sum(planar(map(tuple, k8 - l)) for l in layers)
    print(f"{len(layers)} triangulated heptagons with one inner vertex; the rest of K8 is planar for {good}")
    k7 = {e for e in k8 if 7 not in e}
    control = sum(planar(map(tuple, k7 - rim - t)) for t in polygon(tuple(range(7))))
    print(f"control, K7 with all seven vertices on a face: possible for {control} of 42 triangulated heptagons")
    return len(layers) == 330 and good == 0 and control == 42


# ------------------------------------------------------------------ all splits of K8

def reach(edges):
    """The maximal vertex sets that one outside component can reach in this layer."""
    top = []
    for r in range(8, 2, -1):
        for B in itertools.combinations(range(8), r):
            if not any(set(B) <= m for m in top) and planar(edges + [(8, q) for q in B]):
                top.append(set(B))
    return top


def splits():
    """Grow planar graphs on eight vertices edge by edge, up to isomorphism, and keep
    those whose complement is planar."""
    def add(level, H):
        key = nx.weisfeiler_lehman_graph_hash(H, iterations=3)
        if not any(nx.is_isomorphic(H, K) for K in level.setdefault(key, [])):
            level[key].append(H)
    level, found = {"": [nx.empty_graph(8)]}, []
    for m in range(1, 15):
        new = {}
        for H in itertools.chain(*level.values()):
            for e in nx.non_edges(H):
                K = H.copy()
                K.add_edge(*e)
                if nx.check_planarity(K)[0]:
                    add(new, K)
        level = new
        good = [H for H in itertools.chain(*level.values()) if nx.check_planarity(nx.complement(H))[0]]
        if m == 14:                             # equal sizes: count each split once
            once = {}
            for H in good:
                if not any(nx.is_isomorphic(nx.complement(H), K) for v in once.values() for K in v
                           if not nx.is_isomorphic(H, K)):
                    add(once, H)
            good = list(itertools.chain(*once.values()))
        found += good
    sizes, most = Counter(), Counter()
    for H in found:
        sizes[H.number_of_edges()] += 1
        for a in reach(list(H.edges)):
            for b in reach(list(nx.complement(H).edges)):
                most[tuple(sorted((len(a), len(b)), reverse=True)), len(a | b)] += 1
    print(f"{len(found)} splits, by edges in the smaller layer: {dict(sorted(sizes.items()))}")
    print("largest reaches of one outside vertex in the two layers:", max(k for k, _ in most),
          "; most vertices reached in all:", max(u for _, u in most))
    return len(found) == 1104 and max(k for k, _ in most) == (6, 5) and max(u for _, u in most) == 7


# ------------------------------------------------------------------ the example

class Example:
    def __init__(self, data, drop_layer1=False):
        self.Q = set(data["k8"])
        self.layers = [[tuple(e) for e in data[k]] for k in ("layer1", "layer2")]
        if drop_layer1:
            self.layers[0] = [e for e in self.layers[0] if self.Q & set(e)]
        self.G = nx.Graph(self.layers[0] + self.layers[1])
        self.N = {q: sorted(set(self.G[q]) - self.Q) for q in self.Q}
        self.cache = {}

    def possible(self, *classes):
        key = frozenset(map(frozenset, classes))
        if key not in self.cache:
            self.cache[key] = self.test(classes)
        return self.cache[key]

    def test(self, classes):
        kept = {v for c in classes for v in c} & self.Q
        for c in classes:
            if any(self.G.has_edge(a, b) for a, b in itertools.combinations(c, 2)
                   if not {a, b} <= self.Q):
                return False
        name = {v: min(c) for c in classes for v in c}
        gone = self.Q - kept
        return all(planar((name.get(a, a), name.get(b, b)) for a, b in layer
                          if a not in gone and b not in gone and not {a, b} <= self.Q)
                   for layer in self.layers)

    def reached(self, s):
        """B1(s) and B2(s)."""
        out = []
        for layer in self.layers:
            J = nx.Graph(e for e in layer if not self.Q & set(e))
            J.add_node(s)
            K = nx.node_connected_component(J, s)
            out.append({q for e in layer for q, t in (e, e[::-1]) if q in self.Q and t in K})
        return out

    def pairs_at(self, q):
        """Every way to make two identifications that involve outside neighbours of q."""
        for s, t in itertools.combinations(self.N[q], 2):
            for x, y in itertools.product(self.Q, repeat=2):
                yield ({s, t, x},) if x == y else ({s, x}, {t, y})
            rest = [u for u in self.N[q] if u not in (s, t)]
            for u in rest:
                yield ({s, t, u},)
                for x in self.Q:
                    yield {s, t}, {u, x}
            for u, v in itertools.combinations(rest, 2):
                yield {s, t}, {u, v}

    def count(self):
        tried = done = 0
        for q in self.Q:
            for classes in self.pairs_at(q):
                tried += 1
                done += self.possible(*classes)
        return tried, done


def example():
    data = json.loads(pathlib.Path(__file__).with_name("lone-k8-example.json").read_text())
    E = Example(data)
    G, Q = E.G, E.Q
    ok = (G.number_of_edges() == sum(map(len, E.layers)) and all(map(planar, E.layers))
          and all(G.has_edge(a, b) for a, b in itertools.combinations(Q, 2)))
    degrees = Counter(d for _, d in G.degree)
    print(f"{len(G)} vertices, {G.number_of_edges()} edges, two planar layers, degrees {dict(sorted(degrees.items()))}")
    ok &= max(degrees) == 12 and all(G.degree(q) == 12 for q in Q)
    for i, layer in enumerate(E.layers):
        J = nx.Graph(e for e in layer if not Q & set(e))
        assert set(J) == set(G) - Q
        for K in nx.connected_components(J):
            print(f"  layer {i + 1}: outside component with {len(K)} vertices, reaching",
                  sorted({q for e in layer for q, s in (e, e[::-1]) if q in Q and s in K}))
    sites = sorted(set().union(*E.N.values()))
    links = free = 0
    for s in sites:
        B = set().union(*E.reached(s))
        targets = [x for x in Q if not G.has_edge(s, x)]
        links += sum(E.possible({s, x}) for x in targets)
        free += len(Q - B)
        ok &= all(E.possible({s, x}) for x in Q - B)
    print(f"  single links: {links} possible at {len(sites)} outside neighbours; Lemma 1 alone gives {free}")
    tried, done = E.count()
    print(f"  pairs of identifications at one vertex of the K8: {tried} tried, {done} possible")
    ok &= done == 0 and links > free
    c_tried, c_done = Example(data, drop_layer1=True).count()
    print(f"  control, without the layer-1 edges between outside vertices: {c_done} of {c_tried} are possible")
    return ok and c_done > 0


if __name__ == "__main__":
    modes = {"face": face, "splits": splits, "example": example}
    if len(sys.argv) != 2 or sys.argv[1] not in modes:
        sys.exit(__doc__)
    good = modes[sys.argv[1]]()
    print("OK" if good else "FAILED")
    sys.exit(0 if good else 1)
