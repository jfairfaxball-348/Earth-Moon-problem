"""Find a small nonbiplanarity certificate in a graph JSON with num_vertices and edges."""
import argparse
from itertools import combinations
import json
from pathlib import Path

import networkx as nx


def mask(vertices):
    return sum(1 << v for v in vertices)


def members(value):
    while value:
        bit = value & -value
        yield bit.bit_length() - 1
        value ^= bit


def find(n, edges):
    g = nx.empty_graph(n)
    g.add_edges_from(edges)
    all_vertices = (1 << n) - 1
    neighbours = [mask(g[v]) for v in range(n)]
    cliques = list(nx.find_cliques(g))
    for clique in cliques:
        if len(clique) >= 9:
            return {"direct": sorted(clique[:9])}

    # A template consists of a vertex set and the subset the root must see.
    # Completing it gives K9, or K7 joined to a triple. Edges within the
    # triple are immaterial. The root may belong to either side of the join.
    templates = set()
    for size in (8, 7, 6):
        cores = {mask(q) for c in cliques for q in combinations(c, size)}
        for core in cores:
            common = all_vertices
            for v in members(core):
                common &= neighbours[v]
            if size == 8:
                templates.add((core, core))
            elif size == 7:
                if common.bit_count() >= 3:
                    return {"direct": [*members(core), *list(members(common))[:3]]}
                for outside in combinations(members(common), 2):
                    templates.add((core | mask(outside), core))
            else:
                for outside in combinations(members(common), 3):
                    full = core | mask(outside)
                    templates.add((full, full))

    ordered = sorted(templates)
    for root in range(n):
        eligible = [(side, required & ~neighbours[root])
                    for side, required in ordered if not (side >> root) & 1]
        branches = {}
        for side, missing in eligible:
            possible = all_vertices & ~(side | neighbours[root] | (1 << root))
            for v in members(missing):
                possible &= neighbours[v]
            for c in members(possible):
                branches.setdefault(c, []).append(side)
        for side, missing in eligible:
            if not missing:
                return {"direct": [root, *members(side)]}
            choices = {}
            for c in members(missing):
                other = next((b for b in branches.get(c, ()) if not b & side), None)
                if other is None:
                    break
                choices[str(c)] = list(members(other))
            else:
                return {"root": root, "side": list(members(side)), "missing": list(members(missing)),
                        "branches": choices}
    return None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    data = json.loads(parser.parse_args().graph.read_text(encoding="utf-8"))
    print(json.dumps(find(data["num_vertices"], data["edges"]), indent=2))
