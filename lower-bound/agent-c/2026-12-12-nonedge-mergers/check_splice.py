"""Independently reconstruct the one-join obstruction and the sharp nine-colour comparison."""

from itertools import combinations
from pathlib import Path
import json

import networkx as nx


def private_tail_image(order, overlap):
    # Two K_order's with root 0, tails 1 and 2, and 'overlap' common interior vertices.
    first = list(range(3, order+1))
    second = first[:overlap] + list(range(order+1, 2*order-1-overlap))
    left = nx.complete_graph([0, 1, *first])
    right = nx.complete_graph([0, 2, *second])
    left.remove_edge(0, 1)
    right.remove_edge(0, 2)
    graph = nx.compose(left, right)
    graph.add_edge(1, 2)
    return graph, set(first) & set(second)


def check_edge_deletions():
    for t in range(9):
        g, common = private_tail_image(10, t)
        k9s = [set(c) for c in nx.enumerate_all_cliques(g) if len(c) == 9]
        assert k9s
        unavoidable = {tuple(sorted((u, v))) for u, v in g.edges if all({u, v} <= c for c in k9s)}
        if t in (0, 1, 8):
            assert not unavoidable
            continue
        assert unavoidable == set(combinations(sorted(common), 2))
        # Interior vertices in 'common' are interchangeable.
        assert all(set(g[v]) | {v} == set(g) for v in common)
        p, q = min(unavoidable)
        d = g.copy()
        d.remove_edge(p, q)
        assert (len(d), d.size()) == (19-t, 88-t*(t+1)//2)
        if t in (5, 6):
            assert d.size() > 6*len(d)-12
            continue
        body = d.subgraph(set(d)-common)
        assert nx.is_connected(body)
        protectors = [set(c) for c in nx.enumerate_all_cliques(d.subgraph(set(d)-{p, q})) if len(c) == 7]
        for edge in body.edges:
            assert any(c.isdisjoint(edge) for c in protectors)
        if t <= 4:
            # Each layer has a pole whose neighbours are among the other t-2 common sites.
            assert d.size() > 2*(3*(len(d)-1)-6) + 2*(t-2)
        else:
            assert t == 7 and len(body) == body.size() == 5
            assert all(k == 2 for _, k in body.degree)
            assert d.size() == 6*len(d)-12 and 2*(5-(t-2-3)) > body.size()
    print("PASS. Deleting one edge from any proper image of the two-K10 join leaves a nonbiplanar graph.")


def nine_colour_comparison():
    g, _ = private_tail_image(9, 0)
    # The last two mergers of different interior pairs lead to the archived 5+1 chart.
    first = nx.relabel_nodes(g, {10: 3})
    last = nx.relabel_nodes(first, {11: 4})
    assert [(len(h), h.size()) for h in (g, first, last)] == [(17, 71), (16, 70), (15, 68)]
    root = Path(__file__).resolve().parents[3]
    archive = root / "lower-bound/agent-b/2026-12-10-grouped-wide-reserve/certificate.json"
    chart, = [r for r in json.loads(archive.read_text())["charts"] if r["sizes"] == [5, 1] and not r["compares"]]
    left, right = [nx.Graph([tuple(e) for e in page]) for page in chart["pages"]]
    assert nx.is_planar(left) and nx.is_planar(right)
    assert {frozenset(e) for e in left.edges}.isdisjoint(frozenset(e) for e in right.edges)
    union = nx.compose(left, right)
    assert nx.is_isomorphic(last, union)
    word = chart["words9"][0][2]
    assert len(set(word)) == 9 and all(word[x] != word[y] for x, y in union.edges)
    print("PASS. The 16/70 to 15/68 merger has a certified biplanar, exactly nine-colour endpoint.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    check_edge_deletions()
    nine_colour_comparison()
