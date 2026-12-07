#!/usr/bin/env python3
"""Exact induced Euler maximum for the literal shared-hinge constructions."""

import itertools as it
import json
import sys
from pathlib import Path

import numpy as np


def arrays(vertices, edges):
    adjacency = {v: set() for v in vertices}
    for u, v in edges:
        if u in adjacency and v in adjacency:
            adjacency[v].add(u)
            adjacency[u].add(v)
    sizes = np.array([0], dtype=np.int16)
    totals = np.array([0], dtype=np.int16)
    for i, v in enumerate(vertices):
        bits = sum(1 << j for j, u in enumerate(vertices[:i]) if u in adjacency[v])
        totals = np.concatenate((totals, totals + sizes[np.arange(1 << i) & bits]))
        sizes = np.concatenate((sizes, sizes + 1))
    index = np.arange(len(sizes))
    return sizes, totals, index


def induced_max(q):
    E = {tuple(f) for f in q['edges']}
    h, z = q['hinge'], q['z']
    first = q['leaves'][0]
    vertices = [v for v in first['mapping'] if v != h]
    interfaces = (h, z, first['contact'])
    sizes, totals, index = arrays(vertices, E)
    D = {f for f in E if max(f) < 21}
    for leaf in q['leaves']:
        order = leaf['mapping']
        assert set(E) & {tuple(sorted((u, v))) for u, v in it.combinations(order, 2)} == {
            tuple(sorted((order[u], order[v]))) for u, v in D}
        for port_index, port in enumerate((h, z, leaf['contact'])):
            old_neighbours = {k for k, v in enumerate(first['mapping']) if v != h and tuple(sorted((v, interfaces[port_index]))) in E}
            new_neighbours = {k for k, v in enumerate(order) if v != h and tuple(sorted((v, port))) in E}
            assert new_neighbours == old_neighbours
    masks = [sum(1 << i for i, v in enumerate(vertices) if tuple(sorted((v, p))) in E) for p in interfaces]
    scores = np.full((8, 4), -10000, dtype=np.int16)
    for condition in range(8):
        val = totals - 6 * sizes
        for j, bits in enumerate(masks):
            if condition >> j & 1:
                val = val + sizes[index & bits]
        for s in range(4):
            scores[condition, s] = val[np.minimum(sizes, 3) == s].max()
    best_all = scores.max(axis=1)

    C, W, indices = arrays(list(range(22)), E)
    base = W - 6 * C
    has_hz = ((indices >> h) & 1) | (((indices >> z) & 1) << 1)
    full = base.copy()
    for leaf in q['leaves']:
        selected = has_hz | (((indices >> leaf['contact']) & 1) << 2)
        full += best_all[selected]
    best = int(full[C >= 3].max())
    for idx in np.flatnonzero(C < 3):
        states = [-10000] * 4
        states[int(C[idx])] = int(base[idx])
        for leaf in q['leaves']:
            cond = int(has_hz[idx]) | (((int(idx) >> leaf['contact']) & 1) << 2)
            next_states = [-10000] * 4
            for a, b in it.product(range(4), repeat=2):
                size = min(3, a + b)
                next_states[size] = max(next_states[size], states[a] + int(scores[cond, b]))
            states = next_states
        best = max(best, states[3])
    return best


if __name__ == '__main__':
    for path in sys.argv[1:]:
        q = json.loads(Path(path).read_text())
        print(Path(path).name, induced_max(q))
