"""Check two-apex states written by src/apex_anneal.cpp, and sort them by isomorphism.

    python verify_apex.py k FILE... [--drat-trim PATH] [--known hard-control/chi9-chif8-18-96.json]
                          [--save OUT.json]

Each FILE is one state, a line "n m T" and then "layer u v", where layer 2 holds the extra edges, or
a .json file written by --save.
For each state the script checks, without using the engine's own numbers:
  - layers 0 and 1 are planar, and vertices n-2 and n-1 are adjacent to every other vertex;
  - whether the graph is k-colourable and (k+1)-colourable (CaDiCaL), and with --drat-trim a
    Glucose DRAT proof that it is not k-colourable;
  - its clique number and its fractional chromatic number. The latter is exact: a rational
    fractional colouring and a rational fractional clique of equal weight.
--save writes one state per isomorphism class of R, the graph without the apices.
"""
import argparse
import ctypes
import json
import shutil
import subprocess
import tempfile
from collections import Counter
from fractions import Fraction
from pathlib import Path

import networkx as nx
from pysat.solvers import Cadical153, Glucose4
from scipy.optimize import linprog


def read(path):
    """The states in a file, each as (n, [layer 0, layer 1, extra edges])."""
    if path.endswith(".json"):
        return [(d["vertices"], [[tuple(e) for e in d[key]] for key in ("layer0", "layer1", "extra")])
                for d in json.loads(Path(path).read_text())]
    lines = Path(path).read_text().split("\n")
    layers = [[], [], []]
    for line in lines[1:]:
        if line.strip():
            l, u, v = map(int, line.split())
            layers[l].append((u, v))
    return [(int(lines[0].split()[0]), layers)]


def formula(G, k):
    index = {v: i for i, v in enumerate(G)}
    cnf = [[index[v] * k + c + 1 for c in range(k)] for v in G]
    cnf += [[-(index[u] * k + c + 1), -(index[v] * k + c + 1)] for u, v in G.edges for c in range(k)]
    clique = max(nx.find_cliques(G), key=len)
    return cnf + [[index[v] * k + c + 1] for c, v in enumerate(clique[:k])]


def colourable(G, k):
    with Cadical153(bootstrap_with=formula(G, k)) as s:
        return s.solve()


def refuted(G, k, drat_trim):
    """A Glucose refutation of k-colourability, checked by drat-trim."""
    cnf = formula(G, k)
    with Glucose4(bootstrap_with=cnf, with_proof=True) as s, tempfile.TemporaryDirectory() as w:
        if s.solve():
            return False
        ctypes.CDLL(None).fflush(None)
        f, p = Path(w) / "f.cnf", Path(w) / "f.drat"
        f.write_text(f"p cnf {len(G) * k} {len(cnf)}\n" + "".join(" ".join(map(str, c)) + " 0\n" for c in cnf))
        s.prfile.seek(0)
        with p.open("wb") as handle:
            shutil.copyfileobj(s.prfile, handle)
            if handle.tell() == 0:
                handle.write(b"0\n")
        return "s VERIFIED" in subprocess.run([drat_trim, str(f), str(p)], capture_output=True, text=True).stdout


def fractional(G):
    """chi_f(G) as a Fraction, or None if rounding the LP solutions does not give a proof."""
    V, sets = list(G), [frozenset(c) for c in nx.find_cliques(nx.complement(G))]
    up = linprog([1] * len(sets), A_ub=[[-(v in s) for s in sets] for v in V], b_ub=[-1] * len(V), bounds=(0, None), method="highs-ds")
    down = linprog([-1] * len(V), A_ub=[[v in s for v in V] for s in sets], b_ub=[1] * len(sets), bounds=(0, None), method="highs-ds")
    x = [Fraction(t).limit_denominator(5000) for t in up.x]
    y = dict(zip(V, (Fraction(t).limit_denominator(5000) for t in down.x)))
    good = (all(t >= 0 for t in x) and all(sum(t for t, s in zip(x, sets) if v in s) >= 1 for v in V)
            and all(t >= 0 for t in y.values()) and all(sum(y[v] for v in s) <= 1 for s in sets))
    return sum(x) if good and sum(x) == sum(y.values()) else None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("k", type=int)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--drat-trim")
    ap.add_argument("--known")
    ap.add_argument("--save")
    a = ap.parse_args()
    classes, sizes, tally = [], Counter(), Counter()
    if a.known:
        d = json.loads(Path(a.known).read_text())
        H = nx.Graph([tuple(e) for e in d["edges_part1"] + d["edges_part2"]]).subgraph(d["critical_core"])
        classes.append((H.subgraph([v for v in H if H.degree(v) < len(H) - 1]).copy(), None))
    states = [state for path in a.files for state in read(path)]
    for n, layers in states:
        G = nx.Graph(sum(layers, []))
        assert set(G) == set(range(n)) and all(u != v for l in layers for u, v in l)
        assert all(nx.check_planarity(nx.Graph(l))[0] for l in layers[:2])
        assert all(G.degree(v) == n - 1 for v in (n - 2, n - 1))
        R = G.subgraph(range(n - 2)).copy()
        number = next((i for i, (K, _) in enumerate(classes) if nx.is_isomorphic(K, R)), len(classes))
        if number == len(classes):
            chi_f = fractional(G)
            facts = {"vertices": n, "edges": G.number_of_edges(), "extra_edges": len(layers[2]), "omega": max(map(len, nx.find_cliques(G))),
                     f"{a.k}_colourable": colourable(G, a.k), f"{a.k + 1}_colourable": colourable(G, a.k + 1), "chi_f": str(chi_f)}
            if a.drat_trim:
                facts["refutation_checked"] = refuted(G, a.k, a.drat_trim)
            classes.append((R, {**facts, "layer0": layers[0], "layer1": layers[1], "extra": layers[2]}))
            tally[json.dumps(facts)] += 1
        sizes[number] += 1
    print(f"{len(states)} states, {sum(1 for _, f in classes if f)} classes of R" + (f"; {sizes[0]} states have the known R" if a.known else ""))
    for facts, count in tally.most_common():
        print(f"  {count} classes: {facts}")
    print("  states per class:", sorted(sizes.values(), reverse=True))
    if a.save:
        text = ",\n".join(json.dumps(f) for _, f in classes if f)
        Path(a.save).write_text("[\n" + text + "\n]\n")


if __name__ == "__main__":
    main()
