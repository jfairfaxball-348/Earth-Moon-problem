#!/usr/bin/env python3
"""Search unrestricted split-spoke Hajós patches with a shared hinge."""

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


HERE = Path(__file__).resolve().parent
DONORS = HERE.parent / '2026-12-07-sparse-donor-residual-transversals' / 'donors.json'


def edge(u, v):
    return tuple(sorted((u, v)))


def small_obstructions(edges):
    graph = nx.Graph(edges)
    for clique in nx.enumerate_all_cliques(graph):
        if len(clique) > 5:
            break
        if len(clique) == 5:
            yield [edge(u, v) for u, v in it.combinations(clique, 2)]
    for left in it.combinations(sorted(graph), 3):
        common = set.intersection(*(set(graph[u]) for u in left))
        for right in it.combinations(sorted(common), 3):
            if left[0] < right[0]:
                yield [edge(u, v) for u, v in it.product(left, right)]


def extract_page(vertices, edges):
    graph = nx.Graph()
    graph.add_nodes_from(vertices)
    graph.add_edges_from(edges)
    planar, embedding = nx.check_planarity(graph)
    assert planar
    return {u: list(embedding.neighbors_cw_order(u)) for u in graph}


def search(args):
    donor = json.loads(DONORS.read_text())['21']
    h, z, u = 10, 21, 22
    lobes = [set(range(11)), set(range(10, 21))]
    vertices = set.union(*(lobes if args.piece == 'both' else [lobes[int(args.piece)]]))
    donor_edges = sorted(e for e in map(tuple, donor['edges_part1'] + donor['edges_part2'])
                         if set(e) <= vertices)
    lobes = [lobe for lobe in lobes if lobe <= vertices]
    if args.intact:
        if args.piece == 'both':
            raise ValueError('--intact requires one lobe')
        donor_edges.append(edge(h, 9 if args.piece == '0' else 18))
    private = sorted(vertices - {h})
    all_edges = sorted(donor_edges + [edge(h, z)] + [edge(v, p) for v in private for p in (z, u)])
    if args.anchor:
        all_edges.append(edge(h, u))
    pool = IDPool()
    x = [{e: pool.id((j, e)) for e in all_edges} for j in (0, 1)]
    clauses = [[x[0][edge(h, z)]]]

    def equal_count(literals, lower, upper):
        clauses.extend(CardEnc.atleast(literals, bound=lower, vpool=pool,
                                       encoding=EncType.seqcounter).clauses)
        clauses.extend(CardEnc.atmost(literals, bound=upper, vpool=pool,
                                      encoding=EncType.seqcounter).clauses)

    def take_once(literals):
        clauses.append(literals)
        clauses.extend([-a, -b] for a, b in it.combinations(literals, 2))

    always = donor_edges + [edge(h, z)] + ([edge(h, u)] if args.anchor else [])
    for e in always:
        take_once([page[e] for page in x])
    for v in private:
        take_once([page[edge(v, p)] for page, p in it.product(x, (z, u))])
    if args.min_port:
        for lobe in lobes:
            for p in (z, u):
                spokes = [page[edge(v, p)] for v in sorted(lobe - {h}) for page in x]
                equal_count(spokes, args.min_port, len(spokes))

    for j, page in enumerate(x):
        side = {v: pool.id(('side', j, v)) for v in private + [z, u]}
        clauses.extend([[-side[z]], [side[u]]])
        for (a, b), present in page.items():
            if h not in (a, b):
                clauses.extend([[-present, -side[a], side[b]], [-present, side[a], -side[b]]])
        for lobe in lobes:
            lobe_edges = [literal for e, literal in page.items() if set(e) <= lobe | {z, u}]
            # Each terminal is in a distinct part off h. Each part with k>=2
            # vertices supports at most 3k-3 edges including its edges to h.
            # The sum reaches 31 only with a singleton incident to h.
            upper = 31 if j == 0 or args.anchor else 30
            opposite_max = 31 if j == 1 or args.anchor else 30
            total = 60 + int(args.anchor) + int(args.intact)
            equal_count(lobe_edges, total - opposite_max, upper)
        if args.intact and not args.anchor and j == 0:
            # The 31-edge lobe has terminal z as its only singleton off h.
            clauses.extend([-page[edge(v, z)]] for v in private)

    # Adjacent true twins and nonadjacent false twins fixing the hinge and
    # bridge ends. Order their two port choices before comparing embeddings.
    graph = nx.Graph(donor_edges)
    fixed = {h, 9, 18}
    swaps = []
    for a, b in it.combinations(sorted(set(private) - fixed), 2):
        if set(graph[a]) - {b} != set(graph[b]) - {a}:
            continue
        swaps.append([a, b])
        for j, k in it.product((0, 1), repeat=2):
            clauses.append([-x[j][edge(a, u)], -x[k][edge(b, z)]])

    seeds = 0
    for lobe in lobes:
        potential = [e for e in all_edges if set(e) <= lobe | {z, u}]
        for obstruction in small_obstructions(potential):
            for page in x:
                clauses.append([-page[e] for e in obstruction])
            seeds += 1

    start = time.monotonic()
    rng = random.Random(args.seed)
    iterations, cuts = 0, 0
    result = {'piece': args.piece, 'anchor': args.anchor, 'intact': args.intact, 'min_port': args.min_port,
              'seed': args.seed, 'solver': args.solver, 'base_clauses': len(clauses),
              'seed_obstructions': seeds, 'twin_swaps': swaps}
    with Solver(name=args.solver, bootstrap_with=clauses) as solver:
        phases = list(range(1, 2 * len(all_edges) + 1))
        solver.set_phases([r if rng.randrange(2) else -r for r in phases])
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
            assignment = set(solver.get_model())
            pages = [[e for e, literal in page.items() if literal in assignment] for page in x]
            marked = False
            for page, edges in zip(x, pages):
                for _ in range(args.cuts):
                    g = planarity.PGraph(edges)
                    if g.is_planar():
                        break
                    obstruction = sorted(edge(a, b) for a, b in g.kuratowski_edges())
                    assert obstruction and set(obstruction) <= set(edges)
                    solver.add_clause([-page[e] for e in obstruction])
                    cuts += 1
                    marked = True
                    edges = sorted(set(edges) - {rng.choice(obstruction)})
            if not marked:
                status = 'SAT'
                rotations = [extract_page(vertices | {z, u}, e) for e in pages]
                result.update(vertices=sorted(vertices | {z, u}), pages=pages, rotations=rotations)
                break
            if iterations % 10000 == 0:
                print(f'{iterations} models, {cuts} cuts, {time.monotonic() - start:.1f}s', flush=True)
    result.update(status=status, iterations=iterations, lazy_cuts=cuts,
                  seconds=round(time.monotonic() - start, 3))
    args.output.write_text(json.dumps(result, separators=(',', ':')) + '\n')
    print(status, iterations, cuts, result['seconds'], flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('piece', choices=('0', '1', 'both'))
    parser.add_argument('output', type=Path)
    parser.add_argument('--anchor', action='store_true', help='include the optional hinge-to-u edge')
    parser.add_argument('--intact', action='store_true', help='restore the missing hinge spoke in a single lobe')
    parser.add_argument('--min-port', type=int, default=0)
    parser.add_argument('--solver', default='cadical195')
    parser.add_argument('--models', type=int, default=200000)
    parser.add_argument('--seconds', type=float, default=120)
    parser.add_argument('--conflicts', type=int, default=50000)
    parser.add_argument('--cuts', type=int, default=5)
    parser.add_argument('--seed', type=int, default=1)
    search(parser.parse_args())
