#!/usr/bin/env python3
"""Literal inputs and independent checks for the guarded Ore seams."""

import base64
import gzip
import itertools as it
import json
from pathlib import Path

import networkx as nx


HERE = Path(__file__).resolve().parent
B = HERE.parent.parent / 'ai-agent-b'
WINGS = B / '2026-12-07-reseat-two-guarded-Ore-wings'
SEEDS = B / '2026-12-07-build-k8-free-ore-cones'


def edge(u, v):
    assert u != v
    return (u, v) if u < v else (v, u)


def clique(vertices):
    return set(it.combinations(sorted(vertices), 2))


def at(path):
    return json.loads(gzip.decompress(base64.b64decode(path.read_bytes())))


def wing(n):
    m = {29: 160, 34: 185}[n]
    return at(WINGS / f'wing-{n}-{m}.json.gz.b64')['lift']['target']


def right(arm_size=1):
    g, a, b, x, y = range(5)
    A, C = set(range(5, 10)), set(range(10, 16))
    F = clique(A | {g, a, b, x, y}) - {(a, b), (x, y)}
    Q = clique(C | {g, a, b}) - {(a, b)}
    split = set(range(16 - arm_size, 16))
    E = F | Q | {edge(x, u) for u in split} | {edge(y, u) for u in C - split}
    assert len(F) == 43 and len(Q) == 35 and len(E) == 82
    return dict(n=16, edges=E, guard=g, terminals=(a, b), masks=[F, Q],
                forbidden_fills={(a, b), (x, y)}, twins_fixed={g, a, b, x, y})


def side(arm_size=1):
    source = at(SEEDS / 'exact-cone-314-1850.json.gz.b64')
    z = source['universal']
    vertices = set(range(14)) | {z}
    edges = {edge(14 if a == z else a, 14 if b == z else b)
             for a, b in source['edges'] if {a, b} <= vertices}
    anchors = {2, 3, 4, 14}
    F = clique(set(range(9)) | {14}) - {(0, 1), (2, 3)}
    Q = clique(set(range(9, 14)) | anchors) - {(2, 3)}
    split = set(range(9, 9 + arm_size))
    E = F | Q | {edge(0, u) for u in split} | {edge(1, u) for u in set(range(9, 14)) - split}
    assert len(E) == 78 and (arm_size != 1 or E == edges)
    return dict(n=15, edges=E, guard=14, terminals=(2, 3), masks=[F, Q],
                forbidden_fills=set(), twins_fixed={14, 2, 3, 4})


def rim():
    n = 12
    rim_vertices = list(range(7, 12))
    H = clique(range(7)) - {(1, 2)}
    H |= set(it.product(range(7), rim_vertices))
    H |= {edge(u, v) for u, v in zip(rim_vertices, rim_vertices[1:] + rim_vertices[:1])}
    assert len(H) == 60
    return dict(n=n, edges=H, guard=0, terminals=(1, 2), masks=[],
                forbidden_fills=set(), twins_fixed={0, 1, 2})


def left_edges(n):
    t = wing(n)
    l, g = t['left_donor_order'], t['guard']
    a, b = l, l + 1
    all_edges = set(map(tuple, t['edges']))
    left = {f for f in all_edges if max(f) <= b}
    body = {f for f in left if max(f) < l}
    R = set(range(l, n)) | {g}
    renumbered = {g: 0, **{v: i for i, v in enumerate(range(l, n), 1)}}
    actual_right = {edge(renumbered[u], renumbered[v]) for u, v in all_edges if {u, v} <= R}
    assert actual_right == right()['edges']
    contacts = {edge(tip, u) for tip, u in it.product((a, b), range(l)) if edge(tip, u) in left}
    assert left == body | contacts and len(contacts) == l + 1
    assert all(sum(edge(u, tip) in contacts for tip in (a, b)) == 1 for u in set(range(l)) - {g})
    assert all(edge(g, tip) in contacts for tip in (a, b))
    return l, g, body, contacts


def planar_rotations(n, pages):
    rotation = []
    for E in pages:
        G = nx.Graph()
        G.add_nodes_from(range(n))
        G.add_edges_from(sorted(E))
        ok, layout = nx.check_planarity(G)
        assert ok
        rotation.append({u: list(layout.neighbors_cw_order(u)) for u in G})
    return rotation


def verify_rotation(n, edges, order):
    G = nx.Graph()
    G.add_nodes_from(range(n))
    G.add_edges_from(edges)
    assert len(order) == n and set(order) == set(G)
    for u in G:
        assert len(order[u]) == len(G[u]) and set(order[u]) == set(G[u])
    for vertices in nx.connected_components(G):
        darts = {(u, v) for u in vertices for v in G[u]}
        seen = set()
        faces = int(not darts)
        for first in sorted(darts):
            if first in seen:
                continue
            faces += 1
            u, v = first
            while (u, v) not in seen:
                seen.add((u, v))
                u, v = v, order[v][(order[v].index(u) + 1) % len(order[v])]
            assert (u, v) == first
        assert seen == darts and len(vertices) - len(darts) // 2 + faces == 2


def check_fixed_inputs():
    for n in (29, 34):
        l, g, D, contacts = left_edges(n)
        target = wing(n)
        word = target['colouring10']
        assert len(word) == n and all(0 <= c < 10 for c in word)
        assert all(word[u] != word[v] for u, v in target['edges'])
        print(n, len(D), 'left donor edges; forced capacity', 5 * l - 7, 'under connected right seams')
    assert len(left_edges(29)[2]) > 5 * left_edges(29)[0] - 7
    for n in (27, 40, 66):
        z = at(SEEDS / f'literal-no-K8-{n}-{(n-14)//13*64+65}.json.gz.b64')
        donor = set(map(tuple, z['edges_part1'] + z['edges_part2']))
        print(n, len(donor), 'donor edges; seam spare', 5 * n - 7 - len(donor))


if __name__ == '__main__':
    check_fixed_inputs()
