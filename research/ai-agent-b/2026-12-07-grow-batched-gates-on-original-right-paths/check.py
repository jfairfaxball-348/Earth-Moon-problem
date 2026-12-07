"""Verify literal paths, sheets, and the exact 10-colour quotient, not the search."""
import base64
import gzip
import json
from itertools import combinations, product
from pathlib import Path

import networkx as nx


def edge(u, v):
    assert u != v
    return tuple(sorted((u, v)))


def edges(pairs):
    return {edge(*f) for f in pairs}


def graph(n, E):
    assert all(0 <= u < v < n for u, v in E)
    g = nx.Graph()
    g.add_nodes_from(range(n))
    g.add_edges_from(E)
    return g


def proper(n, E, col, count):
    assert len(col) == n and set(col) <= set(range(count))
    assert all(col[u] != col[v] for u, v in E)


def sheets(n, pages, count, col):
    A, B = map(edges, pages)
    assert not A & B
    assert list(map(len, (A, B))) == list(map(len, pages))
    for W in (A, B):
        ok, embedding = nx.check_planarity(graph(n, W))
        assert ok
        embedding.check_structure()
    proper(n, A | B, col, count)
    return A, B


def clique(U):
    return edges(combinations(U, 2))


def cycle(U):
    return edges(zip(U, U[1:] + U[:1]))


def donor():
    # K5 join C5 requires eight colours: five disjoint from the odd ring's three.
    return clique(range(5)) | cycle(list(range(5, 10))) | edges(product(range(5), range(5, 10)))


def strip(R, H):
    return edges(zip(R, R[1:])) | edges(product(H, R)) | clique(H)


def verify_mount(a, n, m, k, more):
    assert a['n'] == n and a['outside_two'] == more
    P = sheets(n, [a['edges_part1'], a['edges_part2']], 9, a['colouring9'])
    E = P[0] | P[1]
    assert E == edges(a['edges']) and len(E) == m
    R, H, p = (a[key] for key in ('actual_right_path', 'private_reserve_positions', 'actual_probe_pair'))
    assert len(set(R)) == k and set(R) <= set(a['right'])
    assert set(p) <= set(a['probes']) and len(p) == 2
    F = edges(a['frame_edges'])
    V = set(a['right'] + a['probes'])
    assert F == {f for f in E if set(f) <= V}
    assert clique(a['probes']) <= F
    M = dict(a['donor_map'])
    assert len(M) == len(set(M.values())) == 12 + k
    assert [M[i] for i in range(10, 12 + k)] == p + R
    assert [M[i] for i in range(2)] == H
    assert {M[i] for i in range(10)} == set(range(n)) - V
    assert E == F | edges((M[u], M[v]) for u,v in donor()) | edges(product(p, [M[i] for i in range(2, 10)])) | edges(product(R, H))
    if more:
        assert edges(product(set(a['probes']) - set(p), a['right'])) <= F
    assert strip(R, H) <= P[a['path_page']]
    assert clique(R) & E - edges(zip(R, R[1:])) <= P[1 - a['path_page']]


def all_partitions(V, E, k):
    # Restricted-growth set partitions in a fixed (non-DSATUR) vertex order.
    previous = [{u for u,w in E if w == v} for v in range(V)]
    word = []
    def visit(used):
        if len(word) == V:
            yield tuple(word)
            return
        forbidden = {word[u] for u in previous[len(word)]}
        for c in range(min(used + 1, k)):
            if c not in forbidden:
                word.append(c)
                yield from visit(max(used, c + 1))
                word.pop()
    yield from visit(0)


def verify_target(z):
    target = z['target']
    n, E = target['n'], edges(target['edges'])
    N = z['n']
    assert (n, len(E), N) == (183, 1085, 218)
    P = sheets(N, [z['edges_part1'], z['edges_part2']], 9, z['colouring9'])
    J = z['quotient_map']
    assert len(J) == N and set(J) == set(range(n))
    assert J[:23] == list(range(23))
    assert all(J.count(p) == 1 for p in target['probes'])
    projected = edges((J[u], J[v]) for u,v in P[0] | P[1])
    assert len(projected) == len(P[0] | P[1]) == len(E) and projected == E
    proper(n, E, target['colouring10'], 10)
    F = edges(target['actual_shell'])
    frame = set(target['right'] + target['probes'])
    assert frame == set(range(len(frame)))
    assert F == {f for f in E if set(f) <= frame}
    EM, private, gates = set(F), set(), []
    for i, row in enumerate(target['pair_conflicts']):
        p, R, M = row['probes'], row['right'], row['maps']
        H = set(row['holes'])
        assert H and H < set(range(10))
        assert len(M) == len(set(M)) == 12 + len(R) and M[10:] == p + R
        assert set(p) <= set(target['probes']) and edge(*p) in F
        assert set(R) <= set(target['right'])
        assert not set(M[:10]) & (private | frame)
        private.update(M[:10])
        allowed = edges(row['sources_edges'])
        D = {f for f in allowed if f[1] < 10}
        body = graph(10, D)
        # A recognition check allowing independent labelings of the same join.
        assert nx.is_isomorphic(body, graph(10, donor()))
        W = D | edges(product((10,11),set(range(10))-H)) | edges(product(range(12,len(M)),H))
        if i:
            assert W == edges(row['sources_edges'])
        if not i:
            assert len(H) == 2
            assert edges(row['sources_edges']) == donor()
            assert R == target['actual_right_path']
            assert any(strip(R, [M[x] for x in sorted(H)]) <= A for A in P)
        EM |= edges((M[u],M[v]) for u,v in W)
        gates.append((p,R))
    assert len(gates) == 17 and EM == E and private | frame == set(range(n))
    counts = [0,0]
    for word in all_partitions(len(frame), F, 9):
        # If the two adjacent p hues both appear on R, every body vertex
        # loses both hues; the eight-chromatic body cannot use only seven.
        hits = [{word[u] for u in p} <= {word[v] for v in R} for p,R in gates]
        assert any(hits)
        counts[0] += 1
        counts[1] += hits[0]
    assert counts == [210, 60]
    assert counts == [target['nine_frame_partition_count'], target['frame_partitions_covered_by_real_path']]
    print(f'{n}/{len(E)} exact 10; all {counts[0]} frame partitions blocked, {counts[1]} by the original path')
    print(f'{N}/{len(E)} distinct proper-nine drawing, page sizes {[len(w) for w in P]}')


def main():
    f = Path(__file__).with_name('receipt.json.gz.b64')
    bank = json.loads(gzip.decompress(base64.b64decode(f.read_text())))
    a = bank['A20']
    W = sheets(a['n'], a['pages'], 9, a['nine'])
    assert len(a['right']) == 20
    assert strip(a['right'], a['holes']) <= W[a['active_page']]
    assert W[0] | W[1] == edges(a['edges'])
    verify_mount(bank['K7path5'], 19, 88, 5, False)
    verify_mount(bank['framepath4'], 23, 119, 4, True)
    print('Verified original-label right paths: K7 length 5 vertices; complete four-probe frame length 4 vertices')
    verify_target(bank['target'])


if __name__ == '__main__':
    main()
