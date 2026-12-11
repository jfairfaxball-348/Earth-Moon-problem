"""Flip-annealing search for a planar split, used as positive evidence only.

The moves, objective and temperature schedule are those of tools/s025_cover_anneal.py
(S025), which is left unchanged. This module adds a faster start: each seed layer is
triangulated face by face instead of testing every vertex pair for planarity.

State: two labelled sphere triangulations T0, T1 on the same vertices. Objective: the
number of graph edges in neither. At zero, E1 = E(G) n E(T0) and E2 = E(G) - E1 are
planar. The caller re-checks any split independently; a positive objective at the end
of the budget is never evidence of nonbiplanarity.
"""

from itertools import combinations
import math
import random
import time

import networkx as nx

if __package__:
    from .s025_cover_anneal import Layer
else:
    from s025_cover_anneal import Layer


def _edge(u, v):
    return (u, v) if u < v else (v, u)


def _faces(graph):
    planar, embedding = nx.check_planarity(graph)
    if not planar:
        raise RuntimeError("triangulation lost planarity")
    faces, seen = set(), set()
    for u, v in embedding.edges():
        if (u, v) not in seen:
            face = embedding.traverse_face(u, v, mark_half_edges=seen)
            faces.add(tuple(sorted(face)))
    return faces, embedding


def triangulate(n, edges, preferred, rng):
    """Faces of a sphere triangulation on range(n) that contains a planar edge set.

    A chord between two distinct, nonadjacent vertices of one face can be drawn inside
    that face, so each pass adds one chord per nontriangular face and stays planar.
    Chords that are wanted graph edges are preferred.
    """
    graph = nx.Graph()
    graph.add_nodes_from(range(n))
    graph.add_edges_from(edges)
    roots = sorted(min(part) for part in nx.connected_components(graph))
    graph.add_edges_from(zip(roots, roots[1:]))  # joining components keeps planarity
    while graph.number_of_edges() < 3 * n - 6:
        planar, embedding = nx.check_planarity(graph)
        if not planar:
            raise RuntimeError("triangulation lost planarity")
        seen, added = set(), 0
        for u, v in list(embedding.edges()):
            if (u, v) in seen:
                continue
            face = embedding.traverse_face(u, v, mark_half_edges=seen)
            pairs = [(a, b) for i, a in enumerate(face) for b in face[i + 2:]
                     if a != b and not graph.has_edge(a, b)]
            if pairs:
                wanted = [pair for pair in pairs if _edge(*pair) in preferred]
                graph.add_edge(*rng.choice(wanted or pairs))
                added += 1
        if not added:
            raise RuntimeError("could not extend a planar layer")
    faces, _ = _faces(graph)
    if len(faces) != 2 * n - 4 or any(len(face) != 3 for face in faces):
        raise RuntimeError("expected a sphere triangulation")
    return faces


def anneal_cover(n, edges, start, seconds, seed, t0=1.2, t1=0.08, restart=None):
    """Search for two triangulations covering `edges`, starting from planar `start` layers."""
    rng = random.Random(seed)
    wanted = set(edges)
    began = time.monotonic()
    layers = [Layer(triangulate(n, part, wanted - set(part), rng)) for part in start]
    cover = {e: sum(e in layer.ef for layer in layers) for e in wanted}
    score = sum(1 for e in wanted if cover[e] == 0)
    best = (score, [sorted(layer.faces) for layer in layers])
    clock = time.monotonic()
    moves = 0
    thresholds = None
    while score > 0:
        if moves % 4096 == 0:
            elapsed = time.monotonic() - clock
            if elapsed > seconds:
                break
            fraction = (elapsed % restart) / restart if restart else elapsed / seconds
            temperature = t0 * (t1 / t0) ** fraction
            thresholds = [math.exp(-1 / temperature), math.exp(-2 / temperature)]
        moves += 1
        layer = layers[rng.getrandbits(1)]
        e = layer.elist[rng.randrange(len(layer.elist))]
        candidate = layer.flip(e)
        if candidate is None:
            continue
        cd, old, new = candidate
        delta = (e in wanted and cover[e] == 1) - (cd in wanted and cover[cd] == 0)
        if delta <= 0 or rng.random() < thresholds[delta - 1]:
            layer.apply(e, cd, old, new)
            if e in wanted:
                cover[e] -= 1
            if cd in wanted:
                cover[cd] += 1
            score += delta
            if score < best[0]:
                best = (score, [sorted(layer.faces) for layer in layers])
    split = None
    if best[0] == 0:
        covered = {pair for face in best[1][0] for pair in combinations(face, 2)}
        split = ([e for e in edges if e in covered], [e for e in edges if e not in covered])
    return {"seed": seed, "moves": moves, "seconds": round(time.monotonic() - began, 2),
            "best_uncovered": best[0], "split": split}
