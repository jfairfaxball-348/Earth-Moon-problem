"""Rebuild the Ore chain, check its two pages and certify the exact rail target."""
import base64
import gzip
from itertools import combinations, product
import json
from pathlib import Path

import networkx as nx


def edge(u, v):
    assert u != v
    return tuple(sorted((u, v)))


def es(U):
    return {edge(*f) for f in U}


def K(U):
    return es(combinations(U, 2))


def G(n, E):
    assert all(0 <= u < v < n for u, v in E)
    a = nx.Graph()
    a.add_nodes_from(range(n))
    a.add_edges_from(E)
    return a


def pentagon_join(V, k):
    A, B = V[:k], V[k:]
    assert len(B) == 5
    return K(A) | es(product(A, B)) | es(zip(B, B[1:] + B[:1]))


def proper(n, E, w, count):
    assert len(w) == n and set(w) <= set(range(count))
    assert all(w[u] != w[v] for u, v in E)


def verify_body(D):
    n = 10
    E = pentagon_join(list(range(n)), 5)
    assert E == es(D['start_edges'])
    # Start has rank eight. Every Ore composition preserves the lower
    # bound: a seven-word equates the deleted pair, rejoining the split
    # K8 or split K5+C5 into an eight-chromatic graph.
    for i, row in enumerate(D['steps']):
        final = i == len(D['steps']) - 1
        x, y = row['deleted']
        assert edge(x, y) in E
        V = row['vertices']
        assert V == list(range(n, n + (9 if final else 7)))
        L, R = map(set, (row['attach_left'], row['attach_right']))
        assert not L & R and L | R == set(V)
        if final:
            assert row['split_kind'] == 'split_K5_join_C5'
            assert len(L & set(V[:4])) == len(R & set(V[:4])) == 2
            B = pentagon_join(V, 4)
        else:
            assert row['split_kind'] == 'split_K8' and sorted((len(L), len(R))) == [3, 4]
            B = K(V)
        X = B | es(product([x], L)) | es(product([y], R))
        assert X == es(row['edges_added'])
        E = (E - {edge(x, y)}) | X
        n += len(V)
    t = len(D['steps']) - 1
    assert n == D['n'] == 19 + 7*t and len(E) == 79 + 27*t and E == es(D['edges'])
    assert max(map(len, nx.find_cliques(G(n, E)))) == 6
    proper(n, E, D['colouring8'], 8)
    P, Q = map(es, D['pages'])
    assert not P & Q and E == P | Q
    for U in (P, Q):
        ok, rotation = nx.check_planarity(G(n, U))
        assert ok
        rotation.check_structure()
    print(f'Exact eight, clique six, {n}/{len(E)}, actual sheets {len(P)}+{len(Q)}')
    return n, E, t


def verify_hajos(z):
    E = es(z['edges'])
    n = z['n']
    root = z['root']
    bridge = edge(*z['bridge'])
    seen = {root}
    owned = [set(), set()]
    tips, lengths, caps = [], [], []
    for row in z['rows']:
        D = row['donor']
        d, W, t = verify_body(D)
        lengths.append(t)
        x, y = row['removed']
        xy = edge(x, y)
        assert xy in W and max(x, y) <= 4
        M = row['map']
        assert len(M) == len(set(M)) == d and set(M) & seen == {root}
        assert M[x] == root
        seen.update(M)
        caps.append(set(M[:10]))
        tips.append(M[y])
        phase = row['phase']
        assert phase in (0, 1) and xy in es(D['pages'][phase])
        for j in (0, 1):
            owned[j].update(edge(M[u], M[v]) for u, v in es(D['pages'][j ^ phase]) - {xy})
    assert n == len(seen) and seen == set(range(n))
    assert bridge == edge(*tips) and bridge not in owned[0] | owned[1]
    owned[0].add(bridge)
    assert owned == list(map(es, z['pages'])) and owned[0] | owned[1] == E and not owned[0] & owned[1]
    for U, w in zip(owned, z['rotations'], strict=True):
        a = nx.PlanarEmbedding()
        a.add_nodes_from(range(n))
        a.set_data({i: row for i, row in enumerate(w)})
        assert es(a.edges) == U
        a.check_structure()
    proper(n, E, z['colouring8'], 8)
    assert max(map(len, nx.find_cliques(G(n, E)))) == 6
    q = z['target']
    t = sum(lengths)
    assert q['probes'] == [n, n+1] and q['n'] == n+2 == 39+7*t
    F = es(q['edges'])
    assert F == E | {edge(n, n+1)} | es(product(range(n), (n, n+1)))
    assert len(F) == 232+41*t and q['deficit'] == t-10
    # In any seven-colouring of the Hajós donor, the two former
    # deleted edges each have equal ends, contradicting the bridge.
    # The two adjacent universal probes consume two further colours.
    proper(n+2, F, q['colouring10'], 10)
    print(f'native rank-eight Hajós donor {n}/{len(E)}, sheets {[len(U) for U in owned]}')
    # The two dense starting caps share one actual donor root and
    # both new universal probes. Their two deleted donor edges are
    # already absent when the 116 induced edges below are counted.
    C = caps[0] | caps[1] | {n, n+1}
    H = {f for f in F if set(f) <= C}
    assert caps[0] & caps[1] == {root}
    assert len(C) == 21 and len(H) == 116 > 6*len(C)-12
    print(f'exact-ten target {n+2}/{len(F)} is nonbiplanar: induced 21/116 exceeds 114')


def main():
    f = Path(__file__).with_name('receipt.json.gz.b64')
    for z in json.loads(gzip.decompress(base64.b64decode(f.read_text()))):
        verify_hajos(z)


if __name__ == '__main__':
    main()
