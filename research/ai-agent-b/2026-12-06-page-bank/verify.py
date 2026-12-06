"""Independently enumerate every labelled page-bank recombination."""
import collections
import functools
import gzip
import itertools
import json
from pathlib import Path

import networkx as nx


def edge(u, v):
    return (min(u, v), max(u, v))


@functools.cache
def induced_bijections(K, source, target):
    """All degree-preserving bijections; retain the edge-preserving ones."""
    A, B = set(source), set(target)
    if len(A) != len(B):
        return ()
    ds = collections.Counter(v for e in A for v in e)
    dt = collections.Counter(v for e in B for v in e)
    S = [[u for u in K if ds[u] == d] for d in range(8)]
    T = [[u for u in K if dt[u] == d] for d in range(8)]
    if [len(g) for g in S] != [len(g) for g in T]:
        return ()
    work = []
    for sections in itertools.product(*(itertools.permutations(g) for g in T)):
        mapping = dict(zip(itertools.chain.from_iterable(S),
                           itertools.chain.from_iterable(sections)))
        if {edge(mapping[u], mapping[v]) for u, v in A} == B:
            work.append(mapping)
    return tuple(work)


def main():
    p = Path(__file__).resolve().with_name('evidence.json.gz')
    data = json.loads(gzip.decompress(p.read_bytes()))
    assert data['state'] == 'complete' and not data['unresolved']
    roster = collections.defaultdict(list)
    for row in data['bases']:
        n, K = row['n'], tuple(sorted(row['core']))
        P, Q = (frozenset(map(tuple, row[f'edges_part{i}'])) for i in (1, 2))
        assert not P & Q and len(K) == len(set(K)) == 8
        assert set(itertools.combinations(K, 2)) <= P | Q
        for L in (P, Q):
            assert all(0 <= u < v < n for u, v in L)
            G = nx.Graph()
            G.add_nodes_from(range(n))
            G.add_edges_from(L)
            assert nx.check_planarity(G)[0]
        c = row['colouring9']
        assert len(c) == n and all(0 <= v < 9 for v in c)
        assert all(c[u] != c[v] for u, v in P | Q)
        roster[n, K].append((P, Q))
    assert len(data['bases']) == 58
    assert len({r['source'] for r in data['bases']}) == 58
    colours = {(j['n'], frozenset(map(tuple, j['edges']))): j['c']
               for j in data['proper9']}
    assert len(colours) == len(data['proper9']) == 389
    keys = set()
    stats = collections.Counter()
    for (n, K), rows in roster.items():
        clique = set(itertools.combinations(K, 2))
        for L, R in itertools.product(rows, repeat=2):
            for P, Q in itertools.product(L, R):
                stats['ordered_oriented_pairs'] += 1
                source = tuple(sorted(Q & clique))
                target = tuple(sorted(clique - P))
                for m in induced_bijections(K, source, target):
                    stats['compatible_k8_maps'] += 1
                    other = {edge(m.get(u, u), m.get(v, v)) for u, v in Q}
                    if P & other:
                        stats['edge_overlap_rejections'] += 1
                        continue
                    stats['actual_page_pairs'] += 1
                    union = P | other
                    assert clique <= union
                    key = n, union
                    if key not in keys:
                        c = colours[key]
                        assert len(c) == n and all(0 <= v < 9 for v in c)
                        assert all(c[u] != c[v] for u, v in union)
                        keys.add(key)
    assert keys == set(colours) and dict(stats) == data['enumeration']
    print('Verified 58 inputs and 389 distinct page unions.', dict(stats))


if __name__ == '__main__':
    main()
