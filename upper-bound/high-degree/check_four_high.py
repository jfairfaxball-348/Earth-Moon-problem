#!/usr/bin/env python3
"""Checks for FOUR_HIGH.md (four mutually adjacent high vertices).

    python check_four_high.py obstruction   # K4 v kK4: layers, and which k defeat the method
    python check_four_high.py random [N]    # random tests of Proposition 1 (default N = 3000)
    python check_four_high.py all

Needs networkx and python-sat (the repository's .venv has both). Each part
takes well under a minute. The random part tests a hand proof; it proves nothing.

The method being tested: three disjoint independent "cores" J1, J2, J3 in a
local configuration. A high vertex h outside the cores is fine when
sum_i max(1, |N(h) & J_i|) >= deg(h) - 9. By the cores lemma in FOUR_HIGH.md
this is exactly what "three successive independent sets leave maximum
degree 9" needs, as long as every other vertex has degree at most 12.
"""
import itertools
import random
import sys

import networkx as nx
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153


def cores(G, high_deg):
    """Return three cores (lists) satisfying the high-vertex condition, or None.

    G: the local configuration (it must contain every neighbour of each high vertex).
    high_deg: {h: degree of h}; the condition is checked for these vertices only.
    """
    nodes = list(G)
    var = {}
    top = 0

    def new():
        nonlocal top
        top += 1
        return top

    for v in nodes:
        for i in range(3):
            var[v, i] = new()
    clauses = []
    for v in nodes:
        for i, j in itertools.combinations(range(3), 2):
            clauses.append([-var[v, i], -var[v, j]])
    for u, v in G.edges():
        for i in range(3):
            clauses.append([-var[u, i], -var[v, i]])
    for h, d in high_deg.items():
        assert G.degree(h) == d, "a high vertex must have all its neighbours in the configuration"
        need = d - 9
        r = new()  # r -> h lies in a core
        clauses.append([-r] + [var[h, i] for i in range(3)])
        y = []
        for i in range(3):
            yi = new()  # y_i >= [h has a neighbour in J_i]
            y.append(yi)
            for u in G[h]:
                clauses.append([-var[u, i], yi])
        z = []
        for _ in range(need):
            zk = new()
            z.append(zk)
            clauses.append([-zk, r])
        lits = [var[u, i] for u in G[h] for i in range(3)] + [-yi for yi in y] + z
        enc = CardEnc.atleast(lits=lits, bound=need, top_id=top, encoding=EncType.seqcounter)
        top = max(top, enc.nv)
        clauses.extend(enc.clauses)
    with Cadical153(bootstrap_with=clauses) as s:
        if not s.solve():
            return None
        model = set(l for l in s.get_model() if l > 0)
    J = [[v for v in nodes if var[v, i] in model] for i in range(3)]
    assert verify_cores(G, high_deg, J)
    return J


def verify_cores(G, high_deg, J):
    """Independent check of a claimed solution, without the solver."""
    seen = set()
    for core in J:
        assert not seen & set(core)
        seen |= set(core)
        for u, v in itertools.combinations(core, 2):
            assert not G.has_edge(u, v)
    for h, d in high_deg.items():
        if h in seen:
            continue
        loss = sum(max(1, len(set(G[h]) & set(core))) for core in J)
        assert loss >= d - 9, (h, loss, d)
    return True


# ---------------------------------------------------------------- obstruction

def k4_join_kk4(k):
    """K4 v kK4 with two explicit planar layers. Hubs are 'a','b','c','d'."""
    hubs = ["a", "b", "c", "d"]
    Q = [[(i, j) for j in range(4)] for i in range(k)]
    L1, L2 = nx.Graph(), nx.Graph()
    order1 = [v for q in Q for v in q]                         # path 0-1-2-3 of each K4
    order2 = [v for q in Q for v in (q[2], q[0], q[3], q[1])]  # complementary path 2-0-3-1
    for x in order1:
        L1.add_edge("a", x)
        L1.add_edge("b", x)
    for x in order2:
        L2.add_edge("c", x)
        L2.add_edge("d", x)
    for q in Q:
        L1.add_edges_from([(q[0], q[1]), (q[1], q[2]), (q[2], q[3])])
        L2.add_edges_from([(q[2], q[0]), (q[0], q[3]), (q[3], q[1])])
    # c and d sit in layer 1 in a free face a-x-b-x' between two K4s; cd uses a free face of layer 2.
    L1.add_edges_from([("a", "b"), ("a", "c"), ("b", "c"), ("a", "d"), ("b", "d")])
    L2.add_edge("c", "d")
    G = nx.Graph()
    G.add_edges_from(L1.edges())
    G.add_edges_from(L2.edges())
    return G, L1, L2, hubs, Q


def check_obstruction():
    print("K4 v kK4: four hubs of degree 4k+3, each joined to k disjoint K4s.")
    results = {}
    for k in range(1, 9):
        G, L1, L2, hubs, Q = k4_join_kk4(k)
        assert nx.check_planarity(L1)[0] and nx.check_planarity(L2)[0]
        assert not set(map(frozenset, L1.edges())) & set(map(frozenset, L2.edges()))
        # the union is exactly K4 v kK4
        want = nx.Graph()
        T = [v for q in Q for v in q]
        want.add_edges_from(itertools.combinations(hubs, 2))
        want.add_edges_from((h, x) for h in hubs for x in T)
        for q in Q:
            want.add_edges_from(itertools.combinations(q, 2))
        assert set(map(frozenset, G.edges())) == set(map(frozenset, want.edges()))
        assert max(len(c) for c in nx.find_cliques(G)) == 8  # no K9
        J = cores(G, {h: G.degree(h) for h in hubs})
        results[k] = J is not None
        # hand count: with j hubs in cores the others lose at most j + k(3-j) neighbours, need 4k-6
        hand = any(j + k * (3 - j) >= 4 * k - 6 for j in range(4))
        assert hand == results[k], k
        print(f"  k={k}: {4*k+4} vertices, {G.number_of_edges()} edges, hub degree {4*k+3}, "
              f"layers planar, three sets {'exist' if J else 'do NOT exist'}")
    assert all(results[k] for k in range(1, 7)) and not results[7] and not results[8]
    print("  So k = 7 (32 vertices, hub degree 31) is the first k where no choice of three sets works.")


# ------------------------------------------------------------- random tests

def random_configuration(rng, eps, structured=False):
    """A K9-free local configuration around a K4 of hubs with degrees 12+eps[x].

    Every other vertex gets degree at most 12 inside the configuration. Edges
    among non-hubs are random, with planted cliques and repeated types, which
    are the hard cases of the proof. With structured=True the common
    neighbours T are as many as possible and induce disjoint K4s, and each
    hub's other neighbours form cliques of a single type: the pattern of the
    K4 v kK4 obstruction.
    """
    hubs = [0, 1, 2, 3]
    G = nx.complete_graph(4)
    need = {x: 9 + eps[x] for x in hubs}
    if structured:
        t = min(need.values()) - rng.choice([0, 0, 1, 2])
        t = max(t, 0)
        nodes = list(range(4, 4 + t))
        for i in range(0, t - t % 4, 4):
            G.add_edges_from(itertools.combinations(nodes[i:i + 4], 2))
        for u in nodes:
            G.add_edges_from((u, x) for x in hubs)
        nxt = 4 + t
        for x in hubs:
            rest = need[x] - t
            pq = rng.sample([y for y in hubs if y != x], 2)
            block = []
            for _ in range(rest):
                G.add_edges_from([(nxt, x)])
                block.append(nxt)
                nxt += 1
            for i in range(0, len(block), 5):  # cliques of <= 5 joined to x, p, q: K8 at most
                part = block[i:i + 5]
                G.add_edges_from(itertools.combinations(part, 2))
                G.add_edges_from((u, y) for u in part for y in pq if G.degree(y) < 12 + eps[y])
        # hubs p, q may have received extra edges above their degree budget: drop them again
        for y in hubs:
            extra = [u for u in G[y] if u not in hubs and not all(G.has_edge(u, z) for z in hubs)]
            while G.degree(y) > 12 + eps[y] and extra:
                G.remove_edge(y, extra.pop())
        # a hub below its budget gets fresh private neighbours
        for y in hubs:
            while G.degree(y) < 12 + eps[y]:
                G.add_edge(y, nxt)
                nxt += 1
        assert all(G.degree(x) == 12 + eps[x] for x in hubs)
        assert max(len(c) for c in nx.find_cliques(G)) <= 8
        assert all(G.degree(u) <= 12 for u in G if u not in hubs)
        return G
    t = rng.randint(0, min(need.values()))
    nxt = 4
    types = {}
    for _ in range(t):
        types[nxt] = set(hubs)
        nxt += 1
    for x in hubs:
        need[x] -= t
    favourite = {x: set(rng.sample([y for y in hubs if y != x], rng.choice([1, 2]))) | {x} for x in hubs}
    while any(need[x] > 0 for x in hubs):
        x = rng.choice([y for y in hubs if need[y] > 0])
        if rng.random() < 0.5:
            ty = {y for y in favourite[x] if need[y] > 0}
        else:
            ty = {x} | {y for y in hubs if y != x and need[y] > 0 and rng.random() < 0.4}
        if len(ty) == 4:
            ty.discard(rng.choice([y for y in hubs if y != x]))
        for y in ty:
            need[y] -= 1
        types[nxt] = ty
        nxt += 1
    for u, ty in types.items():
        for y in ty:
            G.add_edge(u, y)
    U = list(types)
    p = rng.choice([0.1, 0.3, 0.5, 0.7])
    for u, v in itertools.combinations(U, 2):
        if rng.random() < p:
            G.add_edge(u, v)
    for _ in range(rng.randint(0, 3)):  # planted cliques, often of one type
        size = rng.randint(3, 7)
        ty = rng.choice(list(types.values()))
        pool = [u for u in U if types[u] == ty] or U
        S = rng.sample(pool, min(size, len(pool)))
        G.add_edges_from(itertools.combinations(S, 2))
    for u in U:  # degree at most 12 for every non-hub
        while G.degree(u) > 12:
            w = rng.choice([w for w in G[u] if w not in hubs])
            G.remove_edge(u, w)
    while True:  # no K9; every K9 has at least five non-hubs, so a non-hub edge to drop
        big = next((c for c in nx.find_cliques(G) if len(c) >= 9), None)
        if big is None:
            break
        inner = [v for v in big if v not in hubs]
        G.remove_edge(*rng.sample(inner, 2))
    assert all(G.degree(x) == 12 + eps[x] for x in hubs)
    return G


def check_random(trials):
    rng = random.Random(20261223)
    counts = {"few >= 14": [0, 0], "all <= 14": [0, 0], "outside": [0, 0]}
    for n in range(trials):
        kind = n % 3
        if kind == 0:   # at most two hubs of degree >= 14, any degrees for those
            eps = [1, 1, rng.randint(1, 12), rng.randint(1, 12)]
        elif kind == 1:  # all four of degree 13 or 14
            eps = [rng.choice([1, 2]) for _ in range(4)]
        else:           # outside the proposition: three or four of degree >= 14, one >= 15
            eps = [rng.randint(2, 8), rng.randint(2, 8), rng.randint(3, 8), rng.choice([1, 2, 3])]
        rng.shuffle(eps)
        structured = (n // 3) % 2 == 1
        G = random_configuration(rng, dict(enumerate(eps)), structured)
        ok = cores(G, {x: G.degree(x) for x in range(4)}) is not None
        key = ["few >= 14", "all <= 14", "outside"][kind]
        counts[key][0] += 1
        counts[key][1] += ok
        if kind < 2:
            assert ok, ("Proposition 1 fails on", eps, sorted(G.edges()))
    for key, (tot, ok) in counts.items():
        print(f"  {key:10s}: {ok}/{tot} configurations have three suitable sets")
    print("  Every configuration within Proposition 1 passed (half random, half structured).")
    # Negative control: the structured pattern with all four hubs of large degree must fail sometimes.
    fails = 0
    for n in range(200):
        eps = [rng.randint(16, 24)] * 4
        G = random_configuration(rng, dict(enumerate(eps)), True)
        fails += cores(G, {x: G.degree(x) for x in range(4)}) is None
    print(f"  Control, four hubs of degree 28-36 in the structured pattern: {fails}/200 have no suitable sets.")
    assert fails > 0


def scan(samples=25):
    """Structured pattern with four equal hub degrees: where do failures start? Heuristic."""
    rng = random.Random(7)
    first = None
    for d in range(20, 34):
        fails = 0
        for _ in range(samples):
            G = random_configuration(rng, {x: d - 12 for x in range(4)}, True)
            fails += cores(G, {x: d for x in range(4)}) is None
        print(f"  hub degree {d}: {fails}/{samples} structured samples have no suitable sets")
        if fails and first is None:
            first = d
    print(f"  First failure at hub degree {first} (a search, not a proof of minimality).")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("obstruction", "all"):
        check_obstruction()
    if what in ("random", "all"):
        check_random(int(sys.argv[2]) if len(sys.argv) > 2 else 3000)
    if what in ("scan", "all"):
        scan()
