"""Kuratowski subgraphs and cheap merge cuts, from the native library when it has been built.

Build it with tools/native/build.bat, or as the header of tools/native/earth_moon_planar.cpp says.
Without it the search uses NetworkX and plain Python, which give the same kind of cuts but far more
slowly. These are search aids: `earth_moon_certificate.validate_obstruction` checks every cut again.
"""

import ctypes
from pathlib import Path


def _load():
    for name in ("earth_moon_planar.dll", "earth_moon_planar.so"):
        path = Path(__file__).resolve().parent / "native" / name
        if path.is_file():
            try:
                library = ctypes.CDLL(str(path))
                library.kuratowski_sets.argtypes = [
                    ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_int32), ctypes.c_int, ctypes.c_int,
                    ctypes.c_uint32, ctypes.POINTER(ctypes.c_int32), ctypes.c_int]
                library.merge_roots.argtypes = [
                    ctypes.c_int, *[ctypes.POINTER(ctypes.c_int32)] * 3, ctypes.c_int,
                    ctypes.POINTER(ctypes.c_int32), ctypes.c_int32, ctypes.POINTER(ctypes.c_int32)]
                return library
            except (OSError, AttributeError):
                pass
    return None


LIBRARY = _load()


def kuratowski(n, edges, tries=1, want=1, seed=1):
    """Minimal nonplanar edge sets of a graph, shortest first. An empty list means it is planar."""
    edges = list(edges)
    if LIBRARY is None:
        import networkx as nx

        graph = nx.empty_graph(n)
        graph.add_edges_from(edges)
        planar, witness = nx.check_planarity(graph, counterexample=True)
        return [] if planar else [sorted(tuple(sorted(e)) for e in witness.edges)]
    ends = (ctypes.c_int32 * (2 * len(edges)))(*(v for e in edges for v in e))
    room = want * (len(edges) + 1)
    out = (ctypes.c_int32 * room)()
    count = LIBRARY.kuratowski_sets(n, len(edges), ends, tries, want, seed, out, room)
    sets, at = [], 0
    for _ in range(count):
        size = out[at]
        sets.append([edges[i] for i in out[at + 1:at + 1 + size]])
        at += size + 1
    return sets


def merge_roots(one, two, near, zones, far):
    """The far root and one near root per zone with the least total distance, or None.

    `one` and `two` list each vertex's distances to the eight clique vertices in the two
    layers, `near` its clique neighbours in the graph, and `zones` sets of clique positions.
    """
    count = len(one)
    if LIBRARY is not None:
        ints = lambda values: (ctypes.c_int32 * len(values))(*values)  # noqa: E731
        zone = [next(z for z, spots in enumerate(zones) if i in spots) for i in range(8)]
        roots = ints([0] * (len(zones) + 1))
        best = LIBRARY.merge_roots(count, ints([d for row in one for d in row]), ints([d for row in two for d in row]),
                                   ints([sum(1 << i for i in row) for row in near]), len(zones), ints(zone), far, roots)
        return (roots[0], list(roots)[1:]) if best < far else None
    best = None
    for v in range(count):
        total, chosen = 0, []
        for spots in zones:
            costs = [sum(min(one[u][i], two[v][i]) for i in spots if u != v or i not in near[u])
                     for u in range(count)]
            chosen.append(costs.index(min(costs)))
            total += min(costs)
        if total < far and (best is None or total < best[0]):
            best = (total, v, chosen)
    return best and best[1:]
