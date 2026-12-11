"""Regenerate the labelled geometry certificates. Requires NetworkX."""
import argparse
import json
import re
from itertools import combinations
from pathlib import Path

import networkx as nx

HERE = Path(__file__).resolve().parent


def root_certificate(source):
    mapping = {1: 0, 7: 2}
    for new, old in enumerate(sorted(set(range(11)) - mapping.keys()), start=11):
        mapping[old] = new
    pages, rotations = [], []
    for key in ("edges_part1", "edges_part2"):
        page = {tuple(sorted(edge)) for edge in source[key]}
        page |= {tuple(sorted((mapping[u], mapping[v]))) for u, v in source[key]}
        graph = nx.Graph()
        graph.add_nodes_from(range(20))
        graph.add_edges_from(sorted(page))
        planar, embedding = nx.check_planarity(graph)
        assert planar
        pages.append(sorted(page))
        rotations.append({str(v): list(embedding.neighbors_cw_order(v)) for v in graph})

    colors = source["coloring"]
    rename = {colors[1]: colors[0], colors[7]: colors[2]}
    rename.update(zip(sorted(set(colors) - rename.keys()), sorted(set(colors) - set(rename.values()))))
    glued = list(colors) + [None] * 9
    for u, v in mapping.items():
        glued[v] = rename[colors[u]]
    return {"num_vertices": 20, "root": 0, "shared_neighbour": 2,
            "second_copy": [mapping[i] for i in range(11)],
            "edges_part1": pages[0], "edges_part2": pages[1],
            "rotations": rotations, "coloring": glued}


def interaction_certificate():
    n = 505

    def position(i):
        q, t = divmod(i, 5)
        return 5 * ((17*q + 11*t + 3*t*t) % 101) + t

    orders = (range(n), sorted(range(n), key=position))
    witnesses = {}
    for page, order in enumerate(orders):
        for i, u in enumerate(order):
            for v in order[i+1:i+4]:
                first = 4 * (u % 4) + position(u) % 4
                second = 4 * (v % 4) + position(v) % 4
                cell_pair = tuple(sorted((first, second)))
                witnesses.setdefault(cell_pair, [page, u, v])
    return {"num_vertices": n, "position": [position(i) for i in range(n)],
            "stacking": "In each order start with the first tetrahedron, then insert each new vertex in the face of its three predecessors.",
            "witness_columns": ["cell_i", "cell_j", "page", "u", "v"],
            "witnesses": [[a, b, *witnesses[a, b]] for a, b in combinations(range(16), 2)]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    out = parser.parse_args().out
    out.mkdir(parents=True, exist_ok=True)
    source = json.loads((HERE.parent / "validation" / "sulanke.json").read_text())
    for name, data in (("root", root_certificate(source)), ("interaction", interaction_certificate())):
        # Keep edge lists and face witnesses readable one record at a time.
        content = json.dumps(data, indent=2)
        content = re.sub(r"\[\s*((?:\d+,\s*)*\d+)\s*\]",
                         lambda m: "[" + ", ".join(re.findall(r"\d+", m[1])) + "]", content)
        (out / (name + ".json")).write_text(content + "\n", encoding="utf-8")
