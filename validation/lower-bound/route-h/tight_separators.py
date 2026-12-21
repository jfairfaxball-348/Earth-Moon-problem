"""0890 is not biplanar: its tight subgraph has a four-vertex cut.

A biplanar graph on n vertices with 6n - 12 edges splits into two edge-disjoint sphere
triangulations. If S separates such a graph, each layer has a cycle with all its vertices in S
(proof: `check_separator` in tools/earth_moon_certificate.py). So G[S] contains two edge-disjoint
cycles, which needs at least five vertices.

    python tight_separators.py                  list the small cuts and test them by brute force
    python tight_separators.py control SECONDS  test the lemma on random triangulations
    python tight_separators.py write DIRECTORY  write the evidence that `earth_moon_solver.py verify` replays

The first command does not use the solver, its certificate code or a SAT solver.
"""

from itertools import combinations, product
import json
from pathlib import Path
import random
import sys
import time

import networkx as nx

HERE = Path(__file__).resolve().parent
GRAPH = HERE / "graphs/0890-91-522.json"


def tight_part():
    """0890 and the 28 vertices that budget_scan.py found with 6 * 28 - 12 edges inside."""
    graph = nx.Graph(json.loads(GRAPH.read_text())["edges"])
    row, = (r for r in json.loads((HERE / "budget-scan.json").read_text()) if r["id"] == GRAPH.stem)
    (vertices,) = row["tight_sets"]
    part = graph.subgraph(vertices)
    assert len(vertices) == 28 and part.number_of_edges() == 6 * 28 - 12
    return graph, part


def has_cycle(edges):
    graph = nx.Graph(edges)
    return graph.number_of_edges() > graph.number_of_nodes() - nx.number_connected_components(graph)


def small_cuts(graph, most=4):
    for size in range(most + 1):
        for cut in combinations(sorted(graph), size):
            rest = graph.subgraph(set(graph).difference(cut))
            if not nx.is_connected(rest):
                yield cut, sorted(map(len, nx.connected_components(rest)))


def splits_with_two_cycles(graph, cut):
    """How many of the 2^e ways to split the edges inside the cut leave a cycle in both layers."""
    inside = list(graph.subgraph(cut).edges)
    found = 0
    for bits in product((0, 1), repeat=len(inside)):
        layers = [[e for e, b in zip(inside, bits) if b == layer] for layer in (0, 1)]
        found += all(map(has_cycle, layers))
    return len(inside), found


def random_triangulation(n, rng):
    """A stacked triangulation, then random flips. Returns the triangles."""
    corners = list(range(n))
    rng.shuffle(corners)
    faces = {frozenset(f) for f in combinations(corners[:4], 3)}
    for v in corners[4:]:
        face = rng.choice(sorted(map(sorted, faces)))
        faces.remove(frozenset(face))
        faces |= {frozenset((v, *pair)) for pair in combinations(face, 2)}
    for _ in range(10 * n):
        edges = {frozenset(e) for f in faces for e in combinations(f, 2)}
        a, b = rng.choice(sorted(map(sorted, edges)))
        one, two = (f for f in faces if {a, b} <= f)
        c, d = *(one - {a, b}), *(two - {a, b})
        if frozenset((c, d)) not in edges:
            faces = faces - {one, two} | {frozenset((a, c, d)), frozenset((b, c, d))}
    return faces


def control(seconds):
    """In random triangulations, every random vertex set that separates contains a cycle."""
    rng, stop = random.Random(1), time.time() + seconds
    tested = cuts = 0
    sizes = {}
    while time.time() < stop:
        n = rng.randrange(6, 15)
        graph = nx.Graph([e for f in random_triangulation(n, rng) for e in combinations(f, 2)])
        assert graph.number_of_edges() == 3 * n - 6 and nx.check_planarity(graph)[0]
        for _ in range(200):
            cut = rng.sample(range(n), rng.randrange(2, n - 1))
            tested += 1
            if not nx.is_connected(graph.subgraph(set(graph).difference(cut))):
                cuts += 1
                sizes[len(cut)] = sizes.get(len(cut), 0) + 1
                assert has_cycle(graph.subgraph(cut).edges), (sorted(graph.edges), cut)
    print(f"{tested} random vertex sets, {cuts} of them separators, all with a cycle inside")
    print("separators by size:", dict(sorted(sizes.items())))


def write(directory):
    sys.path.insert(0, str(HERE.parents[2] / "tools"))
    from pysat.solvers import Glucose4

    import earth_moon_certificate as evidence
    import earth_moon_solver as solver

    graph, part = tight_part()
    labels = sorted(part)
    index = {v: i for i, v in enumerate(labels)}
    n, edges = 28, evidence.normalize_edges([(index[u], index[v]) for u, v in part.edges], 28)
    cut = min(cut for cut, _ in small_cuts(part))
    rows = [{"kind": evidence.NO_COUNTS},
            {"kind": evidence.SEPARATOR, "vertices": [index[v] for v in cut], "within": list(range(n))}]
    for row in rows:
        evidence.validate_obstruction(n, edges, row)
    core, whole = directory / "tight-28-156", directory / GRAPH.stem
    for folder in (core, whole):
        folder.mkdir(parents=True)
    evidence.write_json(core / "graph.json", {"num_vertices": n, "edges": edges, "labels": labels})
    evidence.write_json(core / "obstructions.json", rows)
    n_vars, clauses = evidence.partition_formula(n, edges, rows)
    with Glucose4(bootstrap_with=clauses, with_proof=True) as sat:
        assert not sat.solve()
        solver.write_proof(core, "nonbiplanar", n_vars, clauses, sat)
    order, union, _ = evidence.read_graph(GRAPH)
    evidence.write_json(whole / "graph.json", {"num_vertices": order, "edges": union})
    evidence.write_json(whole / "core.json", {
        "attempt": f"../{core.name}", "graph_sha256": evidence.digest(core / "graph.json"), "map": labels})


def main():
    if sys.argv[1:2] == ["control"]:
        return control(float(sys.argv[2]))
    if sys.argv[1:2] == ["write"]:
        return write(Path(sys.argv[2]))
    _, part = tight_part()
    print("28 vertices, 156 edges. Cuts of at most four vertices:")
    refuted = False
    for cut, sizes in small_cuts(part):
        inside, found = splits_with_two_cycles(part, cut)
        refuted |= not found
        print(f"  {cut} leaves components of sizes {sizes}; of the {2 ** inside} splits of its "
              f"{inside} inside edges, {found} give both layers a cycle")
    print("0890 is not biplanar" if refuted else "no conclusion")


if __name__ == "__main__":
    main()
