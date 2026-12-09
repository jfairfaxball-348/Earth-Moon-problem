"""Recheck the finite K7 geometry, with explicit Kuratowski subdivisions."""
import itertools
import networkx as nx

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


def verify():
    sites = range(7)
    E = set(itertools.combinations(sites, 2))
    cycle = {(u, u+1) for u in range(6)} | {(0, 6)}
    assert subdivision_check(E - cycle)
    D = sorted(E - cycle)
    checked = 0
    for chords in itertools.combinations(D, 4):
        if any(a < c < b < d or c < a < d < b
               for (a, b), (c, d) in itertools.combinations(chords, 2)):
            continue
        checked += 1
        other_page_with_apex = (E - cycle - set(chords)) | {(u, 7) for u in sites}
        assert subdivision_check(other_page_with_apex)
    assert checked == 42
    print("Verified K7 minus C7 and all 42 complement-apex subdivisions.")


if __name__ == "__main__":
    verify()
