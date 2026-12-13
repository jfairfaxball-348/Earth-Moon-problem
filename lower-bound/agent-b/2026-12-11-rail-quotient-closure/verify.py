"""Build and independently replay the obstruction for the four Agent A folds."""
import argparse
from itertools import combinations, product
import json
from pathlib import Path
import re
import subprocess

TARGETS = Path(__file__).with_name("targets.json")


def edges(vertices):
    return set(combinations(sorted(vertices), 2))


def targets():
    data = json.loads(TARGETS.read_text())
    root = next(row for row in data if row["fold"] == [2, 13])
    n = root["n"]
    graph = set(map(tuple, root["edges"]))
    assert n == 23 and len(graph) == 126
    for row in data:
        p = list(range(n))
        if row["fold"][1] in (19, 17):
            p[9:] = [16, 17, 18, 19, 20, 21, 9, 10, 11, 12, 13, 14, 15, 22]
        if row["fold"][0] == 3:
            p[2], p[3] = p[3], p[2]
        assert set(p) == set(range(n))
        other = set(map(tuple, row["edges"]))
        assert {tuple(sorted((p[a], p[b]))) for a, b in graph} == other
        w = row["word10"]
        assert len(w) == n and len(set(w)) == 10 and all(w[a] != w[b] for a, b in other)
    return n, graph


def cliques(adj, size, prefix=(), pool=None):
    if size == 0:
        yield prefix
        return
    pool = sorted(adj if pool is None else pool)
    for i, u in enumerate(pool):
        if len(pool) - i < size:
            break
        yield from cliques(adj, size - 1, (*prefix, u), set(pool[i+1:]) & adj[u])


def formula(n, graph):
    from pysat.card import CardEnc, EncType

    adj = {a: set() for a in range(n)}
    for a, b in graph:
        adj[a].add(b)
        adj[b].add(a)
    names = {e: i for i, e in enumerate(sorted(graph), 1)}
    maxvar = len(names)
    clauses = [[1]]                 # Exchange the two pages if necessary.
    incidence = {e: [] for e in graph}

    def count(f, literals, k, encoding=EncType.seqcounter):
        nonlocal maxvar
        formula = f(literals, k, top_id=maxvar, encoding=encoding)
        maxvar = max(maxvar, formula.nv)
        clauses.extend(formula.clauses)

    # Every triangle-as-face has a page and three edges on that page.
    # Every edge of a spanning triangulation has two distinct incident faces.
    for triangle in cliques(adj, 3):
        for sign in (-1, 1):
            maxvar += 1
            for e in sorted(edges(triangle)):
                incidence[e].append(maxvar)
                clauses.append([-maxvar, sign * names[e]])
    for e in sorted(graph):
        count(CardEnc.equals, incidence[e], 2)
    for sign in (1, -1):
        count(CardEnc.atmost, [sign * v for v in names.values()], 3*n-6, EncType.totalizer)
        for a in range(n):
            count(CardEnc.atleast, [sign*v for e, v in names.items() if a in e], 3)

    # Need an x-y path on the opposite page in the ten-vertex cell.
    # Each cut contains x but not y. Every cut must have an opposite-page edge.
    path_checks = []
    for clique in cliques(adj, 8):
        Q = set(clique)
        for x, y in sorted(graph):
            if x in Q or y in Q or not Q <= adj[x] | adj[y]:
                continue
            path_checks.append((x, y, clique))
            z = names[x, y]
            local = sorted((edges((*clique, x, y)) & graph) - {(x, y)})
            for bits in product((0, 1), repeat=len(clique)):
                A = {x} | {v for v, b in zip(clique, bits) if b}
                cut = [names[a, b] for a, b in local if (a in A) != (b in A)]
                for sign in (1, -1):
                    clauses.append([sign*z, *(sign*v for v in cut)])
    assert len(path_checks) == 12

    # Each listed simple K5 or literal K3,3 must use both pages.
    nonplanar = {tuple(sorted(edges(q))) for q in cliques(adj, 5)}
    for U in combinations(range(n), 3):
        for W in combinations(sorted(set.intersection(*(adj[u] for u in U))), 3):
            if min(U) < min(W):
                nonplanar.add(tuple(sorted(tuple(sorted(e)) for e in product(U, W))))
    assert len(nonplanar) == 5306
    for obstacle in sorted(nonplanar):
        variables = [names[e] for e in obstacle]
        clauses += [variables, [-v for v in variables]]
    return maxvar, clauses


def main():
    from pysat.solvers import Solver
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--checker", required=True, help="Path to an independently built drat-trim executable.")
    p.add_argument("--output-dir", required=True, type=Path)
    args = p.parse_args()
    n, graph = targets()
    maxvar, clauses = formula(n, graph)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    cnf, proof = (args.output_dir / ("rail." + ext) for ext in ("cnf", "drat"))
    with cnf.open("w") as f:
        f.write(f"p cnf {maxvar} {len(clauses)}\n")
        for c in clauses:
            f.write(" ".join(map(str, c)) + " 0\n")
    with Solver(name="glucose4", bootstrap_with=clauses, with_proof=True) as solver:
        assert solver.solve() is False
        proof.write_text("\n".join(solver.get_proof()) + "\n")
    checker = subprocess.run([args.checker, str(cnf), str(proof), "-I", "-w"],
                             text=True, capture_output=True, check=True)
    assert re.search(r"^s VERIFIED$", checker.stdout, re.M), checker.stdout
    print(f"VERIFIED: four isomorphic rail quotients; {len(clauses)} necessary clauses; no split.")


if __name__ == "__main__":
    main()
