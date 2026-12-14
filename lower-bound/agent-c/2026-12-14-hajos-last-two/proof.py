"""Reconstruct the labelled residuals and replay their proof traces."""
import argparse
import sys
from collections import Counter
from pathlib import Path

import networkx as nx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-13-hajos-leaf"))

from leaf import (
    complete, cone_check, first_join, formula, get_seals, labels,
    pair, representatives, stream, verify,
)


def recover(g, values):
    x, b, r, a, mask, V, Z, c, s, k, h, t, u, d, ell, Y = values
    V, Z, Y = map(labels, (V, Z, Y))
    e = tuple(sorted(labels(mask)))
    assert 0 <= t <= 7
    K = set(range(19 - t))
    F = first_join(t)[1]
    W = K | Y
    assert len(V) == len(Y) == len(Z) == 10
    assert len(W & V) == k and len((W | V) & Z) == h
    assert W | V | Z == set(g)
    ud, ul, dl = pair(u, d), pair(u, ell), pair(d, ell)
    assert ud in F and {u, ell} <= Y and d not in Y and len({u, d, ell}) == 3
    U = (F - {ud}) | (complete(Y) - {ul}) | {dl}
    xb, xc, bc = pair(x, b), pair(x, c), pair(b, c)
    f, rs, br = pair(r, a), pair(r, s), pair(a, s)
    assert len(e) == 2 and set(e) <= Z - {r, s}
    assert xb in U and f in U - {xb} and e in U - {xb, f}
    assert {x, c} <= V and b not in V and x != c
    assert {r, s} <= Z and a not in Z and r != s and f != bc
    A = (U - {xb}) | (complete(V) - {xc}) | {bc}
    P = (U - {f}) | (complete(Z) - {rs}) | {br}
    H = (A - {f}) | (complete(Z) - {rs}) | {br}
    E = set(g.edges)
    assert f in A and e in A and H - {e} == E
    assert H.isdisjoint({(0, 1), (0, 2), ud, ul, xb, xc, f, rs})
    supports = [(F, K), (U, W), (A, W | V), (P, W | Z)]
    if set(f) <= V:
        Q = (complete(V) - {f}) | (complete(Z) - {rs}) | {br}
        supports.append((Q, V | Z))
    extra = []
    for full, sites in supports:
        gaps = full - E
        assert len(gaps) >= 2
        if len(gaps) == 2:
            for z in gaps:
                extra.append((z, tuple(sorted(sites - set(z)))))
    return extra


def jobs(name):
    all_rows = [(g, recover(g, m)) for g, m in stream(HERE / (name + ".txt"))]
    ids = list(representatives([g for g, _ in all_rows]))
    expected = {"order29": (12, 3), "sum": (12, 2), "sample": (549, 83)}
    assert (len(all_rows), len(ids)) == expected[name]
    print(name, len(all_rows), "labelled rows,", len(ids), "isomorphism types")
    stats = Counter()
    for i in ids:
        g = all_rows[i][0]
        stats[len(g), 6 * len(g) - 12 - g.size()] += 1
    print(stats)
    for i in ids:
        g, added = all_rows[i]
        S = get_seals(g, 0)
        for z, body in added:
            S[z].add(body)
        assert 6 * len(g) - 12 - g.size() in (0, 1)
        yield f"faces-{i}", formula(g, S, 1)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("checker", type=Path)
    parser.add_argument("--generate", action="store_true")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--sample", action="store_true")
    mode.add_argument("--sum", action="store_true")
    parser.add_argument("--matches", type=Path)
    args = parser.parse_args()
    cone_check()
    name = "sum" if args.sum else ("sample" if args.sample else "order29")
    if args.matches:
        assert not args.sample
        assert sorted(args.matches.read_bytes().splitlines()) == (
            HERE / (name + ".txt")
        ).read_bytes().splitlines()
    verify(args, HERE / (name + ".drat.json.gz"), jobs(name))
