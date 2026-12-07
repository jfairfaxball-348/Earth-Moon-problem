#!/usr/bin/env python3
"""Build exact-ten residual graphs with either real overlap or block choices."""

import itertools as it
import json
from pathlib import Path

from pysat.solvers import Solver


HERE = Path(__file__).resolve().parent
DONORS = HERE.parent / '2026-12-07-sparse-donor-residual-transversals' / 'donors.json'


def edge(u, v):
    return tuple(sorted((u, v)))


def proper_word(n, edges, k):
    def literal(v, c):
        return k * v + c + 1

    clauses = [[literal(v, c) for c in range(k)] for v in range(n)]
    clauses.extend([-literal(u, c), -literal(v, c)] for u, v in edges for c in range(k))
    with Solver(name='cadical195', bootstrap_with=clauses) as solver:
        if not solver.solve():
            return None
        word = [None] * n
        for lit in solver.get_model():
            if lit > 0:
                v, c = divmod(lit - 1, k)
                word[v] = c
    assert all(word[u] != word[v] for u, v in edges)
    return word


def ring():
    # The two circuits start and end on opposite rows at donor zero.
    # On the five-cycle the groups facing the previous donor have sizes
    # 1,2,3,4, keeping every inter-donor block below ten edges.
    circuits = [[0, 1, 2], [0, 3, 4, 5, 6]]
    start_rows = [0, 1]
    row0_sizes = [1, 4, 4, 4, 2, 2, 4]
    n, z = 78, 77
    clique = list(range(6))
    rim = list(range(6, 11))
    root_edges = set(it.combinations(clique, 2)) | set(it.product(clique, rim))
    root_edges |= {edge(rim[i], rim[(i + 1) % 5]) for i in range(5)}
    bags = []
    edges = set()
    cross = []
    word = [None] * n
    word[z] = 9
    module_colour = [0, 1, 2, 1, 2, 1, 2]
    for i, t in enumerate(row0_sizes):
        offset = 11 * i
        labels = [offset + v for v in rim]
        bags.append([labels[:t], labels[t:]])
        edges.update((offset + a, offset + b) for a, b in root_edges)
        edges.update((offset + v, z) for v in clique)
        colours = list(range(3 * module_colour[i], 3 * (module_colour[i] + 1)))
        others = sorted(set(range(9)) - set(colours))
        word[offset:offset + 11] = others + [colours[j] for j in (0, 1, 0, 1, 2)]
    for cycle, left in zip(circuits, start_rows):
        for index, x in enumerate(cycle):
            y = cycle[(index + 1) % len(cycle)]
            row = (left + index) % 2
            links = sorted(edge(a, b) for a, b in it.product(bags[x][row], bags[y][row]))
            cross.append({'donors': [x, y], 'row': row, 'edges': links})
            edges.update(links)
    assert all(word[u] != word[v] for u, v in edges)
    return dict(n=n, z=z, bags=bags, circuits=circuits, start_rows=start_rows,
                cross=cross, edges=sorted(edges), colouring10=word)


def shared_hinge():
    donor = json.loads(DONORS.read_text())['21']
    h, z = 10, 21
    base = list(map(tuple, donor['edges_part1'] + donor['edges_part2']))
    central_residuals = [1, 2, 3, 4, 13, 14, 15, 19]
    leaf_residuals = [0, 4, 5, 6, 11, 12, 14, 15]
    leaves = []
    edges = set(base) | {edge(z, v) for v in range(21) if v not in central_residuals}
    labels = 22
    for terminal in central_residuals:
        mapping = list(range(labels, labels + 20))
        mapping.insert(h, h)
        labels += 20
        leaves.append({'contact': terminal, 'mapping': mapping})
        edges.update(edge(mapping[a], mapping[b]) for a, b in base)
        edges.update(edge(z, mapping[a]) for a in range(21) if a not in leaf_residuals)
        edges.update(edge(terminal, mapping[a]) for a in leaf_residuals)
    word = proper_word(labels, sorted(edges), 10)
    assert word is not None
    return dict(n=labels, z=z, hinge=h, central_residuals=central_residuals,
                leaf_residuals=leaf_residuals, leaves=leaves,
                edges=sorted(edges), colouring10=word)


if __name__ == '__main__':
    for title, builder in (('block-ring', ring), ('shared-hinge', shared_hinge)):
        graph = builder()
        result = HERE / f'{title}-{graph["n"]}-{len(graph["edges"])}.json'
        result.write_text(json.dumps(graph, separators=(',', ':')) + '\n')
        print(result.name)
