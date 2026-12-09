"""Replay the heavy whole-pentagon equality exclusion (Python 3, networkx)."""
import itertools
import networkx as nx

CYCLE = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)]
# Up to page swap, rotation and reflection: all edges; one minority edge;
# two adjacent or two nonadjacent minority edges.
CASES = [31, 15, 7, 11]
MASKS = range(32)
TRIPLES = [sum(1 << u for u in t) for t in itertools.combinations(range(5), 3)]
CONTACTS = [[q, q ^ 31] for q in MASKS]
LOADS = [[max(0, d.bit_count() - 2) for d in p] for p in CONTACTS]
COST = [sum(max(0, 2 - d.bit_count()) for d in p) for p in CONTACTS]
TRIPLE_IDS = [[tuple(j for j, t in enumerate(TRIPLES) if t & d == t) for d in p]
              for p in CONTACTS]


def subdivision_check(all_edges):
    """Get a candidate obstruction; check it without a planarity call."""
    board = nx.Graph(all_edges)
    ok, obj = nx.check_planarity(board, counterexample=True)
    if ok:
        return False
    assert {frozenset(e) for e in obj.edges} <= {frozenset(e) for e in all_edges}
    assert nx.is_connected(obj)
    roots = {v for v, d in obj.degree if d != 2}
    reduced = nx.Graph()
    used = set()
    for v in roots:
        for w in obj[v]:
            e = frozenset((v, w))
            if e in used:
                continue
            used.add(e)
            prev = v
            while w not in roots:
                nxt, = set(obj[w]) - {prev}
                e = frozenset((w, nxt))
                assert e not in used
                used.add(e)
                prev, w = w, nxt
            assert w != v and not reduced.has_edge(v, w)
            reduced.add_edge(v, w)
    assert len(used) == obj.number_of_edges()
    if len(reduced) == 5:
        assert reduced.number_of_edges() == 10
    else:
        assert len(reduced) == 6 and set(dict(reduced.degree()).values()) == {3}
        assert nx.is_bipartite(reduced)
    return True


def scan(mask):
    cores = [[e for j, e in enumerate(CYCLE) if (mask >> j & 1) == 1 - i]
             for i in range(2)]
    comps = []
    for edges in cores:
        graph = nx.Graph()
        graph.add_nodes_from(range(5))
        graph.add_edges_from(edges)
        comps.append([sum(1 << u for u in c) for c in nx.connected_components(graph)])
    pairs = list(itertools.product(*comps))
    boxes = [sum(1 << j for j, (a, b) in enumerate(pairs)
                 if p[0] & a and p[1] & b) for p in CONTACTS]
    profiles = 0
    loads = [0, 0]
    triples = [[0]*10 for _ in range(2)]
    word = []

    def visit(lo, penalty, occupied):
        nonlocal profiles
        j = len(word)
        if j == 9:
            profiles += 1
            pages = [p.copy() for p in cores]
            for w, q in enumerate(word, 5):
                for i in range(2):
                    pages[i].extend((u, w) for u in range(5) if CONTACTS[q][i] >> u & 1)
            assert any(subdivision_check(edges) for edges in pages), (mask, word)
            return
        if j == 6:
            lo = 0
        for q in range(lo, 32):
            if penalty + COST[q] > 3 or (j >= 6 and occupied & boxes[q]):
                continue
            L, R = LOADS[q]
            X, Y = TRIPLE_IDS[q]
            if loads[0] + L > 6 or loads[1] + R > 6:
                continue
            if any(triples[0][t] == 2 for t in X) or any(triples[1][t] == 2 for t in Y):
                continue
            loads[0] += L
            loads[1] += R
            for t in X:
                triples[0][t] += 1
            for t in Y:
                triples[1][t] += 1
            word.append(q)
            visit(q, penalty + COST[q], occupied | boxes[q] if j < 6 else occupied)
            word.pop()
            loads[0] -= L
            loads[1] -= R
            for t in X:
                triples[0][t] -= 1
            for t in Y:
                triples[1][t] -= 1

    visit(0, 0, 0)
    return profiles


if __name__ == "__main__":
    counts = [scan(mask) for mask in CASES]
    assert counts == [0, 0, 147, 5], counts
    print("Contact cases checked and native whole-pentagon equality excluded:", counts)
