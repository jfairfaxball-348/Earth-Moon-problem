#!/usr/bin/env python3
"""Replay the two-selector grid and route it with a guard-isolated selector."""

import base64
import gzip
import itertools as it
import json
import re
from pathlib import Path

from construct import edge, proper_word
from search_capsule import extract_page
from seat_ring import planar


HERE = Path(__file__).resolve().parent
AGENT_A_LOG = HERE.parent.parent / 'AI_AGENT_A_SEARCH_LOG.md'
ORIGINAL = (HERE.parent.parent / 'ai-agent-b' / '2026-12-07-private-leaf-cone-reduction' /
            'actual-shared-hinge-42-238.json')


def inputs():
    source = json.loads(ORIGINAL.read_text())['target']
    old = [set(map(tuple, p)) for p in source['central_pages']]
    log = AGENT_A_LOG.read_text().split('10:16 UTC | AI Agent A: two independent', 1)[1]
    packet = re.findall(r'```text\n([A-Za-z0-9+/=]+)\n```', log)[0]
    data = json.loads(gzip.decompress(base64.b64decode(packet)))
    (remove, add), donor, h, (b, c), second, leftarm, rows, cols, receipts, _, ten = data
    A, B = set(map(tuple, remove)), set(map(tuple, add))
    assert A <= old[0] and B <= old[1]
    moved = [old[0] - A | B, old[1] - B | A]
    # In local root coordinates, old guard 1 moves to 0 and old label 0 to 1.
    M = {0: 1, 1: 0}
    centres = [[{edge(M.get(a, a), M.get(b, b)) for a, b in p} for p in X] for X in (old, moved)]
    pages = [set(map(tuple, p)) for p in donor]
    first = set(range(11))
    structure = dict(h=h, deleted=[edge(h, b), edge(h, c)], bridge=edge(b, c),
                     lobes=[sorted(first), sorted(second)], donor=sorted({f for f in set.union(*pages) if 21 not in f}))
    return centres, pages, rows, [v - 11 for v in cols], leftarm, receipts, structure, list(map(int, ten))


def cell(base, receipt, leftarm):
    drop = set(map(tuple, receipt['dropped']))
    assert all(21 in f for f in drop) and drop <= set.union(*base)
    local = [p - drop for p in base]
    left = set(leftarm)
    right = set(receipt['native_right']) | {v for start, end, _ in receipt['fans'] for v in start + end}
    covered = {u for p in local for u, v in p if v == 21}
    assert len(left) + len(right) + len(covered) == 21 and left | right | covered == set(range(21))
    return local, sorted(left), sorted(right)


def translate(pages, z, offset, local_z):
    def label(v):
        return z if v == local_z else offset + v - (local_z == 0)
    return [{edge(label(u), label(v)) for u, v in p} for p in pages]


def original():
    centres, base, rows, cols, leftarm, receipts, structure, ten = inputs()
    A, B = [translate(p, 0, 1 + 11 * i, 0) for i, p in enumerate(centres)]
    E = set.union(*A, *B)
    for i, (a, b) in enumerate(it.product(rows, cols)):
        local, left, right = cell(base, receipts[i], leftarm)
        start = 23 + 21 * i
        E.update(set.union(*translate(local, 0, start, 21)))
        E.update(edge(a, start + u) for u in left)
        E.update(edge(b + 11, start + v) for v in right)
    assert len(E) == 1196 and all(ten[a] != ten[b] for a, b in E)
    return centres, structure, E


def compact_original():
    centres, base, _, _, leftarm, receipts, _, _ = inputs()
    second = [set(p) for p in centres[1]]
    second[1].add((0, 7))
    assert len(set.union(*second)) == 59
    assert list(map(len, second)) == [29, 30] and all(planar(p) for p in second)
    first, other = [translate(second, 0, off, 0) for off in (1, 12)]
    E = set.union(*first, *other)
    for i, (a, b) in enumerate(it.product((9, 10), (20, 21))):
        local, left, right = cell(base, receipts[0], leftarm)
        start = 23 + 21 * i
        E.update(set.union(*translate(local, 0, start, 21)))
        E.update(edge(a, start + u) for u in left)
        E.update(edge(b, start + v) for v in right)
    log = AGENT_A_LOG.read_text().split('10:18 follow-up: shrink both residual menus', 1)[1]
    packet = re.findall(r'```text\n([A-Za-z0-9+/=]+)\n```', log)[0]
    ten = list(map(int, json.loads(gzip.decompress(base64.b64decode(packet)))[2]))
    assert len(ten) == 107 and len(E) == 598 and all(ten[a] != ten[b] for a, b in E)
    return E


def variant():
    centres, base, _, cols, leftarm, receipts, structure, _ = inputs()
    q = json.loads((HERE / 'shared-hinge-282-1654.json').read_text())
    patch = q['central_pages']
    rows, z = patch['residuals'], patch['z']
    right_cols = [21 + v for v in cols]
    P0 = [set(map(tuple, p)) for p in patch['pages']]
    P1 = translate(centres[1], z, 22, 0)
    pages = [p | q for p, q in zip(P0, P1)]
    grafts = [[], []]
    cells = []
    for i, (x, y) in enumerate(it.product(rows, right_cols)):
        local, left, right = cell(base, receipts[i % len(cols)], leftarm)
        start = 33 + 21 * i
        cell_pages = translate(local[::-1], z, start, 21)
        pages = [p | q for p, q in zip(pages, cell_pages)]
        routes = [[edge(x, start + a) for a in left], [edge(y, start + b) for b in right]]
        for side in (0, 1):
            grafts[side] += routes[side]
        cells.append(dict(start=start, row=x, column=y, left=left, right=right))
    assert all(planar(p) for p in pages)
    edges = set.union(*pages, *map(set, grafts))
    base_sizes = list(map(len, pages))
    routed = []
    for arm in grafts:
        n = 0
        for f in arm:
            for sheet in (1, 0):
                if planar(pages[sheet] | {f}):
                    pages[sheet].add(f)
                    n += 1
                    break
        routed.append(n)
    n = 33 + 21 * len(cells)
    drawing = set.union(*pages)
    ten = proper_word(n, sorted(edges), 10)
    assert ten is not None
    baseline = int(sum(base_sizes))
    assert baseline + sum(routed) == len(drawing)
    data = dict(n=n, z=z, rows=rows, columns=right_cols, cells=cells, leaf_structure=structure,
                edges=sorted(edges), colouring10=ten,
                pages=[sorted(p) for p in pages], unplaced=sorted(edges - drawing),
                colouring9=proper_word(n, sorted(drawing), 9),
                rotations=[extract_page(range(n), p) for p in pages],
                donor_and_guard_pages=base_sizes, seated_by_arm=routed)
    runtime = HERE / f'crossbar-{n}-{len(edges)}.json'
    runtime.write_text(json.dumps(data, separators=(',', ':')) + '\n')
    print(runtime.name, base_sizes, routed, list(map(len, pages)), len(edges - drawing))


if __name__ == '__main__':
    original()
    compact_original()
    variant()
