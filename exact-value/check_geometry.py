"""Independent stdlib replay using the repository's spherical rotation verifier."""
import argparse
import json
import sys
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
from check_rotation import check as check_sphere


def edge(u, v):
    return (min(u, v), max(u, v))


def check_root(data, source):
    n = data["num_vertices"]
    root, shared = data["root"], data["shared_neighbour"]
    second = data["second_copy"]
    assert n == 20 and (root, shared) == (0, 2)
    assert len(second) == len(set(second)) == 11
    assert set(second) & set(range(11)) == {root, shared}
    assert (second[1], second[7]) == (root, shared)
    pages = []
    for j, key in enumerate(("edges_part1", "edges_part2")):
        source_page = {edge(*e) for e in source[key]}
        expected = source_page | {edge(second[u], second[v]) for u, v in source_page}
        actual = {edge(*e) for e in data[key]}
        assert expected == actual
        report = check_sphere(n, data[key], data["rotations"][j])
        assert (report["edges"], report["faces"]) == [(51, 33), (48, 30)][j]
        pages.append(actual)
    assert not pages[0] & pages[1]
    graph = pages[0] | pages[1]
    colors = data["coloring"]
    assert len(graph) == 99 and len(colors) == n and len(set(colors)) == 9
    assert all(colors[u] != colors[v] for u, v in graph)
    for ids, core in [(list(range(11)), set(range(6))), (second, {second[i] for i in range(6)})]:
        rim = set(ids) - core
        assert root in core and len(rim) == 5
        assert all(edge(u, v) in graph for u in core for v in set(ids) - {u})
        assert all(sum(edge(u, v) in graph for v in rim - {u}) == 2 for u in rim)
    assert shared < 6 and shared == second[7]
    assert sum(root in e for e in graph) == 19
    assert sum(shared in e for e in graph) == 17

    # For each possible extra vertex of X, check the retraction criterion directly.
    T = {edge(i, j) for i, j in combinations(range(10), 2)
         if i < 5 or j-i in (1, 4)}
    sevens = [set(S) for S in combinations(range(10), 7)
              if all(e in T for e in combinations(S, 2))]
    assert len(sevens) == 5
    admissible = 0
    for mask in range(1 << 10):
        neighbours = {i for i in range(10) if mask >> i & 1}
        if any(S <= neighbours for S in sevens):
            continue
        assert any(all(edge(i, j) in T for j in neighbours) for i in range(10))
        admissible += 1
    assert admissible == 1003


def stacked_page(order):
    # Keep a consistently oriented triangular face as the insertion face.
    # A predecessor face (a,b,c) has b then c consecutive around a.
    a, b, c = order[:3]
    rows = {a: [b, c], b: [c, a], c: [a, b]}
    for d in order[3:]:
        for vertex, left, right in [(a, b, c), (b, c, a), (c, a, b)]:
            row = rows[vertex]
            index = row.index(left) + 1
            assert row[index % len(row)] == right
            row.insert(index, d)
        rows[d] = [a, b, c]
        a, b, c = b, c, d
    edges = {edge(u, v) for u, row in rows.items() for v in row}
    stats = check_sphere(len(order), edges, {str(u): row for u, row in rows.items()})
    assert stats["faces"] == 2 * len(order) - 4
    return edges


def check_interaction(data):
    n, p = data["num_vertices"], data["position"]
    assert n == 505 and sorted(p) == list(range(n))
    for i, v in enumerate(p):
        t = i % 5
        assert v % 5 == t and v // 5 == (17 * (i // 5) + t * (11 + 3*t)) % 101
    orders = (list(range(n)), sorted(range(n), key=p.__getitem__))
    pages = [stacked_page(order) for order in orders]
    for page, order in zip(pages, orders):
        assert len(page) == 1509
        assert page == {edge(order[i], order[j]) for i in range(n)
                        for j in range(i+1, min(n, i+4))}
    assert not pages[0] & pages[1]
    assert all(u % 5 != v % 5 for u, v in pages[0] | pages[1])
    cells = [4 * (i % 4) + p[i] % 4 for i in range(n)]
    assert set(cells) == set(range(16))
    records = data["witnesses"]
    assert len(records) == 120
    assert {(a, b) for a, b, *_ in records} == set(combinations(range(16), 2))
    for a, b, page, u, v in records:
        assert page in (0, 1) and edge(u, v) in pages[page]
        assert edge(cells[u], cells[v]) == (a, b)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Replay requires ordinary Python assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificates", type=Path, default=HERE / "certificates")
    certs = parser.parse_args().certificates
    source = json.loads((HERE.parent / "validation" / "sulanke.json").read_text())
    check_root(json.loads((certs / "root.json").read_text()), source)
    check_interaction(json.loads((certs / "interaction.json").read_text()))
    print("Verified four spherical rotations, nine- and five-colour words, "
          "1003 retractions and all 120 distinct cell conflicts.")
