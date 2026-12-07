#!/usr/bin/env python3
"""Build a masked centre whose residuals avoid a two-page path off the hinge."""

import base64
import gzip
import itertools as it
import json
import re
from pathlib import Path

import networkx as nx

from construct import edge, proper_word


HERE = Path(__file__).resolve().parent
AGENT_A_LOG = HERE.parent.parent / 'AI_AGENT_A_SEARCH_LOG.md'


def agent_a_packets():
    section = AGENT_A_LOG.read_text().split('09:40 UTC | AI Agent A: draw the guarded Hajós bridge', 1)[1]
    data = re.findall(r'```text\n([A-Za-z0-9+/=]+)\n```', section)[:2]
    assert len(data) == 2
    return [json.loads(gzip.decompress(base64.b64decode(v))) for v in data]


def menus(E, h):
    graph = nx.Graph(sorted(E))
    graph.add_nodes_from(range(21))
    pieces = []
    for component in nx.connected_components(graph.subgraph(set(graph) - {h})):
        G = graph.subgraph(component | {h})
        planar, rotation = nx.check_planarity(G)
        assert planar
        opts = set()
        if not rotation.edges:
            opts.add(frozenset(component))
        walked = set()
        for u, v in rotation.edges:
            if (u, v) in walked:
                continue
            face = rotation.traverse_face(u, v, walked)
            if h in face or not G.degree(h):
                opts.add(frozenset(set(face) - {h}))
        pieces.append([(v, component) for v in sorted(opts, key=lambda x: sorted(x)) if v] + [(set(), set())])
    return [(set.union(set(), *(v for v, _ in chosen)), set.union(set(), *(R for _, R in chosen)))
            for chosen in it.product(*pieces)]


def centre():
    h, z = 10, 21
    root = agent_a_packets()[1]['root']
    source = [{tuple(e) for e in p if z not in e} for p in root['pages']]
    choices = [menus(p, h) for p in source]
    # Overlapping proposed guards are assigned to page 0. A new planarity
    # check validates the literal placement, not just the local menus.
    best = None
    for (A, seen_a), (B, seen_b) in it.product(*choices):
        if not seen_a & seen_b <= A | B:
            continue
        if best is not None and len(A | B) <= best[0]:
            continue
        pages = [source[0] | {edge(v, z) for v in A | {h}},
                 source[1] | {edge(v, z) for v in B - A}]
        if all(nx.check_planarity(nx.Graph(sorted(p)))[0] for p in pages):
            best = len(A | B), A | B | {h}, pages
    _, mask, pages = best
    residuals = sorted(set(range(21)) - mask)
    E = set.union(*pages)
    nine = proper_word(22, sorted(E), 9)
    assert nine is not None
    coordinates = []
    for page in pages:
        graph = nx.Graph()
        graph.add_nodes_from(range(22))
        graph.add_edges_from(sorted(page))
        planar, rotation = nx.check_planarity(graph)
        assert planar
        position = nx.combinatorial_embedding_to_pos(rotation)
        coordinates.append([list(position[v]) for v in range(22)])
    return dict(n=22, z=z, hinge=h, residuals=residuals, pages=[sorted(p) for p in pages],
                colouring9=nine, coordinates=coordinates, face_menu_sizes=list(map(len, choices)))


def extended(q):
    z, h = q['z'], q['hinge']
    D = {f for f in set.union(*(set(map(tuple, p)) for p in q['pages'])) if z not in f}
    root = sorted(q['residuals'])
    leaf = root.copy()
    if any(h in part for part in (root, leaf)):
        raise ValueError('The common hinge must be guarded')
    E = D | {edge(v, z) for v in range(21) if v not in root}
    leaves = []
    next_label = 22
    for contact in root:
        mapping = list(range(next_label, next_label + 20))
        mapping.insert(h, h)
        next_label += 20
        leaves.append(dict(contact=contact, mapping=mapping))
        E.update(edge(mapping[u], mapping[v]) for u, v in D)
        E.update(edge(mapping[i], z) for i in range(21) if i not in leaf)
        E.update(edge(mapping[i], contact) for i in leaf)
    ten = proper_word(next_label, sorted(E), 10)
    assert ten is not None
    return dict(n=next_label, z=z, hinge=h, central_residuals=root, leaf_residuals=leaf,
                leaves=leaves, edges=sorted(E), colouring10=ten, central_pages=q)


if __name__ == '__main__':
    patch = centre()
    q = extended(patch)
    name = HERE / f'shared-hinge-{q["n"]}-{len(q["edges"])}.json'
    name.write_text(json.dumps(q, separators=(',', ':')) + '\n')
    print(name.name, list(map(len, patch['pages'])), patch['residuals'], patch['face_menu_sizes'])
