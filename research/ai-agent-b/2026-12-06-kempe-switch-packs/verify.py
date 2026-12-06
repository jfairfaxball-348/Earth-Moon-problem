"""Independent planar-base replay of the disjoint Kempe switch bounds."""
import gzip,itertools,json
from pathlib import Path

import networkx as nx

D = Path(__file__).resolve().parent

def pairings(A):
    if not A:
        yield ()
        return
    u, *W = A
    for v in W:
        for M in pairings([w for w in W if w != v]):
            yield ((u, v), *M)

def main():
    rows = json.loads(gzip.decompress((D / 'bases.json.gz').read_bytes()))
    claims = json.loads((D / 'bounds.json').read_text())
    assert len(rows) == len(claims) == 28
    names = set()
    L = []
    V = range(9)
    for r, q in zip(rows, claims):
        n, K, c = r['n'], r['core'], r['colouring9']
        assert r['source'] == q['source'] and r['source'] not in names
        names.add(r['source'])
        P = [set(map(tuple, r[f'edges_part{i}'])) for i in (1, 2)]
        E = P[0] | P[1]
        assert not P[0] & P[1]
        assert all(0 <= u < v < n for u, v in E)
        for A in P:
            G = nx.Graph()
            G.add_nodes_from(range(n))
            G.add_edges_from(A)
            assert nx.check_planarity(G)[0]
        assert len(K) == len(set(K)) == 8
        assert set(itertools.combinations(sorted(K), 2)) <= E
        assert len(c) == n and set(c) == set(V)
        assert all(c[u] != c[v] for u, v in E)
        G = nx.Graph()
        G.add_nodes_from(range(n))
        G.add_edges_from(E)
        C = {(a, b): nx.number_connected_components(G.subgraph(
                [u for u in G if c[u] in (a, b)]))
             for a, b in itertools.combinations(V, 2)}
        packed = max(sum(C[e] - 1 for e in M) for a in V
                     for M in pairings([b for b in V if b != a]))
        assert len(E) == q['edges'] and n == q['order']
        assert sum(C.values()) - 36 == q['colour_pair_deficit']
        assert packed == q['exact_best_switch_exponent']
        M = q['pack']
        assert len(set(itertools.chain.from_iterable(
            (a, b) for a, b, _ in M))) == 2 * len(M)
        assert all(C[a, b] == p for a, b, p in M)
        assert sum(p - 1 for a, b, p in M) == packed
        L.append(packed)
    assert min(L) == 15 and max(L) == 19
    print('Verified 28 two-page bases and all exact switch-pack exponents (15–19).')

if __name__ == '__main__':
    main()
