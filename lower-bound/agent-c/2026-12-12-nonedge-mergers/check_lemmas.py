"""Finite counterchecks for the two hand lemmas, independent of the target corpus."""

from itertools import combinations, product

import networkx as nx


def lobes():
    for core, end in [(nx.complete_graph(5), 1), (nx.complete_bipartite_graph(3, 3), 3)]:
        for extend_x, extend_a in product((False, True), repeat=2):
            graph = core.copy()
            x, a = 0, end
            graph.remove_edge(x, a)
            # Pendant extensions make cut-vertex cases possible.
            if extend_x:
                graph.add_edge(x, len(graph))
                x = len(graph)-1
            if extend_a:
                graph.add_edge(a, len(graph))
                a = len(graph)-1
            assert nx.is_planar(graph)
            restored = graph.copy()
            restored.add_edge(x, a)
            assert not nx.is_planar(restored)
            yield graph, x, a


def check_overlaps():
    count = 0
    for (left, x, a), (right, y, b) in product(lobes(), repeat=2):
        overlaps = [(None, None)] + list(product(set(left)-{x}, set(right)-{y}))
        for u, v in overlaps:
            if (u, v) == (a, b):
                continue  # The bridge endpoints cannot coincide.
            labels = {i: i+len(left) for i in right}
            labels[y] = x
            if v is not None:
                labels[v] = u
            joined = nx.compose(left, nx.relabel_nodes(right, labels))
            joined.add_edge(a, labels[b])
            assert not nx.is_planar(joined)
            count += 1
    return count


def check_triangle_deletions():
    count = 0
    for graph in nx.graph_atlas_g():
        if any(nx.triangles(graph).values()):
            continue
        for u, v in nx.non_edges(graph):
            nu, nv = set(graph[u]), set(graph[v])
            conflict = graph.subgraph(nu ^ nv)
            matching = nx.max_weight_matching(conflict, maxcardinality=True)
            q = nx.relabel_nodes(graph, {v: u})
            triangles = [set(combinations(sorted(c), 2)) for c in nx.enumerate_all_cliques(q) if len(c) == 3]
            # Count arbitrary edge deletions, including edges away from the merged vertex.
            edges = set().union(*triangles)
            cost = next(k for k in range(len(edges)+1) if any(
                all(t.intersection(deleted) for t in triangles) for deleted in combinations(edges, k)))
            assert cost == len(matching)
            assert q.size() == graph.size() - len(nu & nv)
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    print("Planar overlap cases", check_overlaps())
    print("Triangle-free atlas mergers", check_triangle_deletions())
