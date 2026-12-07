#!/usr/bin/env python3
"""Search literal panels by the faces of their spanning triangulations."""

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

from panels import edge, planar_rotations, right, rim, side, verify_rotation


def small_obstructions(n, E):
    graph = nx.Graph(sorted(E))
    graph.add_nodes_from(range(n))
    for vertices in nx.enumerate_all_cliques(graph):
        if len(vertices) > 5:
            break
        if len(vertices) == 5:
            yield [edge(u, v) for u, v in it.combinations(vertices, 2)]
    for L in it.combinations(range(n), 3):
        common = set.intersection(*(set(graph[u]) for u in L))
        for R in it.combinations(sorted(common), 3):
            if L[0] < R[0]:
                yield [edge(u, v) for u, v in it.product(L, R)]


def separate(pool, clauses, page, E, a, b, guards, condition=None):
    nodes = set(it.chain.from_iterable(E)) - set(guards)
    sides = {u: pool.id() for u in nodes}
    prefix = [] if condition is None else [-condition]
    clauses.extend([prefix + [sides[a]], prefix + [-sides[b]]])
    for u, v in sorted(E):
        if u in sides and v in sides:
            x = page[(u, v)]
            clauses.extend([prefix + [-x, -sides[u], sides[v]], prefix + [-x, sides[u], -sides[v]]])


def lex_upper(pool, clauses, before, after):
    prefix = []
    for a, b in zip(before, after):
        if a == b:
            continue
        clauses.append(prefix + [a, -b])
        equal = pool.id()
        clauses.extend([prefix + [a, b, equal], prefix + [-a, -b, equal]])
        prefix = [-equal]


def setup(case, same_guard_sheet, arm_size=1, omitted=(), hidden=(), isolate=None):
    target = {'right': lambda: right(arm_size), 'side': lambda: side(arm_size), 'rim': rim}[case]()
    if omitted:
        assert set(omitted) <= target['edges']
        target['edges'] = target['edges'] - set(omitted)
        target['forbidden_fills'] = set()
    n, E = target['n'], target['edges']
    g, (a, b) = target['guard'], target['terminals']
    pool = IDPool()
    anchor = next((f for f in (edge(g, a), edge(g, b)) if f in E), min(E))
    order = sorted(E, key=lambda e: (e != anchor, e))
    choice = {e: pool.id() for e in order}
    clauses = [[choice[anchor]]]
    if isolate is not None:
        assert isolate in anchor
        clauses.extend([[choice[f]] for f in order if isolate in f])
    if same_guard_sheet:
        clauses.extend([[choice[edge(g, t)]] for t in (a, b) if edge(g, t) != anchor])
    deficit = 6 * n - 12 - len(E)
    original = [{f: direction * choice[f] for f in order} for direction in (1, -1)]
    fillable = sorted(set(it.combinations(range(n), 2)) - target['forbidden_fills']) if deficit else []
    fills = [{f: pool.id() for f in fillable} for _ in (0, 1)]
    maps = []
    for O, U in zip(original, fills):
        page = O.copy()
        for f, fill in U.items():
            if f not in O:
                page[f] = fill
                continue
            # A completion may borrow an edge from the opposite page. Its
            # ownership in the original graph is still determined by O alone.
            ordinary = O[f]
            present = pool.id()
            page[f] = present
            clauses.extend([[-fill, -ordinary], [-ordinary, present], [-fill, present],
                            [-present, ordinary, fill]])
        maps.append(page)

    def count(lits, *, at_most=None, exactly=None):
        op, limit = (CardEnc.equals, exactly) if exactly is not None else (CardEnc.atmost, at_most)
        clauses.extend(op(lits=[*lits], bound=limit, vpool=pool, encoding=EncType.seqcounter).clauses)

    if fillable:
        count((v for page in fills for v in page.values()), exactly=deficit)
    for page in maps:
        count(page.values(), exactly=3 * n - 6)

    graph = nx.Graph(sorted(E))
    classes = {}
    fixed = target['twins_fixed'] | set(it.chain.from_iterable(omitted)) | set(it.chain.from_iterable(hidden))
    for u in sorted(set(graph) - fixed):
        classes.setdefault(frozenset({u} | set(graph[u])), []).append(u)
    swaps = []
    for twins in classes.values():
        for p, q in zip(twins, twins[1:]):
            transposition = {p: q, q: p}
            img = [choice[edge(transposition.get(u, u), transposition.get(v, v))] for u, v in order]
            lex_upper(pool, clauses, [choice[e] for e in order], img)
            swaps.append([p, q])

    for u, v in hidden:
        selected_page = pool.id()
        for layer, state in zip(original, (selected_page, -selected_page)):
            separate(pool, clauses, layer, E, u, v, (g,), condition=state)

    faces = [{}, {}]
    all_triangles = list(it.combinations(range(n), 3))
    obstructions = list(small_obstructions(n, E))
    for j, page in enumerate(maps):
        incident = {dart: [] for u, v in page for dart in ((u, v), (v, u))}
        orientation_prefix = None
        for x, y, z in all_triangles:
            if not {(x, y), (x, z), (y, z)} <= page.keys():
                continue
            plus, minus = pool.id(), pool.id()
            clauses.append([-plus, -minus])
            # Reverse the drawing if needed so its first face has this orientation.
            clauses.append([-minus] if orientation_prefix is None else [-minus, orientation_prefix])
            new_prefix = pool.id()
            clauses.extend([[-plus, new_prefix], [-minus, new_prefix]])
            if orientation_prefix is None:
                clauses.append([-new_prefix, plus, minus])
            else:
                clauses.extend([[-orientation_prefix, new_prefix], [-new_prefix, plus, minus, orientation_prefix]])
            orientation_prefix = new_prefix
            for T, t in (((x, y, z), plus), ((x, z, y), minus)):
                faces[j][t] = T
                for u, v in zip(T, T[1:] + T[:1]):
                    incident[u, v].append(t)
                    clauses.append([-t, page[edge(u, v)]])
        for (u, v), refs in incident.items():
            clauses.append([-page[edge(u, v)], *refs])
            if len(refs) > 1:
                count(refs, at_most=1)
        for obstruction in obstructions:
            clauses.append([-page[f] for f in obstruction])

        if case == 'right' and not omitted:
            for F, bound in zip(target['masks'], (22, 19)):
                separate(pool, clauses, original[j], F, a, b, (g,))
                count((original[j][f] for f in sorted(F)), at_most=bound)
        elif case == 'side' and not omitted:
            for E0 in target['masks']:
                separate(pool, clauses, original[j], E0, a, b, (4, g))
    return target, original, maps, faces, clauses, pool.top, fills, swaps, len(obstructions)


def link_cuts(n, edges, page, selected_faces):
    links = [{} for _ in range(n)]
    for face, (x, y, z) in selected_faces:
        for u, v, w in ((x, y, z), (y, z, x), (z, x, y)):
            links[u][v] = w, face
    for u, link in enumerate(links):
        unseen = set(link)
        while unseen:
            cur = min(unseen)
            cycle = []
            nodes = set()
            while cur not in nodes:
                nodes.add(cur)
                unseen.remove(cur)
                cur, label = link[cur]
                cycle.append(label)
            for v in sorted(set(link) - nodes):
                yield [-face for face in cycle] + [-page[edge(u, v)]]


def solve(args):
    omitted = [edge(*map(int, f.split(','))) for f in args.omit]
    hidden = [edge(*map(int, f.split(','))) for f in args.hide]
    target, original, choices, faces, clauses, vars_count, fills, swaps, seeds = setup(args.case, args.same_guard_sheet, args.arm_size, omitted, hidden, args.isolate)
    info = dict(case=args.case, n=target['n'], m=len(target['edges']), method='oriented faces with lazy cuts',
                same_guard_sheet=args.same_guard_sheet, variables=vars_count, initial_clauses=len(clauses),
                arm_size=args.arm_size, omitted=omitted, hidden=hidden, isolate=args.isolate,
                twin_swaps=swaps, seeded_obstructions=seeds, fills_supported=len(fills[0]), solver=args.solver)
    added = []
    steps = 0
    rng = random.Random(args.seed)
    start = time.monotonic()
    with Solver(name=args.solver, bootstrap_with=clauses) as sat:
        sat.set_phases([i if rng.random() > 0.5 else -i for i in range(1, vars_count + 1)])
        status = 'CAPPED'
        while time.monotonic() - start < args.seconds and steps < args.models:
            sat.conf_budget(args.conflicts)
            answer = sat.solve_limited()
            if answer is None:
                continue
            if not answer:
                status = 'UNSAT_UNCHECKED'
                break
            steps += 1
            model = set(sat.get_model())
            pages = [{f for f, k in page.items() if k in model} for page in choices]
            nonplanar = [False, False]
            cuts = []
            for j, W in enumerate(pages):
                probe = planarity.PGraph(sorted(W))
                if probe.is_planar():
                    continue
                nonplanar[j] = True
                obs = {edge(u, v) for u, v in probe.kuratowski_edges()}
                assert obs and obs <= W
                cuts.append([-choices[j][e] for e in sorted(obs)])
                cuts.extend(link_cuts(target['n'], W, choices[j], [(f, T) for f, T in faces[j].items() if f in model]))
            if not any(nonplanar):
                status = 'SAT'
                actual = [{f for f, v in page.items() if v in model} for page in original]
                R = planar_rotations(target['n'], actual)
                assert set.union(*actual) == target['edges'] and not actual[0] & actual[1]
                for W, layout in zip(actual, R):
                    verify_rotation(target['n'], W, layout)
                info.update(pages=[sorted(p) for p in actual],
                            fillers=[sorted(f for f, v in layer.items() if v in model) for layer in fills],
                            rotations=R)
                break
            distinct = sorted(set(map(tuple, cuts)))
            for cut in distinct:
                sat.add_clause(cut)
            added.extend(distinct)
            if steps % 1000 == 0:
                print(args.case, steps, len(added), 'cuts', round(time.monotonic() - start, 1), flush=True)
    info.update(status=status, models=steps, added_cuts=len(added), seconds=round(time.monotonic() - start, 3),
                scope='complete facial relaxation with the stated guard-edge restriction')
    if args.cnf is not None:
        with args.cnf.open('w') as dest:
            dest.write(f'p cnf {vars_count} {len(clauses) + len(added)}\n')
            for clause in it.chain(clauses, added):
                dest.write(' '.join(map(str, clause)) + ' 0\n')
    args.output.write_text(json.dumps(info, separators=(',', ':')) + '\n')
    print(status, steps, len(added), info['seconds'], flush=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('case', choices=('right', 'side', 'rim'))
    p.add_argument('output', type=Path)
    p.add_argument('--cnf', type=Path)
    p.add_argument('--same-guard-sheet', action='store_true')
    p.add_argument('--arm-size', type=int, choices=(1, 2, 3), default=1)
    p.add_argument('--omit', action='append', default=[], metavar='U,V')
    p.add_argument('--hide', action='append', default=[], metavar='U,V', help='disconnect the pair off the guard on at least one page')
    p.add_argument('--isolate', type=int, help='isolate one endpoint of the first guard edge on page 1')
    p.add_argument('--seconds', type=float, default=150)
    p.add_argument('--models', type=int, default=50000)
    p.add_argument('--conflicts', type=int, default=50000)
    p.add_argument('--solver', default='cadical195')
    p.add_argument('--seed', type=int, default=1)
    solve(p.parse_args())
