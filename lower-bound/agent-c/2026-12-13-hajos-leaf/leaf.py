"""Rebuild the shared-leaf calculation and replay each proof."""

import argparse
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

import networkx as nx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-13-hajos-four"))
from four import (
    complete,
    cone_check,
    connectivity,
    first_join,
    formula,
    get_seals,
    pair,
    representatives,
    special,
    twin_classes,
)
from proofs import verify

CONNECTED = {0, 2, 16, 18, 112, 114, 174, 472}
TRIANGLES = {46, 47, 52, 56, 60, 61, 108, 192, 244, 260, 299, 378, 490, 518, 722, 730}


def labels(mask):
    return {i for i in range(mask.bit_length()) if mask >> i & 1}


def stream(path):
    for line in path.read_bytes().splitlines():
        code, *m = line.split()
        g = nx.from_graph6_bytes(code)
        assert nx.to_graph6_bytes(g, header=False).strip() == code
        yield g, list(map(int, m))


def parts(path):
    for g, (t, x, b, r, a, s, m, y) in stream(path):
        assert 0 <= t <= 7
        F = first_join(t)[1]
        W = set(range(19 - t))
        e = tuple(sorted(labels(m)))
        assert len(e) == 2 and pair(x, b) in F and pair(x, b) != e
        if not y:
            assert set(g) == W and e in F and set(g.edges) == F - {pair(x, b), e}
            yield g, x, b, e, None, [(W, F)]
            continue
        Z = labels(y)
        assert set(g) == W | Z and len(Z) == 10 and r in Z and s in Z and a not in Z
        assert r != s and set(e) <= Z - {r, s}
        assert pair(r, a) in F and pair(x, b) != pair(r, a)
        assert pair(x, b) != pair(a, s)
        P = (F - {pair(r, a)}) | (complete(Z) - {pair(r, s)}) | {pair(a, s)}
        assert pair(x, b) in P and e in P and set(g.edges) == P - {pair(x, b), e}
        yield g, x, b, e, (r, a, s, Z), [(W, F), (set(g), P)]


def records(arms, path):
    for g, (i, j, *phi) in stream(path):
        L, x, b, e, info, sub = arms[i]
        R, y, c, other, rinfo, right = arms[j]
        assert len(phi) == len(set(phi)) == len(R)
        assert phi[y] == x and pair(*(phi[v] for v in other)) == e
        assert set(g) == set(L) | set(phi) and info is not None
        r, a, s, Z = info
        f = pair(r, a)
        if rinfo is not None:
            u, v, w, B = rinfo
            assert (phi[u], phi[v], phi[w], {phi[z] for z in B}) == info
        else:
            assert pair(b, phi[c]) == f
        assert len({x, b, phi[c]}) == 3

        def lift(E, phi=phi):
            return {pair(phi[u], phi[v]) for u, v in E}

        U = sub[0][1]
        V = lift(right[0][1])
        A = (U - {pair(x, b)}) | (V - {pair(x, phi[c])}) | {pair(b, phi[c])}
        assert e in A and f in A
        H = (A - {f}) | (complete(Z) - {pair(r, s)}) | {pair(a, s)}
        assert H - {e} == set(g.edges) and e in H
        assert H.isdisjoint({f, pair(r, s), pair(x, b), pair(x, phi[c])})
        data = []
        for T, E in sub + [({phi[v] for v in T}, lift(E)) for T, E in right]:
            missing = E - set(g.edges)
            assert len(missing) >= 2
            if len(missing) == 2:
                data.extend((d, tuple(sorted(T - set(d)))) for d in sorted(missing))
        yield g, data


# Enforce connectivity on the negative layer restricted to U
# by successively filling the neighbourhoods of eliminated vertices.
def connect(t, cs, g, U):
    var = {e: i for i, e in enumerate(sorted(g.edges), 1)}
    alive = set(U)
    D = {e: -y for e, y in var.items() if set(e) <= alive}
    while len(alive) > 1:
        x = min(
            sorted(alive), key=lambda x: sum(pair(x, j) in D for j in alive if j != x)
        )
        alive.remove(x)
        ns = sorted(j for j in alive if pair(j, x) in D)
        cs.append([D[pair(x, j)] for j in ns])
        for a, b in combinations(ns, 2):
            e = a, b
            p, q = D[pair(a, x)], D[pair(b, x)]
            old = [D[e]] if e in D else []
            t += 1
            cs.extend([[-t, *old, p], [-t, *old, q]])
            D[e] = t
    return t, cs


def frame(g, S):
    # An induced frame with at most two contacts besides the tips of a gap.
    E = set(g.edges)
    for e, bodies in S.items():
        for a, b in combinations(bodies, 2):
            B = set(e) | set(a) | set(b)
            if len(B) != 10 or B == set(g):
                continue
            missing = complete(B) - E
            if (
                len(missing) != 2
                or e not in missing
                or len(set.union(*map(set, missing))) != 4
            ):
                continue
            if len({v for v in B - set(e) if set(g[v]) - B}) <= 2:
                return True
    return False


def sharpness():
    # The two labelled layers on 0..18. Both strings use graph6 label order.
    alpha, beta = [
        nx.from_graph6_bytes(raw)
        for raw in (
            b"R~vMKYW?@?S?GDGA?@P?vG?i_UP?PO",
            b"R?G`qdf~wA?I_O_S_IGAG?QO@HkAk_",
        )
    ]
    for layer in (alpha, beta):
        assert set(layer) == set(range(19)) and layer.size() == 50
        planar, rotation = nx.check_planarity(layer)
        assert planar
        rotation.check_structure()
        assert {pair(x, y) for x, y in rotation.edges} == set(layer.edges)
    assert set(alpha.edges).isdisjoint(beta.edges)
    g = nx.compose(alpha, beta)
    B = set(range(10))
    assert complete(B) - set(g.edges) == {(2, 7), (3, 5)}
    assert {v for v in B if set(g[v]) - B} == {0, 2, 7, 9}
    assert 6 * len(g) - 12 - g.size() == 2
    assert frame(g, get_seals(g, 0))
    a, b = alpha.subgraph(B), beta.subgraph(B)
    assert a.degree(9) == 0 and b.degree(9) == 9 and list(b[0]) == [9]
    assert a.size() == 21 and b.size() == 22
    print("19 sites, two planar layers with 50 edges each, deficit 2")


def jobs(census, table):
    arms = list(parts(table))
    data = list(records(arms, census))
    assert len(arms) == 4057 and len(data) == 780
    counts = Counter()
    for i in representatives([g for g, m in data]):
        g, m = data[i]
        S = get_seals(g, 0)
        for e, T in m:
            S[e].add(T)
        d = 6 * len(g) - 12 - g.size()
        if i == 40:
            # special() verifies the contact lemma hypotheses on these labels.
            assert d == 3
            private = set(range(11, 17))
            assert all(
                set(c) <= private or private.isdisjoint(c) for c in twin_classes(g)
            )
            outside = set(g) - private - {0, 2, 3, 4}
            for tip in [0, 2]:
                t, cs = special(g, S, tip)
                if tip == 0:
                    t, cs = connect(t, cs, g, outside | {tip})
                yield f"contact-{tip}", (t, cs)
            counts["four contacts"] += 1
        elif d <= 1 and frame(g, S):
            counts["frame"] += 1
        elif i in CONNECTED:
            assert d == 0
            yield f"connected-{i}", connectivity(g, S)
            counts["connected"] += 1
        elif i in TRIANGLES:
            assert d in (0, 1)
            yield f"triangles-{i}", formula(g, S, 1)
            counts[f"triangles d={d}"] += 1
        else:
            yield f"cuts-{i}", formula(g, S, 0)
            counts["cuts"] += 1
    assert counts == {
        "cuts": 45,
        "frame": 39,
        "connected": 8,
        "triangles d=1": 8,
        "triangles d=0": 6,
        "four contacts": 1,
    }
    print(counts)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("checker", type=Path)
    parser.add_argument("census", type=Path)
    parser.add_argument("table", type=Path)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    sharpness()
    cone_check()
    verify(args, HERE / "leaf.drat.json.gz", jobs(args.census, args.table))
