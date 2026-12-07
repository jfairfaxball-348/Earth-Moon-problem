#!/usr/bin/env python3
"""Try two planar pages for the block-ring kernel or any labelled target."""

import argparse
import itertools as it
import json
import random
import time
from pathlib import Path

import networkx as nx
import planarity
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver

from search_capsule import edge, extract_page, small_obstructions


def lex_order(x, y, clauses, pool):
    previous = []
    for a, b in zip(x, y):
        if a == b:
            continue
        clauses.append(previous + [-a, b])
        current = pool.id()
        clauses.extend([previous + [a, b, current], previous + [-a, -b, current]])
        previous = [-current]


def search(args):
    target = json.loads(args.graph.read_text())
    apex = target['z']
    edges = sorted(map(tuple, target['edges']), key=lambda e: (apex not in e, e))
    vertices = set(range(target['n']))
    blocks = []
    links = []
    if 'circuits' in target:
        blocks = [set(range(11 * i, 11 * (i + 1))) | {apex} for i in range(len(target['bags']))]
        if args.kernel >= 0:
            if args.kernel < len(blocks):
                vertices = blocks[args.kernel]
            else:
                link = target['cross'][args.kernel - len(blocks)]
                vertices = set.union(*(blocks[j] for j in link['donors']))
            edges = [e for e in edges if set(e) <= vertices]
            blocks = [block for block in blocks if block <= vertices]
        if args.kernel < 0:
            links = [list(map(tuple, row['edges'])) for row in target['cross']]
    elif 'hinge' in target:
        blocks = [set(range(22))] + [set(leaf['mapping']) | {apex, leaf['contact']}
                                      for leaf in target['leaves']]
        if args.kernel >= 0:
            vertices = blocks[args.kernel]
            edges = [e for e in edges if set(e) <= vertices]
            blocks = [vertices]
    if not blocks:
        blocks = [vertices]

    graph = nx.Graph()
    graph.add_nodes_from(vertices)
    graph.add_edges_from(edges)
    pool = IDPool(start_from=len(edges) + 1)
    var = {e: i for i, e in enumerate(edges, 1)}
    start = time.monotonic()
    clauses = []
    spokes = sorted(var[e] for e in edges if apex in e)
    clauses.append([spokes[0]])
    if args.apex_page:
        clauses.extend([v] for v in spokes)

    swaps = []
    classes = {}
    # True twins provide automorphisms even after all block links are added.
    for v in sorted(vertices - {apex}):
        classes.setdefault(frozenset({v} | set(graph[v])), []).append(v)
    for twins in classes.values():
        for a, b in zip(twins, twins[1:]):
            perm = {a: b, b: a}
            after = [var[edge(perm.get(u, u), perm.get(v, v))] for u, v in edges]
            base = list(var.values())
            # The lexicographic maximum over both page swapping and vertex
            # permutations has its first variable (a spoke) true.
            lex_order(after, base, clauses, pool)
            swaps.append([a, b])

    if args.hide_residuals:
        if args.kernel != 0 or 'hinge' not in target:
            raise ValueError('--hide-residuals is for the shared-hinge central kernel')
        h = target['hinge']
        sides = [{v: pool.id() for v in vertices - {h}} for _ in (0, 1)]
        for j, direction in enumerate((1, -1)):
            side = sides[j]
            clauses.append([-side[apex]])
            for (u, v), i in var.items():
                if h not in (u, v):
                    clauses.extend([[-direction * i, -side[u], side[v]],
                                    [-direction * i, side[u], -side[v]]])
        clauses.extend([sides[0][v], sides[1][v]] for v in target['central_residuals'])

    def density(scope):
        literals = [var[e] for e in edges if set(e) <= scope]
        limit = 3 * len(scope) - 6
        if 2 * limit < len(literals):
            clauses.append([])
        elif len(literals) > limit:
            for direction in (1, -1):
                clauses.extend(CardEnc.atmost([i * direction for i in literals], bound=limit,
                                               vpool=pool, encoding=EncType.seqcounter).clauses)

    if len(vertices) > 2:
        density(vertices)
    for scope in blocks:
        if scope != vertices:
            density(scope)
    if args.hide_residuals:
        for lobe in (set(range(11)), set(range(10, 21))):
            density(lobe | {apex})
            density((lobe - {h}) | {apex})
    for group in links:
        ends = set(it.chain.from_iterable(group))
        scope = set.union(*(block for block in blocks if (block - {apex}) & ends))
        density(scope)

    seeds = 0
    for scope in blocks:
        for obstruction in small_obstructions(e for e in edges if set(e) <= scope):
            cut = [var[e] for e in obstruction]
            clauses.extend([cut, [-i for i in cut]])
            seeds += 1

    rng = random.Random(args.seed)
    result = dict(graph=args.graph.name, kernel=args.kernel, apex_page=args.apex_page,
                  hide_residuals=args.hide_residuals,
                  n=len(vertices), m=len(edges), seed=args.seed, base_clauses=len(clauses),
                  seed_obstructions=seeds, twin_swaps=swaps, solver=args.solver)
    iterations, cuts = 0, 0
    smallest = len(edges) + 1
    with Solver(name=args.solver, bootstrap_with=clauses) as solver:
        solver.set_phases([i if rng.randrange(2) else -i for i in var.values()])
        status = 'CAPPED'
        while iterations < args.models and time.monotonic() - start < args.seconds:
            solver.conf_budget(args.conflicts)
            answer = solver.solve_limited()
            if answer is None:
                continue
            if not answer:
                status = 'UNSAT_UNCHECKED'
                break
            iterations += 1
            model = set(solver.get_model())
            pages = [[e for e, i in var.items() if j * i in model] for j in (1, -1)]
            working = [set(page) for page in pages]
            removed = [set(), set()]
            for s, direction in enumerate((1, -1)):
                for _ in range(args.cuts):
                    g = planarity.PGraph(sorted(working[s]))
                    if g.is_planar():
                        break
                    obstruction = [edge(a, b) for a, b in g.kuratowski_edges()]
                    assert obstruction and set(obstruction) <= working[s]
                    solver.add_clause([-direction * var[e] for e in obstruction])
                    cuts += 1
                    remove = rng.choice(obstruction)
                    working[s].remove(remove)
                    removed[s].add(remove)
            if not any(removed):
                status = 'SAT'
                result.update(vertices=sorted(vertices), pages=pages,
                              rotations=[extract_page(vertices, e) for e in pages])
                break
            if (sum(map(len, removed)) < smallest and
                    all(planarity.PGraph(sorted(e)).is_planar() for e in working)):
                smallest = sum(map(len, removed))
                result.update(best_missing=smallest, vertices=sorted(vertices),
                              partial_pages=[sorted(page) for page in working],
                              unplaced=sorted(set.union(*removed)))
            if iterations % 10000 == 0:
                print(f'{iterations} models, {cuts} cuts, {time.monotonic() - start:.1f}s', flush=True)
    result.update(status=status, iterations=iterations, lazy_cuts=cuts,
                  seconds=round(time.monotonic() - start, 3))
    args.output.write_text(json.dumps(result, separators=(',', ':')) + '\n')
    print(status, iterations, cuts, result.get('best_missing'), result['seconds'], flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('graph', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--kernel', type=int, default=-1)
    parser.add_argument('--apex-page', action='store_true')
    parser.add_argument('--hide-residuals', action='store_true')
    parser.add_argument('--solver', default='cadical195')
    parser.add_argument('--models', type=int, default=200000)
    parser.add_argument('--seconds', type=float, default=120)
    parser.add_argument('--conflicts', type=int, default=50000)
    parser.add_argument('--cuts', type=int, default=5)
    parser.add_argument('--seed', type=int, default=1)
    search(parser.parse_args())
