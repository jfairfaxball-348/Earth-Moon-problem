#!/usr/bin/env python3
"""Open a face of the literal two-anchor seven-Ore donor for the missing star."""

import argparse
from collections import deque
from functools import lru_cache
import json
from pathlib import Path

import networkx as nx

from panels import edge, planar_rotations, right
from repair import plan


def search(source, budget, goal):
    original = right(source['arm_size'])['edges']
    E = sorted(f for f in original if 1 not in f)
    assert set(E) == {tuple(f) for p in source['pages'] for f in p}
    index = {f: i for i, f in enumerate(E)}
    all_bits = (1 << len(E)) - 1
    active = sum(1 << index[tuple(f)] for f in source['pages'][0])

    def unpack(mask):
        return {f for i, f in enumerate(E) if mask >> i & 1}

    @lru_cache(maxsize=400000)
    def planar_mask(mask):
        return plan(unpack(mask))

    def faces(mask):
        edges = unpack(mask)
        H = nx.Graph(sorted(edges))
        ok, embedding = nx.check_planarity(H)
        assert ok
        seen = set()
        outlines = []
        for a, b in sorted(embedding.edges):
            if (a, b) in seen:
                continue
            outline = set(embedding.traverse_face(a, b, seen))
            if 0 in outline and len(outline) > 2:
                assert plan(edges | {edge(1, v) for v in outline})
                outlines.append(tuple(sorted(outline)))
        return outlines

    queue = deque([(active, 0)])
    seen = {active}
    best = None
    count = 0
    while queue and count < budget:
        mask, distance = queue.popleft()
        count += 1
        for j, p in enumerate((mask, all_bits ^ mask)):
            for F in faces(p):
                if {3, 4} <= set(F) or set(range(10, 16)) | {0, 2} <= set(F):
                    continue  # these star sets already restore a forbidden clique
                quality = len(F), int(2 in F), -distance
                if best is None or quality > best[0]:
                    best = quality, mask, j, F
                    print('guard face', F, 'chart distance', distance, 'states', count, flush=True)
        if best[0][0] >= goal:
            break
        for i in range(len(E)):
            after = mask ^ (1 << i)
            if after not in seen:
                seen.add(after)
                if planar_mask(after) and planar_mask(all_bits ^ after):
                    queue.append((after, distance + 1))
    (quality, _, steps), mask, j, F = best
    pages = [unpack(mask), unpack(all_bits ^ mask)]
    pages[j] |= {edge(1, v) for v in F}
    assert all(plan(p) for p in pages) and not (pages[0] & pages[1])
    assert all(1 not in f for f in pages[1 - j])
    return dict(n=16, arm_size=source['arm_size'], pages=[sorted(p) for p in pages],
                rotations=planar_rotations(16, pages), added_star=list(F), active_page=j,
                explored=count, transfer_distance=-steps, exhausted=not queue)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--budget', type=int, default=10000)
    p.add_argument('--goal', type=int, default=8)
    a = p.parse_args()
    q = search(json.loads(a.source.read_text()), a.budget, a.goal)
    a.output.write_text(json.dumps(q, separators=(',', ':')) + '\n')
