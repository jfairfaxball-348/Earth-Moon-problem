"""Independently verify graph obstructions and all forced-edge assignments."""
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
import sys
import networkx as nx


def base(m, masks):
    pages = [nx.Graph(), nx.Graph()]
    for g in pages:
        g.add_nodes_from(range(5 + len(masks)))
    for i in range(5):
        pages[0 if (m >> i) & 1 else 1].add_edge(i, (i + 1) % 5)
    for j, mask in enumerate(masks, 5):
        for i in range(5):
            pages[0 if (mask >> i) & 1 else 1].add_edge(i, j)
    return pages


def planar_or_cert(g):
    ok, sub = nx.check_planarity(g, counterexample=True)
    if ok:
        sub.check_structure()
        return True
    # Independently validate the returned nonplanar subdivision.
    assert set(sub) <= set(g)
    assert all(g.has_edge(a,b) for a,b in sub.edges)
    h = sub.copy()
    h.remove_nodes_from(list(nx.isolates(h)))
    while True:
        v = next((v for v in h if h.degree(v) == 2), None)
        if v is None:
            break
        a,b = list(h[v])
        assert a != b and not h.has_edge(a,b)
        h.remove_node(v)
        h.add_edge(a,b)
    degrees = sorted(d for _,d in h.degree())
    assert degrees == [4]*5 or (degrees == [3]*6 and nx.is_bipartite(h))
    assert nx.is_connected(h)
    return False


def verify(row):
    tag, *data = row.split()
    m, *data = map(int,data)
    if tag == 'O':
        p, *masks = data
        assert not planar_or_cert(base(m,masks)[p])
        return (m,'O',1,0,0)
    assert tag == 'B' and len(data) == 9
    pages = base(m,data)
    assert all(planar_or_cert(g) for g in pages)
    supports = []
    for g in pages:
        supports.append([set().union(*(set(g[v]) for v in c))-set(range(5))
                         for c in nx.connected_components(g.subgraph(range(5)))])
    forced = [(a,b) for a,b in combinations(range(5,14),2)
              if all(any({a,b} <= s for s in layer) for layer in supports)]
    calls, failures = 0,0
    def visit(i):
        nonlocal calls, failures
        calls += 1
        if i == len(forced):
            raise AssertionError((m,data,'SURVIVING SPLIT'))
        a,b = forced[i]
        for g in pages:
            g.add_edge(a,b)
            if planar_or_cert(g):
                visit(i+1)
            else:
                failures += 1
            g.remove_edge(a,b)
    visit(0)
    return (m,'B',1,calls,failures)


if __name__ == '__main__':
    rows = open(sys.argv[1]).read().splitlines()
    totals = Counter()
    with ProcessPoolExecutor(max_workers=4) as pool:
        for m,tag,n,calls,fail in pool.map(verify, rows, chunksize=16):
            totals[m,tag] += n
            totals[m,'branches'] += calls
            totals[m,'nonplanar children'] += fail
    for m in (0,1,3,5):
        print(m, {k:totals[m,k] for k in ('O','B','branches','nonplanar children')})
