"""Replay the labelled merger certificates. Run with Python 3.10+ and NetworkX."""

import hashlib
import json
import sys
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from math import prod
from pathlib import Path

import networkx as nx

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
S025 = ROOT / "validation/S025"
PACKING = ROOT / "lower-bound/agent-b/2026-12-11-agent-a-packing-cross-screen"
sys.path.insert(0, str(ROOT / "tools"))
from blowup_graph import blowup


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def obstruction_library():
    library = {}
    for row in read(S025 / "C5_CERTIFICATES.json"):
        if not row["certified"]:
            continue
        tag = row["tag"]
        assert row["drat_verdict"] == "UNSAT_DRAT_VERIFIED"
        assert row["justification"]["verdict"] == "ALL_CLAUSES_JUSTIFIED"
        prefix = S025 / "certs" / f"C5-{tag}"
        for ext, key in [(".lemmas.json.gz", "lemmas_gz_sha256"), (".drat.gz", "drat_gz_sha256")]:
            assert digest(prefix.with_suffix(ext).read_bytes()) == row[key]
        edges, _ = blowup("Dhc", list(map(int, tag)))
        saved = [tuple(map(int, line.split())) for line in prefix.with_suffix(".edges").read_text().splitlines()]
        assert saved == edges and len(tag) == 5 and sum(map(int, tag)) == 17
        library[tag] = edges
    assert len(library) == 18
    return library


def check_map(graph, tag, image, library):
    assert len(image) == len(set(image)) == 17 and set(image) <= set(graph)
    assert all(graph.has_edge(image[x], image[y]) for x, y in library[tag])


def quotient(graph, sites):
    root, *others = sites
    assert graph.subgraph(sites).number_of_edges() == 0
    project = dict.fromkeys(others, root)
    return nx.relabel_nodes(graph, project, copy=True)


def check_residual(parent, bags, record, library):
    """Both individual stars are already impossible in the two-face test."""
    u, v = record["pair"]
    a, b = record["bags"]
    assert (u, v) == (bags[a][0], bags[b][0])
    q = quotient(parent, [u, v])
    assert set(q[u]) == set(parent[u]) | set(parent[v])
    for omitted, name in [(u, "omit_first"), (v, "omit_second")]:
        image = record[name]
        check_map(parent.subgraph(set(parent) - {omitted}), record["tag"], image, library)
        check_map(q, record["tag"], [u if x == v else x for x in image], library)
    # Check the actual labelled graphs throughout the four advertised orbits.
    for x in bags[a]:
        for y in bags[b]:
            swap = {u: x, x: u, v: y, y: v}
            expected = nx.relabel_nodes(q, swap, copy=True)
            assert nx.utils.graphs_equal(expected, quotient(parent, [x, y]))
    return q


@lru_cache(None)
def base_cycles(graph6):
    graph = nx.from_graph6_bytes(graph6.encode())
    cycles = []
    for vertices in combinations(graph, 5):
        for tail in permutations(vertices[1:]):
            cycle = (vertices[0], *tail)
            if tail[0] < tail[-1] and all(graph.has_edge(cycle[i-1], cycle[i]) for i in range(5)):
                cycles.append(cycle)
    return cycles


def pure_cycle_test(library):
    patterns = set()
    for tag in library:
        for word in (tag, tag[::-1]):
            for i in range(5):
                patterns.add(tuple(map(int, word[i:] + word[:i])))

    @lru_cache(None)
    def fits(weights):
        return any(all(a <= b for a, b in zip(pattern, weights)) for pattern in patterns)

    def after_deletion(row, site):
        weights = row["weights"].copy()
        weights[site] -= 1
        return any(fits(tuple(weights[i] for i in cycle)) for cycle in base_cycles(row["graph6"]))

    return after_deletion


def dense_bag_union(q, bags, u, v):
    parts = [set(bag) - {u, v} for bag in bags] + [{u}]
    parts = [p for p in parts if p]
    for k in range(1, len(parts) + 1):
        for choice in combinations(parts, k):
            vertices = set.union(*choice)
            if len(vertices) >= 3 and q.subgraph(vertices).number_of_edges() > 6 * len(vertices) - 12:
                return True
    return False


def s025(library):
    corpus = read(ROOT / "validation/S003/survivors_alpha_ge3.json")
    transfers = read(S025 / "TRANSFER_271.json")["rows"]
    colourings = read(ROOT / "validation/S004/chi10_results.json")
    packet = read(HERE / "parent_witnesses.json")
    extra = {(i, tuple(s)): (t, f) for i, s, t, f in read(HERE / "quotient_witnesses.json")}
    special = {int(i): r for i, r in read(HERE / "residuals.json").items()}
    assert len(corpus) == len(packet) == len(transfers) == len(colourings) == 271
    pure_cycle = pure_cycle_test(library)
    counts, kernel_sizes, by_size = Counter(), Counter(), Counter()
    residuals, residual_graphs, parents = [], {}, []
    for i, (original, row, card, colour) in enumerate(zip(corpus, transfers, packet, colourings)):
        assert row["row"] == card["row"] == colour["index"] == i
        g6, weights = original[:2]
        assert [g6, weights] == [row["graph6"], row["weights"]]
        base = nx.from_graph6_bytes(g6.encode())
        edges, bags = blowup(g6, weights)
        assert digest("".join(f"{a} {b}\n" for a, b in edges).encode()) == row["edges_sha256"]
        p = nx.Graph(edges)
        parents.append(p)
        assert len(p) == row["n"] and len(edges) == row["m"]
        for bag in bags:
            assert all(set(p[x]) | {x} == set(p[bag[0]]) | {bag[0]} for x in bag)

        stable = [tuple(sorted(s)) for s in nx.enumerate_all_cliques(nx.complement(base))]
        d = card["dual"]
        assert len(d) == len(bags) and all(isinstance(x, int) and x >= 0 for x in d)
        assert sum(a*b for a, b in zip(d, weights)) > 9 * max(sum(d[x] for x in s) for s in stable)
        word = colour["ten_colouring"]
        assert len(word) == len(p) and len(set(word)) == 10 and all(word[a] != word[b] for a, b in edges)

        original_map = set(row["vertex_map"])
        saturated = []
        for tag, image in [(row["tag"], row["vertex_map"]), *card["maps"]]:
            check_map(p, tag, image, library)
            saturated.append({j for j, bag in enumerate(bags) if set(bag) <= set(image)})
        kernel = set.intersection(*saturated)
        assert all(base.has_edge(a, b) for a, b in combinations(kernel, 2))
        kernel_sizes[len(kernel)] += 1
        counts["fixed injective"] += sum(not {x, y} <= original_map for x, y in nx.non_edges(p))

        for s in stable:
            if len(s) < 2:
                continue
            multiplicity = prod(weights[j] for j in s)
            by_size[len(s)] += multiplicity
            sites = [bags[j][0] for j in s]
            if len(s) == 2 and set(s) <= saturated[0]:
                q = quotient(p, sites)
                if (q.size() <= 6*len(q)-12 and max(map(len, nx.find_cliques(q))) < 9
                    and not any(pure_cycle(row, j) for j in s)
                    and not dense_bag_union(q, bags, *sites)):
                    residuals.append((i, *s, multiplicity))
            if any(len(mask.intersection(s)) <= 1 for mask in saturated):
                counts["parent copy"] += multiplicity
                continue
            q = quotient(p, sites)
            if q.size() > 6 * len(q) - 12:
                counts["Euler"] += multiplicity
            elif any(len(c) >= 9 for c in nx.find_cliques(q)):
                counts["K9"] += multiplicity
            else:
                tag, image = extra.pop((i, s))
                check_map(q, tag, image, library)
                counts["quotient copy"] += multiplicity
        if i in special:
            residual_graphs[i] = check_residual(p, bags, special[i], library)

    assert not extra and counts["fixed injective"] == 39606
    assert by_size == {2: 55745, 3: 128963, 4: 29574}
    assert residuals == [(149,1,4,25), (150,1,4,25), (156,0,7,12), (178,1,5,25)]
    assert kernel_sizes == {0:238, 1:26, 2:7}
    assert nx.is_isomorphic(residual_graphs[156], residual_graphs[178])
    for i, q in residual_graphs.items():
        hits = [j for j, p in enumerate(parents) if len(p) == len(q) and p.size() == q.size()
                and nx.is_isomorphic(p, q)]
        assert hits == {149:[157], 150:[158], 156:[], 178:[]}[i]
    print("S025 labelled class sizes", dict(sorted(by_size.items())), "screens", dict(counts))
    print("Bag counts in certificate intersections", dict(kernel_sizes), "preliminary survivors", residuals)
    return by_size


def seven():
    rows = read(PACKING / "certificate.json")
    drops = [[(0, 2)]] * 4 + [[(0, 1)], [(0, 2), (0, 9)], [(0, 2), (0, 9)]]
    expected = [156, 157, 156, 157, 154, 155, 154]
    counts, by_size = Counter(), Counter()
    for row, drop, target in zip(rows, drops, expected, strict=True):
        p = nx.Graph([tuple(e) for e in row["edges"]])
        n = len(p)
        assert set(p) == set(range(38)) and n == row["n"] and p.size() == len(row["edges"])
        col = [i for i, k in enumerate(row["column_sizes"]) for _ in range(k)]
        w = nx.Graph()
        w.add_nodes_from(p)
        w.add_edges_from((x, y) for x, y in p.edges if col[x] != col[y]
                         and tuple(sorted((col[x], col[y]))) not in drop)
        assert w.size() == target and not any(nx.triangles(w).values())
        threshold = w.size() - (4*n - 8) + 4
        high = [v for v in w if w.degree(v) >= threshold]
        assert all(p.has_edge(x, y) for x, y in combinations(high, 2))
        print(row["label"], "witness edges, max degree, threshold, eligible",
              w.size(), max(dict(w.degree).values()), threshold, sorted(high))

        stable = list(nx.enumerate_all_cliques(nx.complement(p)))
        fives = [set(s) for s in stable if len(s) == 5]
        assert max(map(len, stable)) == 5 and len(fives) == row["independent5_count"]
        assert all(a & b for a, b in combinations(fives, 2)) and not set.intersection(*fives)
        word = row["word10"]
        assert len(word) == n and len(set(word)) == 10 and all(word[x] != word[y] for x, y in p.edges)
        k8s = [set(c) for c in nx.find_cliques(p) if len(c) == 8]
        independent = [set(c) for c in nx.find_cliques(nx.complement(w))]
        for s in stable:
            k = len(s)
            if k < 2:
                continue
            by_size[k] += 1
            neighbours = set.union(*(set(p[v]) for v in s))
            remainder = w.size() - sum(w.degree(v) for v in s)
            order = n-k+1
            if remainder + max(w.degree(v) for v in s) > 4*order-8:
                counts["vertex deletion"] += 1
            elif any(c <= neighbours for c in k8s):
                counts["K9"] += 1
            elif p.size() - sum(p.degree(v) for v in s) + len(neighbours) > 6*order-12:
                counts["Euler"] += 1
            else:
                # Keep W-S, then draw only spokes to an independent subset of its vertices.
                assert remainder + max(len(c & neighbours) for c in independent) > 4*order-8
                counts["triangle-free star"] += 1
    assert by_size == {2: 3440, 3: 18002, 4: 33058, 5: 3162}
    print("Seven labelled class sizes", dict(sorted(by_size.items())), "screens", dict(counts))
    return by_size


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    total = s025(obstruction_library()) + seven()
    print("PASS. All single independent-class folds excluded", sum(total.values()), dict(sorted(total.items())))
