"""Rebuild the chain and independently verify the exclusions for all matches."""

import argparse
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

import networkx as nx

HERE = Path(__file__).resolve().parent
PREV = HERE.parent / "2026-12-14-hajos-last-two"
sys.path.insert(0, str(PREV))
import proof
from proof import (
    cone_check,
    formula,
    get_seals,
    pair,
    recover,
    representatives,
    stream,
    verify,
)
from leaf import connectivity, frame, special

# Strategies are hints only. Every chosen certificate has to verify.
CUT = {
    0,
    4,
    62,
    84,
    98,
    155,
    192,
    220,
    393,
    442,
    522,
    526,
    628,
    717,
    725,
    744,
    774,
    835,
    923,
    932,
    945,
    954,
    974,
    996,
    1324,
    1348,
    1384,
    1642,
    1791,
    1882,
    1901,
    1938,
    1946,
    1952,
    2095,
    2156,
    2190,
    2246,
    2247,
    2248,
    2249,
    2252,
    2258,
    2292,
    2296,
    2307,
    2310,
    2376,
    2378,
    2379,
    2382,
    2383,
    2384,
    2386,
    2417,
    2425,
    2427,
    2449,
    2451,
    2452,
    2453,
    2481,
    2483,
    2492,
    2500,
    2504,
    2547,
    2557,
    2560,
    2566,
    2591,
    2592,
    2599,
    2603,
    2622,
    2624,
    2626,
    2630,
    2781,
    2787,
    2789,
    2819,
    2820,
    2828,
    2829,
    2836,
    2870,
    2961,
    2963,
    2969,
    2997,
    3006,
    3047,
    3189,
    3205,
    3280,
    3305,
    3309,
    3314,
    3316,
    3354,
    3358,
    3392,
    3394,
    3404,
    3660,
    3662,
    3664,
    3666,
}
# The two tips, two hinges, start of the private six and a locked neighbour.
CONTACT = {
    2462: (3, 16, 4, 5, 17, 6),
    2463: (5, 11, 3, 4, 17, 6),
    2470: (0, 2, 3, 4, 11, 6),
    2472: (0, 2, 3, 4, 11, 1),
    2480: (0, 2, 3, 4, 11, 18),
    2482: (0, 2, 3, 4, 11, 1),
    2468: (0, 2, 3, 4, 11, 1),
    2471: (5, 11, 3, 4, 17, 1),
    2474: (5, 11, 3, 4, 17, 6),
}


def relabel(g, seals, part):
    order = list(part) + sorted(set(g) - set(part))
    assert sorted(order) == list(range(len(g)))
    p = {u: i for i, u in enumerate(order)}
    h = nx.empty_graph(len(g))
    h.add_edges_from(sorted(pair(p[x], p[y]) for x, y in g.edges))
    return h, {
        pair(p[x], p[y]): {tuple(sorted(p[v] for v in b)) for b in bodies}
        for (x, y), bodies in seals.items()
    }


def contact(i, g, S):
    x, c, w, z, p, a = CONTACT[i]
    B = {x, c, w, z, *range(p, p + 6)}
    pool = sorted(set(g) - B - {a})
    assert len(g) == 23
    h, seals = relabel(g, S, [c, pool[0], x, w, z, *pool[1:7], *range(p, p + 6), a])
    from four import support_graph

    assert support_graph(h, seals) == (0, 17)
    return h, seals


def connected(g, job, sign, alive):
    # Each eliminated vertex must have an exit. A fill edge must have
    # existed already or have a two-edge path via this eliminated vertex.
    top, cs = job
    D = {e: sign * i for i, e in enumerate(sorted(g.edges), 1) if set(e) <= alive}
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
            top += 1
            cs.extend([[-top, *old, p], [-top, *old, q]])
            D[e] = top
    return top, cs


def locked(g, job):
    # The positive layer carries bridge 0-17. Off hinges 3,4 it separates
    # 0 from 2. In this branch the negative exterior plus 2 is connected.
    top, cs = job
    X = {v: top + j for j, v in enumerate(sorted(set(g) - {3, 4}), 1)}
    cs += [[X[0]], [-X[2]]]
    for i, (a, b) in enumerate(sorted(g.edges), 1):
        if a in X and b in X:
            cs.extend([[-i, X[a], -X[b]], [-i, -X[a], X[b]]])
    return connected(g, (top + len(X), cs), -1, set(g) - {0, 3, 4, *range(11, 17)})


def jobs(data, ids):
    stats = Counter()
    for i in ids:
        g, m = data[i]
        S = get_seals(g, 0)
        for gap, body in recover(g, m):
            S[gap].add(body)
        d = 6 * len(g) - 12 - g.size()
        if d <= 1 and frame(g, S):
            stats["frame"] += 1
        elif i in CUT:
            stats["cut"] += 1
            yield f"cut-{i}", formula(g, S, 0)
        elif i in CONTACT:
            h, seals = contact(i, g, S)
            assert d in (2, 3)
            stats[f"contact-{d}"] += 1
            if d == 3:
                for t in (0, 2):
                    job = special(h, seals, t)
                    if i == 2462 and t == 2:
                        job = locked(h, job)
                    yield f"contact-{i}-{t}", job
        elif i in (22, 2269):
            assert d == 0
            u = sorted(g, key=lambda j: -g.degree(j))
            h, seals = relabel(g, S, u[2:5] + u[:2])
            stats["connect"] += 1
            yield f"connect-{i}", connectivity(h, seals)
        else:
            assert d in (0, 1)
            job = formula(g, S, 1)
            if i in (54, 252, 440):
                assert d == 0
                u = sorted(g, key=lambda j: -g.degree(j))[: 2 if i == 54 else 5]
                for sign in (-1, 1):
                    for p, q in combinations(u, 2):
                        job = connected(g, job, sign, set(g) - {p, q})
                stats["faces+connect"] += 1
            else:
                stats["faces"] += 1
            yield f"faces-{i}", job
    print(stats)


def census(path, audit=None):
    sample = list(stream(PREV / "sample.txt"))
    data = list(stream(path))
    assert len(sample) == 549 and len(data) == 3668
    for g, m in data:
        recover(g, m)
    graphs = [g for g, m in sample + data]
    reps = list(representatives(graphs))
    assert len(reps) == 429 and reps[83] >= len(sample) > reps[82]
    if audit:
        additional = list(stream(audit))
        for g, m in additional:
            recover(g, m)
        assert list(representatives(graphs + [g for g, m in additional])) == reps
    return data, [i - len(sample) for i in reps if i >= len(sample)]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("checker", type=Path)
    parser.add_argument("--generate", action="store_true")
    parser.add_argument("--matches", type=Path)
    parser.add_argument("--audit", type=Path)
    args = parser.parse_args()
    raw = HERE / "residuals.txt"
    if args.matches:
        assert (
            sorted(args.matches.read_bytes().splitlines())
            == raw.read_bytes().splitlines()
        )
    data, ids = census(raw, args.audit)
    cone_check()
    for name, archive in [
        ("sample", PREV / "sample.drat.json.gz"),
        ("overlap", HERE / "overlap.drat.json.gz"),
    ]:
        if name == "sample":
            verify(
                argparse.Namespace(checker=args.checker, generate=False),
                archive,
                proof.jobs(name),
            )
        else:
            verify(args, archive, jobs(data, ids))
