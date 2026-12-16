"""Reconstruct every projection, verify isomorphisms and replay the refutations."""

import argparse
from collections import Counter
import csv
from pathlib import Path

from check import (
    HERE,
    read,
    seals,
    frame,
    deficit,
    formula,
    representatives,
    stream,
    cone_check,
    verify,
)
from audit import PREV, match
from barrier import barrier, counterexample, low, outer
from constraints import links, pairs, quad
from contacts import normalize, contact, fan_graph
from double import double, double_check


def strategies():
    result = {}
    with (HERE / "methods.csv").open(newline="") as f:
        for i, n, d, method, detail in list(csv.reader(f))[1:]:
            assert int(i) not in result
            result[int(i)] = int(n), int(d), method, list(map(int, detail.split()))
    return result


def jobs(data, ids, methods, old):
    counts = Counter()
    for i in ids:
        g, item = data[i]
        S = seals(g, item)
        n, d, method, hint = methods[i]
        assert (len(g), deficit(g)) == (n, d)
        counts[method] += 1
        if method == "old":
            assert len(hint) == 1 and match(g, old[hint[0]])
        elif method == "frame":
            assert d <= 1 and frame(g, S)
        elif method == "star":
            assert barrier(g, S)
        elif method == "outer":
            assert outer(g, S)
        elif method == "contact":
            h, A = normalize(g, S, hint)
            if d == 3:
                for t in (0, 2):
                    yield f"{i}-{t}", contact(h, A, t)
        elif method == "charge":
            assert low(g, S) == "charge"
        elif method == "cut":
            yield str(i), formula(g, S, 0)
        elif method == "faces":
            yield str(i), formula(g, S, 1)
        elif method == "pairs":
            assert d == 0
            yield str(i), pairs(g, formula(g, S, 0), 3)
        elif method == "links":
            assert d <= 1
            yield str(i), links(g, formula(g, S, 1), hint[0])
        elif method == "quads":
            yield str(i), quad(g, S)
        elif method == "double":
            assert double(g, S, hint)
        elif method == "fan":
            fan_graph(g)
            for choice in (0, 2, None):
                yield f"{i}-{choice}", contact(g, S, choice, True)
        else:
            raise ValueError(method)
    print("Methods in block", dict(counts))


def main(args):
    counterexample()
    cone_check()
    double_check()
    data = read(args.arms, HERE / "rows.txt")
    methods = strategies()
    ids = list(representatives([g for g, _ in data]))
    assert len(data) == 5843 and len(ids) == 2416 and ids == list(methods)
    old = [g for g, _ in stream(PREV / "residuals.txt")]
    assert len(old) == 3668
    for block in range(6):
        if args.block is not None and args.block != block:
            continue
        part = [i for i in ids if i // 1000 == block]
        verify(args, HERE / f"proofs-{block}.json.gz", jobs(data, part, methods, old))
    if args.block is None:
        print("Types", dict(Counter(method for n, d, method, hint in methods.values())))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("checker", type=Path)
    parser.add_argument("arms", type=Path)
    parser.add_argument("--block", type=int, choices=range(6))
    parser.add_argument("--generate", action="store_true")
    main(parser.parse_args())
