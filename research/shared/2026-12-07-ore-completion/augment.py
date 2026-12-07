#!/usr/bin/env python3
"""Check all new labelled edges insertible into either fixed planar page."""

import argparse
import itertools as it
import json
from pathlib import Path
from time import monotonic

import networkx as nx
import planarity
from pysat.solvers import Solver

from shared_star import colouring, edge, plan, planar_rotations, proper_word, word_from


def solve(q, seconds, sparse=False):
    n = q['n']
    P = [set(map(tuple, p)) for p in q['pages']]
    assert not P[0] & P[1] and all(plan(p) for p in P)
    base = set.union(*P)
    menu = [{f for f in it.combinations(range(n), 2) if f not in base and plan(p | {f})} for p in P]
    union = set.union(*menu)
    output = dict(n=n, pages=q['pages'], menu=[sorted(p) for p in menu], models=0)
    word = proper_word(n, base | union, 9)
    if word is not None:
        return {**output, 'conclusion': 'all menus nine', 'word': word}

    # Each literal of design denotes placing an edge on one particular page.
    positions = [dict() for _ in P]
    for j, M in enumerate(menu):
        offset = sum(map(len, menu[:j]))
        positions[j] = {f: i for i, f in enumerate(sorted(M), offset + 1)}
    fixed = sorted(max(nx.find_cliques(nx.Graph(sorted(base))), key=len))
    assert len(fixed) <= 9
    formula, gates = colouring(n, base, 9, fixed=fixed, optional=sorted(union))
    clauses = [[-positions[0][f], -positions[1][f]] for f in sorted(menu[0] & menu[1])]
    learn = []
    start = monotonic()
    with Solver(name='cadical195', bootstrap_with=formula) as chromatic, \
            Solver(name='glucose42', bootstrap_with=clauses, with_proof=True) as design:
        design.set_phases([(-i if sparse else i) for page in positions for i in page.values()])
        while monotonic() - start < seconds:
            answer = design.solve()
            if not answer:
                return {**output, 'conclusion': 'exhausted', 'cuts': learn, 'proof': design.get_proof()}
            output['models'] += 1
            model = set(design.get_model())
            fresh = [{e for e, a in page.items() if a in model} for page in positions]
            split = [p | f for p, f in zip(P, fresh)]
            fractured = False
            for j, part in enumerate(split):
                graph = planarity.PGraph(sorted(part))
                if graph.is_planar():
                    continue
                hit = {edge(*e) for e in graph.kuratowski_edges()}
                blocked = [-positions[j][e] for e in sorted(hit & fresh[j])]
                assert blocked
                design.add_clause(blocked)
                learn.append(dict(page=j, obstruction=sorted(hit)))
                fractured = True
            if fractured:
                continue
            new_edges = set.union(*fresh)
            if not chromatic.solve(assumptions=[gates[e] for e in sorted(new_edges)]):
                if proper_word(n, base | new_edges, 10) is None:
                    # The first non-nine prefix of any edge order has chi 10.
                    prefix = set()
                    for e in sorted(new_edges):
                        prefix.add(e)
                        if not chromatic.solve(assumptions=[gates[f] for f in sorted(prefix)]):
                            break
                    new_edges = prefix
                    split = [p | (f & new_edges) for p, f in zip(P, fresh)]
                full = base | new_edges
                ten = proper_word(n, full, 10)
                assert ten
                return {**output, 'conclusion': 'witness', 'pages': [sorted(p) for p in split],
                        'edges': sorted(full), 'word10': ten, 'rotations': planar_rotations(n, split)}
            word = word_from(chromatic.get_model(), n, 9)
            necessary = [a for page in positions for (u, v), a in page.items() if word[u] == word[v]]
            assert necessary
            design.add_clause(necessary)
            learn.append(dict(word=word))
    return {**output, 'conclusion': 'time cap', 'cuts': learn}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('fixture', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--seconds', type=float, default=25)
    p.add_argument('--sparse', action='store_true', help='prefer small chord sets while learning colour cuts')
    args = p.parse_args()
    result = solve(json.loads(args.fixture.read_text()), args.seconds, args.sparse)
    args.output.write_text(json.dumps(result, separators=(',', ':')) + '\n')
    colour_words = sum('word' in cut for cut in result.get('cuts', []))
    print(result['conclusion'], result['models'], list(map(len, result['menu'])), colour_words, 'colour cuts', flush=True)
