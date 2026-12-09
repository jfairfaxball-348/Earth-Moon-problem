"""Independent replay: K9 and K10 minus a triangle are not biplanar.

Requires networkx. Generates all simple spherical triangulations by vertex
splits, rather than using a precomputed plantri census. See research note for
completeness proof (contractible edge and inverse vertex split).
"""
from itertools import combinations
from collections import defaultdict
import networkx as nx


def split_graph(g, v, arc):
    h = g.copy()
    w = len(g)
    h.add_node(w)
    h.add_edge(v, w)
    for u in arc:
        h.add_edge(w, u)
    for u in arc[1:-1]:
        h.remove_edge(v, u)
    return h


def next_order(graphs):
    buckets = defaultdict(list)
    for g in graphs:
        planar, emb = nx.check_planarity(g)
        assert planar
        for v in g:
            ring = list(emb.neighbors_cw_order(v))
            d = len(ring)
            # One directed arc for each unordered pair of distinct endpoints.
            # The other arc gives an isomorphic graph (swap v and w).
            for i, j in combinations(range(d), 2):
                h = split_graph(g, v, ring[i:j+1])
                assert h.number_of_edges() == 3*len(h)-6
                key = (tuple(sorted(dict(h.degree()).values())),
                       nx.weisfeiler_lehman_graph_hash(h, iterations=3))
                if not any(nx.is_isomorphic(h, old) for old in buckets[key]):
                    assert nx.check_planarity(h)[0]
                    buckets[key].append(h)
    return [h for group in buckets.values() for h in group]


def main():
    graphs = [nx.complete_graph(4)]
    expected = {4:1, 5:1, 6:2, 7:5, 8:14, 9:50, 10:233}
    for n in range(4, 11):
        if n > 4:
            graphs = next_order(graphs)
        print(f'n={n}: {len(graphs)} triangulations', flush=True)
        assert len(graphs) == expected[n]
        if n == 9:
            assert all(not nx.check_planarity(nx.complement(g))[0] for g in graphs)
            print('K9: all 50 complement tests nonplanar', flush=True)
        elif n == 10:
            count = 0
            for g in graphs:
                c = nx.complement(g)
                for triangle in combinations(g.nodes, 3):
                    residual = c.copy()
                    residual.remove_edges_from(combinations(triangle, 2))
                    assert not nx.check_planarity(residual)[0], (g.edges, triangle)
                    count += 1
            assert count == 233*120
            print(f'K10 minus triangle: all {count} complement tests nonplanar', flush=True)


if __name__ == '__main__':
    main()
