#!/usr/bin/env python3
"""Verify labelled graphs, words, rotations and the short-path refutation."""

import argparse
import itertools as it
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import networkx as nx
from pysat.solvers import Solver

from route import forbidden_paths
from shared_star import SEAMS, charts, clique, colouring, edge, right
from verify import base_colours, cover_repair, find_phase, proper, verify_boards

HERE = Path(__file__).resolve().parent


def check_cut_budget():
    path = SEAMS / 'covered-70-389-guard-gaps.json'
    cover_repair(path)
    q = json.loads(path.read_text())
    frame = {tuple(f) for p in q['initial_right_pages'] for f in p}
    labels = set(it.chain.from_iterable(frame))
    assert labels == set(range(16)) and 6 * len(labels) - 12 - len(frame) == 4
    hinges = {c['hinge'] for c in q['capsules']}
    terminal_sets = [set(c['terminals']) for c in q['capsules']]
    assert len(hinges) == len(terminal_sets) == 3 and not set.intersection(*terminal_sets)
    for c, ends in zip(q['capsules'], terminal_sets, strict=True):
        actual = {edge(c['mapping'][u], c['mapping'][v]) for p in c['source_pages'] for u, v in p}
        assert max(map(len, nx.find_cliques(nx.Graph(actual)))) == 8
        assert set(c['mapping']) & labels == {c['hinge']} and c['hinge'] not in ends
    print('70/389 has the three distinct covered hinges required by the cut-budget proof')


def palettes(q, E):
    R = {tuple(f) for p in q['core_pages'] for f in p}
    restored = right(q['arm_size'])['edges'] | {(1, 2)}
    donor_sources = {name: (order, data) for name, order, data in charts()}
    covered = set()
    basis = set(R)
    assigned = set(q['a_neighbours'])
    visited = set(range(16))
    if 'covered' in q:
        donors = q['donors']
        groups = q['covered']
    else:
        donors = [dict(name=q['name'], mapping=q['mapping'], pages=q['donor_pages'])]
        groups = [[1, q['ports']]]
    assert len(groups) == len(donors)
    for (a, ends), donor in zip(groups, donors):
        M = {int(v): u for v, u in donor['mapping'].items()}
        n, pages = donor_sources[donor['name']]
        D = {edge(M[u], M[v]) for p in pages for u, v in p}
        assert D == {tuple(f) for p in donor['pages'] for f in p}
        assert len(M) == n == len(set(M.values()))
        vertices = set(M.values())
        shared = vertices & visited
        assert shared in (set(), {0})
        assert all(edge(h, v) in R for h in shared for v in [a, *ends])
        private = vertices - shared
        A, B = private & assigned, private - assigned
        assert B == private & set(q['bank'])
        basis |= D | {edge(a, v) for v in A} | {edge(b, v) for b, v in it.product(ends, B)}
        covered |= {edge(a, v) for v in ends}
        visited |= vertices
    assert E == basis and visited == set(range(q['n']))
    assert restored == R | covered and not R & covered
    base_colours()  # Check the literal premises of the 19-vertex donor proof.


def independent_chromatic_proof(q, E, drat):
    n = q['n']
    G = nx.Graph(sorted(E))
    fixed = sorted(max(nx.find_cliques(G), key=len))
    assert len(fixed) == 8
    clauses, _ = colouring(n, E, 9, fixed=fixed)
    with Solver(name='glucose42', bootstrap_with=clauses, with_proof=True) as solver:
        assert not solver.solve()
        trace = solver.get_proof()
    with TemporaryDirectory() as d:
        cnf = Path(d) / 'nine.cnf'
        proof = Path(d) / 'nine.drat'
        cnf.write_text(f'p cnf {9*n} {len(clauses)}\n' +
                       ''.join(' '.join(map(str, c)) + ' 0\n' for c in clauses))
        proof.write_text('\n'.join(trace) + '\n')
        process = subprocess.run([drat, cnf, proof], capture_output=True, text=True, check=True)
        assert 's VERIFIED' in process.stdout, process.stdout
    return len(trace)


def path_certificate(E, data):
    paths = []
    for a, b, C, path in data:
        assert len(C) == len(set(C)) == 7 and {a, b}.isdisjoint(C)
        assert (a, b) not in E and clique({a, b, *C}) - {edge(a, b)} <= E
        assert path[0] == a and path[-1] == b and set(path).isdisjoint(C)
        assert len(path) == len(set(path))
        sides = [edge(u, v) for u, v in zip(path, path[1:])]
        assert set(sides) <= E
        paths.append(sides)
    used = sorted(set(it.chain.from_iterable(paths)))
    assert len(used) <= 20
    for assignment in it.product((0, 1), repeat=len(used)):
        color = dict(zip(used, assignment))
        assert any(len({color[f] for f in path}) == 1 for path in paths)
    print(len(paths), 'checked short paths cover all', 2 ** len(used), 'assignments')


def check(path, drat, wedge):
    q = json.loads(path.read_text())
    n = q['n']
    E = set(map(tuple, q['edges']))
    assert len(E) == len(q['edges']) and all(0 <= a < b < n for a, b in E)
    assert set(it.chain.from_iterable(E)) == set(range(n))
    P = verify_boards(q, n)
    drawn = set.union(*P)
    assert drawn <= E and E - drawn == set(map(tuple, q['unplaced']))
    assert all(nx.is_planar(nx.Graph(sorted(p))) for p in P)
    proper(n, E, q['colour10'], 10)
    proper(n, drawn, q['partial_nine'], 9)
    palettes(q, E)
    if 'hole_ablation' in q:
        assert {tuple(r[0]) for r in q['hole_ablation']} == E - drawn
        for f, word in q['hole_ablation']:
            proper(n, E - {tuple(f)}, word, 9)
    phase = find_phase(E, n)
    assert (phase is not None) == q.get('phase_control', False)
    if 'path_certificate' in q:
        path_certificate(E, json.loads((path.parent / q['path_certificate']).read_text()))
    if q.get('cut_consistent_pages'):
        for a, b, H, _ in forbidden_paths(nx.Graph(E)):
            for p in P:
                G = nx.Graph(sorted(f for f in p if set(f).isdisjoint(H)))
                G.add_nodes_from([a, b])
                assert not nx.has_path(G, a, b)
        restrictions = {}
        for i, ((a, ends), d) in enumerate(zip(q['covered'], q['donors'], strict=True)):
            omitted = set(d['mapping'].values())
            for b in ends:
                restrictions[1 - i, a, b] = omitted
        assert set(restrictions) == {tuple(s) for s in q['fixed_separations']}
        for (j, a, b), omitted in restrictions.items():
            G = nx.Graph(sorted(f for f in P[j] if set(f).isdisjoint(omitted)))
            G.add_nodes_from([a, b])
            assert not nx.has_path(G, a, b)
    proof_length = independent_chromatic_proof(q, E, drat)
    inputs = f'{n} {len(E)}\n' + ''.join(f'{u} {v}\n' for u, v in sorted(E))
    run = subprocess.run([wedge], input=inputs, capture_output=True, text=True, check=True)
    assert run.stdout.startswith('NO_DENSITY_VIOLATION'), run.stdout
    print(path.name, n, len(E), list(map(len, P)), 'nine-colour proof lines', proof_length, run.stdout.strip())


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('drat', type=Path)
    p.add_argument('wedge', type=Path)
    p.add_argument('paths', nargs='*', type=Path)
    args = p.parse_args()
    check_cut_budget()
    for path in args.paths or sorted(HERE.glob('exact-*.json')):
        check(path, args.drat.resolve(), args.wedge.resolve())
