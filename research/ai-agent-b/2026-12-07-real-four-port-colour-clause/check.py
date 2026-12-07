"""Replay two native weak-identity drawings and the four-port clause."""
import itertools
import json
from pathlib import Path
import networkx as nx


def drawing(n, edge_pages):
    pages = [{tuple(f) for f in W} for W in edge_pages]
    assert all(len(W) == len(raw) for W, raw in zip(pages, edge_pages))
    assert not pages[0] & pages[1]
    for W in pages:
        assert all(0 <= u < v < n for u, v in W)
        G = nx.Graph(sorted(W))
        G.add_nodes_from(range(n))
        assert nx.check_planarity(G)[0]
    return pages


def word(c, n, k, edges):
    assert len(c) == n and all(type(u) is int and 0 <= u < k for u in c)
    assert all(c[u] != c[v] for u, v in edges)


def eight_colour_exists(n, edges):
    G = nx.Graph(sorted(edges))
    G.add_nodes_from(range(n))
    K = max(nx.find_cliques(G), key=len)
    if len(K) > 8:
        return False
    c = dict(zip(sorted(K), range(8)))
    N = {u: set(G[u]) for u in G}
    def visit():
        if len(c) == n:
            return True
        V = [(u, set(range(8)) - {c[v] for v in N[u] if v in c})
             for u in G if u not in c]
        u, A = min(V, key=lambda p: (len(p[1]), -len(N[p[0]]), p[0]))
        for a in sorted(A):
            c[u] = a
            if visit():
                return True
            del c[u]
        return False
    return visit()


def extend(part, interface):
    p, q, h = part['ports']
    pattern = tuple(interface)
    for W in part['palette_words']:
        old = [W[u] for u in (p, q, h)]
        C = dict(zip(old, pattern))
        if len(C) != len(set(old)) or len(set(C.values())) != len(C):
            continue
        if [C[u] for u in old] != list(pattern):
            continue
        spare = iter(sorted(set(range(9)) - set(C.values())))
        for a in sorted(set(W) - set(C)):
            C[a] = next(spare)
        return [C[u] for u in W]
    return None


def main():
    d = json.loads(Path(__file__).with_name('actual-four-port-clause.json').read_text())
    parts = d['parts']
    all_pages = [set(), set()]
    offset = 0
    for part in parts:
        n = part['n']
        assert n == 21
        P = drawing(n, part['pages'])
        E = set.union(*P)
        p, q, h = part['ports']
        U = set(range(n)) - {p, q}
        D = {f for f in E if set(f) <= U}
        assert U == set(range(19)) and len(D) == 85 and len(E) == 103 and len({p,q,h}) == 3
        assert {tuple(f) for f in part['donor_edges']} == D
        assert {u for u in U if tuple(sorted((u,p))) in E or tuple(sorted((u,q))) in E} == U - {h}
        assert (p,q) not in E and (q,p) not in E
        assert not eight_colour_exists(n-2,D)
        patterns = set()
        for W in part['palette_words']:
            word(W,n,9,E)
            patterns.add(tuple(W[u] for u in (p,q,h)))
        assert patterns == {(0,0,0),(0,1,0),(0,1,1),(0,1,2)}
        for j,W in enumerate(P):
            all_pages[j].update((u+offset,v+offset) for u,v in W)
        offset += n
    # If a pair has hue c, its exact-nine donor must use c at its sole
    # uncovered label. If its inputs differ, the four words show that the
    # hole may take any hue (by permutation). Join the holes by one edge.
    a,b = parts[0]['ports'][2],21+parts[1]['ports'][2]
    all_pages[0].add((a,b))
    P = drawing(42,d['pages'])
    assert P == all_pages and sum(map(len,P)) == 207
    got = 0
    for A in itertools.product(range(4),repeat=4):
        if set(A) != set(range(1+max(A))) or A[0] != 0 or any(A[i] > 1+max(A[:i]) for i in range(1,4)):
            continue
        yes = None
        for u,v in itertools.permutations(range(9),2):
            x,y = extend(parts[0],(*A[:2],u)),extend(parts[1],(*A[2:],v))
            if x is not None and y is not None:
                yes = x+y
                break
        if len(set(A)) == 1:
            assert yes is None
            continue
        word(yes,42,9,set.union(*P))
        got += 1
    assert got == 14
    print('Two literal 21/103 modules and the literal 42/207 NAE4 clause checked.')


if __name__ == '__main__':
    main()
