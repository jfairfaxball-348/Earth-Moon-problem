"""Two-join certificates. See TWO.md for the reductions and replay."""

import argparse
import gzip
import hashlib
import os
import subprocess
import tempfile
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path

import networkx as nx

HERE = Path(__file__).resolve().parent


def pair(u, v):
    return (min(u, v), max(u, v))


def complete(vertices):
    return set(combinations(sorted(vertices), 2))


def graph(n, edges):
    g = nx.Graph()
    g.add_nodes_from(range(n))
    g.add_edges_from(sorted(edges))
    assert len(g) == n and g.size() == len(edges) and not nx.number_of_selfloops(g)
    return g


def residuals():
    left = complete(range(10)) - {(0, 4), (1, 5)}
    right = complete([0, 1, 2, 3, *range(10, 17)]) - {(0, 10), (1, 11), (12, 13)}
    for fourth_gap in [(1, 10), (10, 11)]:
        edges = left | (right - {fourth_gap}) | {(4, 10), (5, 11)}
        assert len(edges) == 90
        yield graph(17, edges)


def split_terminal(g):
    """Find a ten-site frame and an exterior component touching both other tips."""
    nbr = [set(g[x]) for x in g]
    for p, q in nx.non_edges(g):
        common = nbr[p] & nbr[q]
        if len(common) < 9:
            continue
        for body in combinations(sorted(common), 8):
            if sum(len(nbr[x].intersection(body)) for x in body) != 54:
                continue
            ((a, b),) = complete(body) - set(g.edges)
            for component in nx.connected_components(
                g.subgraph(common.difference(body))
            ):
                if nbr[a] & component and nbr[b] & component:
                    return True
    return False


def two_root(edges, left, right):
    """Look only for two K9-minus-edge lobes with their actual bridge."""
    if (1, 2) not in edges:
        return False

    def lobes(side, tail):
        for v in side - {0, tail}:
            kept = side - {v}
            if complete(kept) - edges == {(0, tail)}:
                yield kept

    return any(len(a & b) <= 2 for a, b in product(lobes(left, 1), lobes(right, 2)))


def first_join(t):
    # Root 0, tails 1 and 2. Interior sets each have size eight, intersection t.
    common = set(range(3, 3 + t))
    first = set(range(3 + t, 11))
    second = set(range(11, 19 - t))
    left = {0, 1} | common | first
    right = {0, 2} | common | second
    cells = [{0}, {1}, {2}, common, first, second]
    edges = (complete(left) | complete(right) | {(1, 2)}) - {(0, 1), (0, 2)}
    return cells, edges, left, right


def choices(cells, edges, counts):
    """Enumerate all marked edges. Quotient only by permutations in the interior sets."""
    cell = {x: i for i, group in enumerate(cells) for x in group}
    seen = set()
    for f in sorted(edges):
        for r, a in permutations(f):
            for p, q in sorted(edges):
                if {r, a} & {p, q}:
                    continue
                counts["labelled choices of ra and pq"] += 1
                label = (cell[r], cell[a], cell[p], cell[q])
                if label in seen:
                    continue
                seen.add(label)
                yield r, a, p, q


def add_third(cells, base, r, a, p, q):
    n = sum(map(len, cells))
    marked = {r, a, p, q}
    # The new tail s can equal an old unmarked site or be new.
    for s_cell in [*cells, {n}]:
        if not s_cell - marked:
            continue
        s = min(s_cell - marked)
        if pair(r, s) in base:
            continue  # This restores rs in the new lobe, yielding a K9.
        groups = [sorted(cell - marked - {s}) for cell in cells]
        for sizes in product(*(range(min(6, len(group)) + 1) for group in groups)):
            old = sum(sizes)
            if old > 6 or old + int(s < n) < 2:
                continue
            reused = {v for group, size in zip(groups, sizes) for v in group[:size]}
            start = n + int(s == n)
            order = start + 6 - old
            sites = {r, s, p, q} | reused | set(range(start, order))
            assert len(sites) == 10 and a not in sites
            third = complete(sites) - {pair(r, s), pair(p, q)}
            yield order, base | third | {pair(a, s)}


def census():
    counts = Counter()
    targets = list(residuals())
    assert not nx.is_isomorphic(*targets)
    for t in range(8):
        cells, edges, left, right = first_join(t)
        n = 19 - t
        for r, a, p, q in choices(cells, edges, counts):
            counts["marked representatives"] += 1
            base = edges - {pair(r, a), pair(p, q)}
            b = graph(n, base)
            if any(len(c) >= 9 for c in nx.find_cliques(b)):
                counts["first K9"] += 1
                continue
            if two_root(base, left, right):
                counts["first two-root"] += 1
                continue
            if split_terminal(b):
                counts["first split-terminal"] += 1
                continue
            counts["extended representatives"] += 1
            for order, es in add_third(cells, base, r, a, p, q):
                counts["attachments"] += 1
                if len(es) > 6 * order - 12:
                    counts["Euler"] += 1
                    continue
                g = graph(order, es)
                if any(len(c) >= 9 for c in nx.find_cliques(g)):
                    counts["K9"] += 1
                    continue
                if split_terminal(g):
                    counts["split-terminal"] += 1
                    continue
                (i,) = [i for i, h in enumerate(targets) if nx.is_isomorphic(g, h)]
                counts[f"residual {i}"] += 1
    assert counts["residual 0"] and counts["residual 1"]
    print(dict(counts), flush=True)


def necessary(g):
    """Construct only consequences of two planar triangulations on the same labels."""
    vertices = sorted(g)
    edges = sorted(pair(*e) for e in g.edges)
    var = {e: i for i, e in enumerate(edges, 1)}
    top = len(edges)
    clauses = [[var[4, 10]]]  # exchange the two layers if necessary
    for v in vertices:
        incident = [var[pair(v, w)] for w in sorted(g[v])]
        for a, b in combinations(incident, 2):
            others = [x for x in incident if x != a and x != b]
            clauses.extend([others, [-x for x in others]])

    for p, q in combinations(vertices, 2):
        if (p, q) in var:
            continue
        common = sorted(set(g[p]) & set(g[q]))
        for clique in combinations(common, 7):
            if not complete(clique) <= var.keys():
                continue
            outside = [u for u in vertices if u not in clique]
            for sign in (-1, 1):
                cut = {u: top + j for j, u in enumerate(outside, 1)}
                top += len(cut)
                clauses.extend([[cut[p]], [-cut[q]]])
                for (u, v), x in var.items():
                    if u in cut and v in cut:
                        clauses.extend(
                            [[-sign * x, -cut[u], cut[v]], [-sign * x, cut[u], -cut[v]]]
                        )

    incident_faces = {e: [] for e in edges}
    for triangle in combinations(vertices, 3):
        tri_edges = list(combinations(triangle, 2))
        if not all(e in var for e in tri_edges):
            continue
        top += 1
        for e in tri_edges:
            incident_faces[e].append(top)
        x, y, z = [var[e] for e in tri_edges]
        clauses.extend([[-top, -x, y], [-top, x, -y], [-top, -x, z], [-top, x, -z]])
    for faces in incident_faces.values():
        assert len(faces) >= 2
        clauses.extend([f for f in faces if f != omitted] for omitted in faces)
        clauses.extend([-a, -b, -c] for a, b, c in combinations(faces, 3))
    return top, clauses


def verify(i, g, checker, generate):
    top, clauses = necessary(g)
    header = f"p cnf {top} {len(clauses)}\n"
    data = header + "".join(" ".join(map(str, c)) + " 0\n" for c in clauses)
    archive = HERE / f"residual-{i}.drat.gz"
    if generate:
        from pysat.solvers import Glucose4

        with Glucose4(bootstrap_with=clauses, with_proof=True) as solver:
            solver.conf_budget(500000)
            assert solver.solve_limited() is False, "unresolved"
            if os.name == "nt":
                # PySAT can otherwise read the Windows CRT's proof stream before its final flush.
                import ctypes

                ctypes.CDLL("ucrtbase").fflush(None)
            raw = ("\n".join(solver.get_proof()) + "\n").encode()
            assert raw.splitlines()[-1] == b"0"
    else:
        raw = gzip.decompress(archive.read_bytes())
    with tempfile.TemporaryDirectory() as tmp:
        cnf = Path(tmp) / "input.cnf"
        proof = Path(tmp) / "proof.drat"
        cnf.write_bytes(data.encode())
        proof.write_bytes(raw)
        result = subprocess.run(
            [checker, cnf, proof],
            check=True,
            capture_output=True,
            timeout=60,
            text=True,
        )
        assert "s VERIFIED" in result.stdout.splitlines(), result.stdout[-800:]
    if generate:
        archive.write_bytes(gzip.compress(raw, mtime=0))
    print(
        i, top, len(clauses), hashlib.sha256(data.encode()).hexdigest(), "DRAT VERIFIED"
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python with assertions enabled.")
    parser = argparse.ArgumentParser()
    parser.add_argument("checker", type=Path)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    census()
    for index, target in enumerate(residuals()):
        verify(index, target, args.checker.resolve(), args.generate)
