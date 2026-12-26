"""All ways to draw a K8 in two layers, one from each class of equivalent drawings.

    python3 drawings.py > drawings.txt          (half a minute, needs networkx)

A drawing of one layer is given by its regions.  A region is a tuple of closed boundary walks, one for every component on its
boundary, and a walk is the cyclic sequence of its vertices.  An isolated vertex gives a walk of length one.  Walks are
written in the smallest form over all rotations and both directions, so mirror images of single components are not
distinguished: no fact and no rule in README.md distinguishes them.

Two drawings are equivalent if renaming the vertices takes one to the other, with or without exchanging the layers.

Output: one line per class, with the number of regions and then, for each region, its layer, the number of its walks, and for
each walk its length and its vertices.
"""
import itertools
import sys
import warnings

import networkx as nx

warnings.filterwarnings("ignore", module="networkx")
Q = range(8)


def walk_form(w):
    m = len(w)
    return min(min(tuple(u[i:] + u[:i]) for i in range(m)) for u in (list(w), list(w)[::-1]))


def form(regions):
    return tuple(sorted(tuple(sorted(walk_form(w) for w in f)) for f in regions))


def open_at(w, i):
    """The walk from its i-th corner back to the same corner; an isolated vertex has only one corner."""
    w = list(w)
    return w if len(w) == 1 else w[i:] + w[:i] + [w[i]]


def add_edge(regions, u, v):
    """All drawings that arise by drawing a new edge uv in some region."""
    out = set()
    for k, f in enumerate(regions):
        rest = regions[:k] + regions[k + 1:]
        for a, b in itertools.product(range(len(f)), repeat=2):
            for i in [i for i, x in enumerate(f[a]) if x == u]:
                for j in [j for j, x in enumerate(f[b]) if x == v]:
                    others = [w for c, w in enumerate(f) if c not in (a, b)]
                    if a != b:          # the edge joins two components
                        s, t = open_at(f[a], i), open_at(f[b], j)
                        for t in (t, t[::-1]):
                            out.add(form(rest + (tuple(others) + (tuple(s + t),),)))
                    else:               # the edge cuts the region in two, and the other components lie on either side
                        w = open_at(f[a], i)[:-1]
                        d = (j - i) % len(w)
                        p, q = tuple(w[:d + 1]), tuple(w[d:] + w[:1])
                        for r in range(2 ** len(others)):
                            x = tuple(o for c, o in enumerate(others) if r >> c & 1)
                            y = tuple(o for c, o in enumerate(others) if not r >> c & 1)
                            out.add(form(rest + (x + (p,), y + (q,))))
    return out


def drawings(graph):
    """All plane drawings of a graph on the vertices 0..7."""
    order, seen = [], set()
    for v in Q:                         # first the edges of a spanning forest
        if v not in seen:
            seen |= {v} | set(nx.descendants(graph, v))
            order += list(nx.dfs_edges(graph, v))
    tree = {frozenset(e) for e in order}
    order += [e for e in graph.edges if frozenset(e) not in tree]
    states = {form((tuple((v,) for v in Q),))}
    for u, v in order:
        states = set().union(*(add_edge(s, u, v) for s in states))
    return sorted(states)


def splits():
    """The planar graphs with at least 14 edges on eight vertices whose complement is planar, up to isomorphism."""
    level = [nx.empty_graph(8)]
    result = []
    for m in range(1, 19):
        classes = {}
        for g in level:
            for e in nx.non_edges(g):
                h = g.copy()
                h.add_edge(*e)
                bucket = classes.setdefault(nx.weisfeiler_lehman_graph_hash(h, iterations=2), [])
                if not any(nx.is_isomorphic(h, x) for x in bucket) and nx.check_planarity(h)[0]:
                    bucket.append(h)
        level = [g for b in classes.values() for g in b]
        if m >= 14:
            result += [g for g in level if nx.check_planarity(nx.complement(g))[0]]
    return result


def classes(count):
    """One drawing from each class.  count: for the numbers of splits, drawings and classes"""
    even = []                           # the splits into 14 + 14 edges so far
    for g in splits():
        c = nx.complement(g)
        count["splits"] += 1
        first, second = drawings(g), drawings(c)
        count["drawings"] += len(first) * len(second)
        maps = [(m, False) for m in nx.isomorphism.GraphMatcher(g, g).isomorphisms_iter()]
        if g.number_of_edges() == 14:
            if any(nx.is_isomorphic(c, h) for h in even):
                continue                # an earlier split with exchanged layers
            even.append(g)
            maps += [(m, True) for m in nx.isomorphism.GraphMatcher(g, c).isomorphisms_iter()]
        seen = set()
        for d in itertools.product(first, second):
            if d in seen:
                continue
            count["classes"] += 1
            yield d
            for m, exchange in maps:    # these maps form a group, so this is the whole class
                image = tuple(form(tuple(tuple(m[v] for v in w) for w in f) for f in x) for x in d)
                seen.add(image[::-1] if exchange else image)


def line(d):
    out = [sum(map(len, d))]
    for layer in (0, 1):
        for f in d[layer]:
            out += [layer, len(f)]
            for w in f:
                out += [len(w), *w]
    return " ".join(map(str, out))


if __name__ == "__main__":
    count = dict(splits=0, drawings=0, classes=0)
    for d in classes(count):
        print(line(d))
    print(", ".join(f"{n} {k}" for k, n in count.items()), file=sys.stderr)
