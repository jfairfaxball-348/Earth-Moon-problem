#!/usr/bin/env python3
"""Try deleting an obstructing right edge and adding actual wing contacts."""

import argparse
import itertools as it
import json
from pathlib import Path

import networkx as nx
import planarity
from pysat.solvers import Solver

from panels import WINGS, at, edge, planar_rotations


def colouring(n, E, k, *, fixed=(), optional=()):
    def lit(v, c):
        return v * k + c + 1
    formula = []
    for v in range(n):
        formula.append([lit(v, c) for c in range(k)])
        formula.extend([-lit(v, a), -lit(v, b)] for a, b in it.combinations(range(k), 2))
    formula.extend([[lit(v, c)] for c, v in enumerate(fixed)])
    guards = {f: n * k + i + 1 for i, f in enumerate(optional)}
    for u, v in sorted(set(E) | set(optional)):
        flag = [-guards[(u, v)]] if (u, v) in guards else []
        formula.extend(flag + [-lit(u, c), -lit(v, c)] for c in range(k))
    return formula, guards


def word_from(model, n, k):
    selected = set(model)
    return [next(i for i in range(k) if v * k + i + 1 in selected) for v in range(n)]


def plan(E):
    return planarity.PGraph(sorted(E)).is_planar()


def physical_options(M, pages, cuts, cross):
    locations = {}
    for j, P in enumerate(pages):
        for u, v in P:
            locations[edge(M[u], M[v])] = j, (u, v)
    for f in cuts:
        j, old = locations[f]
        reduced = [set(p) for p in pages]
        reduced[j].remove(old)
        possible = {}
        for x, y in cross:
            physical = [edge(u, v) for u, a in enumerate(M) for v, b in enumerate(M) if a == x and b == y]
            options = [(j, c) for j, p in enumerate(reduced) for c in physical if plan(p | {c})]
            if options:
                possible[x, y] = options
        yield f, reduced, possible


def place(options, pages, contacts):
    if not contacts:
        return pages
    f, *others = contacts
    for j, physical in options[f]:
        P = [set(p) for p in pages]
        P[j].add(physical)
        if plan(P[j]):
            answer = place(options, P, others)
            if answer is not None:
                return answer
    return None


def run(args):
    n = args.n
    m = {29: 160, 34: 185}[n]
    archive = at(WINGS / f'wing-{n}-{m}.json.gz.b64')['lift']
    target = archive['target']
    l, g = target['left_donor_order'], target['guard']
    E = set(map(tuple, target['edges']))
    pages = [set(map(tuple, archive[f'edges_part{i}'])) for i in (1, 2)]
    M = archive['quotient_map']
    right = set(range(l, n)) | {g}
    remove = sorted(f for f in E if set(f) <= right)
    cross = sorted(edge(u, v) for u, v in it.product(set(range(l)) - {g}, range(l + 2, n)))
    assert not E.intersection(cross)
    donor = nx.Graph(f for f in E if max(f) < l)
    known_clique = tuple(sorted(max(nx.find_cliques(donor), key=len)))
    assert len(known_clique) == 8
    clauses, gate = colouring(n, E, 9, optional=remove + cross, fixed=known_clique)
    success = []
    table = []
    with Solver(name='cadical195', bootstrap_with=clauses) as s:
        for removed, P, offers in physical_options(M, pages, remove, cross):
            common = [gate[f] if f != removed else -gate[f] for f in remove]

            def ask(new):
                assumed = common + [gate[f] for f in sorted(new)]
                return s.solve(assumptions=assumed)

            # Unassumed activation variables may be set to false, so they
            # neither exclude colourings nor weaken the tested inequalities.
            record = dict(removed=removed, native_offers=len(offers), one_edge_repairs=[], full_menu_nine=None)
            table.append(record)
            if not ask(set()):
                record['deletion_alone_preserves_ten'] = True
                attempts = [set()]
            else:
                # A word for the entire offered menu verifies every subset.
                if ask(set(offers)):
                    w = word_from(s.get_model(), n, 9)
                    assert all(w[u] != w[v] for u, v in (E - {removed}) | set(offers))
                    record['full_menu_nine'] = w
                    continue
                one = [f for f in sorted(offers) if not ask({f})]
                record['one_edge_repairs'] = one
                if one:
                    attempts = [{f} for f in one]
                else:
                    ask(set(offers))
                    core = set(s.get_core())
                    retained = {f for f in offers if gate[f] in core}
                    for f in sorted(retained):
                        if not ask(retained - {f}):
                            retained.remove(f)
                    attempts = [retained]
                    record['irreducible_menu'] = sorted(retained)
            for Q in attempts:
                if len(Q) > args.max_new:
                    continue
                seats = place(offers, P, sorted(Q))
                if seats is None:
                    continue
                F = E - {removed} | Q
                q, _ = colouring(n, F, 10)
                with Solver(name='cadical195', bootstrap_with=q) as upper:
                    if not upper.solve():
                        continue
                    ten = word_from(upper.get_model(), n, 10)
                q, _ = colouring(len(M), set.union(*seats), 9)
                with Solver(name='cadical195', bootstrap_with=q) as lift:
                    if not lift.solve():
                        nine = None
                    else:
                        nine = word_from(lift.get_model(), len(M), 9)
                assert {edge(M[a], M[b]) for a, b in set.union(*seats)} == F
                success.append(dict(n=n, edges=sorted(F), removed=removed, added=sorted(Q), colouring10=ten,
                                    lift_n=len(M), lift_map=M, lift_pages=[sorted(p) for p in seats], lift_nine=nine,
                                    rotations=planar_rotations(len(M), seats)))
                break
    args.output.write_text(json.dumps(dict(n=n, tested=table, candidates=success), separators=(',', ':')) + '\n')
    print(n, 'deleted-edge cases', len(table), 'with a nine-colouring of full menu',
          sum(t['full_menu_nine'] is not None for t in table), 'alternatives', len(success), flush=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('n', type=int, choices=(29, 34))
    p.add_argument('output', type=Path)
    p.add_argument('--max-new', type=int, default=4)
    run(p.parse_args())
