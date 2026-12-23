"""Independent review checks for CLM-0157 (README.md) that check_delta12.py does not make.

    python review_clm0157.py [SECONDS]      default 60

1. Geometry (Lemma 1 and Step 2 of Theorem 1). Random biplanar graphs are built around random
   splits of K9 - e, with up to 9 further vertices and as many edges as fit. For every outside
   vertex s:
   - adding a vertex z joined to B1(s) | B2(s) inside R keeps both layers planar (Lemma 1(a));
   - some core vertex is free for s (Step 2);
   - for every vertex x of R that is free for s, x and s are not adjacent, and identifying them in
     G - (R - x) keeps both layers planar (Lemma 1(b)).
2. The same for a K8, as in Section 3: some vertex of the K8 is free for s.
3. The K8 pair sharing three vertices (Agent 4, used in Section 4). R = K3 v (K5 + K5) with full
   lists on the K3 and palettes of at most five colours elsewhere fails to colour exactly when all
   palettes on one K5 are one 5-set, all on the other are another, and the two are disjoint. The
   exact colouring test here is a direct search, not the note's argument.

These test the proof's steps on examples. They do not replace the proof.
"""

import itertools
from pathlib import Path
import random
import sys
import time

import networkx as nx
from pysat.solvers import Glucose4

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import earth_moon_planar as planarity  # noqa: E402  (native when built, NetworkX otherwise)


def planar(edges):
    return nx.check_planarity(nx.Graph(edges))[0]


def random_split(n, edges, rng):
    """A random split of a small biplanar graph: SAT with Kuratowski cuts and random phases."""
    edges = list(edges)
    rng.shuffle(edges)
    with Glucose4() as sat:
        sat.add_clause([len(edges), -len(edges)])
        sat.set_phases([i if rng.random() < 0.5 else -i for i in range(1, len(edges) + 1)])
        seed = rng.randrange(1, 10**6)
        while sat.solve():
            model = set(sat.get_model())
            layers = [[e for i, e in enumerate(edges, 1) if (i in model) == side] for side in (True, False)]
            cuts = [cut for layer in layers for cut in planarity.kuratowski(n, layer, 4, 2, seed)]
            if not cuts:
                assert all(map(planar, layers))
                return layers
            where = {e: i for i, e in enumerate(edges, 1)}
            for cut in cuts:
                row = [where[tuple(e)] for e in cut]
                sat.add_clause(row)
                sat.add_clause([-x for x in row])
    raise AssertionError("not biplanar")


def grow(layers, base, n, rng):
    """Add vertices base..n-1 and random edges, never inside the base."""
    graphs = [nx.Graph(layer) for layer in layers]
    for g in graphs:
        g.add_nodes_from(range(n))
    pairs = [(u, v) for u, v in itertools.combinations(range(n), 2) if v >= base]
    rng.shuffle(pairs)
    keep = rng.choice((0.4, 0.7, 1.0))
    for u, v in pairs:
        if rng.random() > keep:
            continue
        for g in rng.sample(graphs, 2):
            g.add_edge(u, v)
            if nx.check_planarity(g)[0]:
                break
            g.remove_edge(u, v)
    return graphs


def reach(layer, board, s):
    """K_i(s) and B_i(s): the component of s off the board, and the board vertices next to it."""
    part = nx.node_connected_component(layer.subgraph(set(layer) - board), s)
    return part, {v for u in part for v in layer[u] if v in board}


def identify(layer, board, x, s):
    """The layer without board - x, with x renamed to s."""
    kept = layer.subgraph((set(layer) - board) | {x})
    return nx.Graph((s if u == x else u, s if v == x else v) for u, v in kept.edges)


def geometry(rng, stop, size, missing):
    """Parts 1 and 2: `size` vertices, complete but for `missing`."""
    clique = [e for e in itertools.combinations(range(size), 2) if e not in missing]
    core = set(range(size)) - {v for e in missing for v in e}
    board = set(range(size))
    graphs = tested = free_total = merged = 0
    while time.time() < stop:
        n = size + rng.randrange(1, 10)
        layers = grow(random_split(size, clique, rng), size, n, rng)
        graphs += 1
        for s in range(size, n):
            reached = set()
            for layer in layers:
                part, met = reach(layer, board, s)
                reached |= met
                # Lemma 1(a), one layer: contracting K_i(s) gives L_i[R] plus z joined to B_i(s).
                small = [e for e in layer.edges if board.issuperset(e)] + [(v, "z") for v in met]
                assert planar(small), (n, s)
            free = board - reached
            assert free & core, (n, s, [sorted(g.edges) for g in layers])
            tested += 1
            free_total += len(free & core)
            for x in free:
                assert not any(g.has_edge(x, s) for g in layers)
                assert all(planar(identify(g, board, x, s).edges) for g in layers)
                merged += 1
    return (f"{graphs} random biplanar graphs, {tested} outside vertices: each has a free vertex among the "
            f"{len(core)} core vertices ({free_total / max(tested, 1):.1f} on average); {merged} identifications, all biplanar")


def distinct_choices(lists):
    """All sets of colours used by some system of distinct representatives of five lists."""
    found = {frozenset()}
    for options in lists:
        found = {used | {c} for used in found for c in options - used}
    return found


def pair_colours(first, second):
    """Whether K3 v (K5 + K5) colours: the two K5s may use at most eight of the eleven colours."""
    one, two = distinct_choices(first), distinct_choices(second)
    return any(len(a | b) <= 8 for a in one for b in two)


def near(rng, base):
    """A palette of at most five colours, usually `base` or close to it."""
    out = set(base)
    if rng.random() < 0.15:
        for _ in range(rng.choice((1, 1, 2))):
            out ^= {rng.randrange(11)}
    while len(out) > 5:
        out.discard(rng.choice(sorted(out)))
    return frozenset(out)


def shared_three(rng, stop):
    everything = frozenset(range(11))
    tried = blocked = 0
    while time.time() < stop:
        order = rng.sample(range(11), 11)
        one = order[:5]
        two = order[5:10] if rng.random() < 0.8 else rng.sample(range(11), 5)
        first, second = [near(rng, one) for _ in range(5)], [near(rng, two) for _ in range(5)]
        works = pair_colours([everything - p for p in first], [everything - p for p in second])
        rigid = (len(set(first)) == len(set(second)) == 1 and len(first[0]) == len(second[0]) == 5
                 and not first[0] & second[0])
        assert works != rigid, (first, second)
        tried += 1
        blocked += not works
    return f"K8 pair sharing three: {tried} palette families, {blocked} fail, each exactly as Agent 4 says"


def main():
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 60
    rng = random.Random(7)
    print("K9 - e:", geometry(rng, time.time() + seconds / 3, 9, {(0, 1)}), flush=True)
    print("K8:", geometry(rng, time.time() + seconds / 3, 8, set()), flush=True)
    print(shared_three(rng, time.time() + seconds / 3), flush=True)


if __name__ == "__main__":
    main()
