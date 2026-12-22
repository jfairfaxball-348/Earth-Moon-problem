#!/usr/bin/env python3
"""Certify the output of the moulding engine, and write start files for it.

tools/native/earth_moon_mould.cpp flips borders in two sphere triangulations and scores each pair by
the exact number of K-colour partitions left. Its hits are search output only. `certify` rebuilds the
layers, checks planarity and rotations, replays a DRAT refutation of K colours and computes chi_f exactly.

  python tools/earth_moon_mould.py start CERTIFICATE_DIR OUT.txt [--seed N]
  python tools/earth_moon_mould.py certify HITS.jsonl OUT_DIR --drat-trim PATH [--limit N]
"""
import argparse
import json
from pathlib import Path
import random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools import earth_moon_discovery as discovery  # noqa: E402
from tools.fractional_chromatic import fractional_chromatic  # noqa: E402


def orient(faces):
    """Orient the faces of a sphere triangulation consistently."""
    by_edge = {}
    for f in map(tuple, faces):
        for i in range(3):
            by_edge.setdefault(frozenset((f[i], f[(i + 1) % 3])), []).append(f)
    first = tuple(next(iter(faces)))
    done, stack = {frozenset(first): first}, [first]
    while stack:
        f = stack.pop()
        for i in range(3):
            a, b = f[i], f[(i + 1) % 3]
            for g in by_edge[frozenset((a, b))]:
                if frozenset(g) not in done:
                    c = next(x for x in g if x not in (a, b))
                    done[frozenset(g)] = (b, a, c)
                    stack.append((b, a, c))
    if len(done) != len(faces):
        raise ValueError("faces are not connected")
    return list(done.values())


def start(args):
    layers = json.loads((Path(args.directory) / "layers.json").read_text())
    n, rng = layers["num_vertices"], random.Random(args.seed)
    rows = [str(n)]
    for part in ("edges_part1", "edges_part2"):
        faces = orient(discovery.complete_layer(n, [tuple(e) for e in layers[part]], rng))
        rows += [" ".join(map(str, f)) for f in faces]
    Path(args.out).write_text("\n".join(rows) + "\n")


def edges_of(faces):
    return {tuple(sorted((f[i], f[(i + 1) % 3]))) for f in faces for i in range(3)}


def certify(args):
    done = 0
    for line in Path(args.hits).read_text().splitlines():
        row = json.loads(line)
        if row["kind"] != "hit" or done >= args.limit:
            continue
        n, k = row["n"], row["k"]
        first, second = map(edges_of, row["faces"])
        if len(first) != 3 * n - 6 or len(second) != 3 * n - 6:
            raise ValueError("a layer is not a full triangulation")
        folder = Path(args.out) / f"{Path(args.hits).stem}-{done}"
        report = discovery.certify(folder, n, sorted(first), sorted(second - first), k, args.drat_trim)
        frac = fractional_chromatic(n, sorted(first | second))
        done += 1
        print(folder.name, "n", n, "m", report["m"], report["status"], "chi", report.get("exact_chromatic_number"),
              "chi_f", frac["lower"], "exact" if frac["exact"] else f"to {frac['upper']}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(required=True)
    p = sub.add_parser("start"); p.add_argument("directory"); p.add_argument("out")
    p.add_argument("--seed", type=int, default=1); p.set_defaults(run=start)
    p = sub.add_parser("certify"); p.add_argument("hits"); p.add_argument("out")
    p.add_argument("--drat-trim", required=True); p.add_argument("--limit", type=int, default=5); p.set_defaults(run=certify)
    args = parser.parse_args()
    args.run(args)
