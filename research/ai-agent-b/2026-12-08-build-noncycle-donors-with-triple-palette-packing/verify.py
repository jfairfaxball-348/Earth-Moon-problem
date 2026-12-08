"""Replay the native sheets, rank and colour-class partitions of both donors."""
import itertools as it
import json
from functools import lru_cache
from pathlib import Path
import networkx as nx

ROOT = Path(__file__).parent

def edge(a, b):
    return tuple(sorted((a, b)))

def verify(path, counts, allowed_never):
    d = json.loads(path.read_text())
    n = d['n']
    P = [set(map(tuple, d[f'edges_part{i}'])) for i in (1, 2)]
    assert n == 24 and not P[0] & P[1]
    U = P[0] | P[1]
    assert U == set(map(tuple, d['edges'])) and len(U) == 109
    for i, A in enumerate(P):
        g = nx.Graph(A)
        g.add_nodes_from(range(n))
        ok, R = nx.check_planarity(g)
        assert ok
        R.check_structure()
        native = nx.PlanarEmbedding()
        native.set_data(dict(enumerate(d['rotations'][i])))
        native.check_structure()
        assert {edge(u, v) for u, v in native.edges} == A
    w = d['eight']
    assert len(w) == n and set(w) == set(range(8))
    assert all(w[u] != w[v] for u, v in U)
    triples = [T for T in it.combinations(range(n), 3)
               if all(edge(u, v) not in U for u, v in it.combinations(T, 2))]
    assert triples
    assert all(any(edge(u, v) in U for u, v in it.combinations(S, 2))
               for S in it.combinations(range(n), 4))
    # In eight colours every class contains exactly three vertices.
    # Branching on the least remaining vertex counts each unlabelled
    # partition once, independent of the names of the eight colours.
    masks = [sum(1 << u for u in T) for T in triples]
    by = [[mask for T, mask in zip(triples, masks) if u in T] for u in range(n)]
    @lru_cache(None)
    def pack(S):
        if not S:
            return 1
        u = (S & -S).bit_length() - 1
        return sum(pack(S ^ T) for T in by[u] if S & T == T)
    full = (1 << n) - 1
    assert (len(triples), pack(full)) == counts
    viable = {edge(u, v)
              for T, mask in zip(triples, masks) if pack(full ^ mask)
              for u, v in it.combinations(T, 2)}
    never = sorted(set(it.combinations(range(n), 2)) - U - viable)
    assert len(never) == allowed_never
    print(path.name, 'planes:', tuple(map(len, P)), 'chi=8',
          'independent triples:', len(triples), 'partitions:', pack(full),
          'nonedges never same colour:', never)
    return nx.Graph(U)

g = verify(ROOT / 'native-noncycle-donor-24-109-0.json', (320, 14929920), 0)
h = verify(ROOT / 'native-noncycle-donor-24-109-1.json', (330, 7464960), 14)
assert not nx.is_isomorphic(g, h)
