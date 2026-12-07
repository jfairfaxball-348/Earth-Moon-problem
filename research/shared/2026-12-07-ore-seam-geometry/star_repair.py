#!/usr/bin/env python3
"""Move a missing Ore star to a two-residual exact-nine donor."""

import argparse
import itertools as it
import json
from pathlib import Path
import random

import networkx as nx
from pysat.solvers import Solver

from panels import B, at, edge, planar_rotations, right
from repair import colouring, plan, word_from


DONOR_PATH = B / '2026-12-07-share-a-real-sparse-tip' / 'literal-common-tip-47-221.json.gz.b64'


def template():
    q = at(DONOR_PATH)
    E = set(map(tuple, q['edges_part1'] + q['edges_part2']))
    root = q['base']
    restored = {f for f in E if max(f) < 11} | {tuple(root['deleted_q_edge'])}
    G = nx.Graph(restored)
    rim = {u for u in G if G.degree(u) == 8}
    assert len(rim) == 5 and all(k == 2 for _, k in G.subgraph(rim).degree)
    t = q['common_tip']
    return q, sorted((t, v) for v in rim)


def seat(pages, links, active, generator=None):
    board = [set(p) for p in pages]
    if generator is not None:
        generator.shuffle(links)
    for f in links:
        for j in (active, 1 - active):
            dest = board[j] | {f}
            if plan(dest):
                board[j] = dest
                break
    return board


def build(inputs):
    donor, choices = template()
    d = donor['n']
    raw = [set(map(tuple, donor[f'edges_part{j}'])) for j in (1, 2)]
    G, a = 0, 1
    n = 16 + d - 1
    rng = random.Random(5)
    best = None
    tested = 0
    for file in inputs:
        q = json.loads(file.read_text())
        arm_size = q['arm_size']
        pages = [set(map(tuple, p)) for p in q['pages']]
        original = right(arm_size)['edges'] | {(1, 2)}
        Q = set.union(*pages)
        assert Q <= original and {f for f in Q if a not in f} == {f for f in original if a not in f}
        assert not any(a in f for f in pages[1 - q['active_page']])
        contacts = [u if v == a else v for u, v in sorted(original - Q)]
        assert all(a in f for f in original - Q) and 0 not in contacts
        if len(Q) + sum(map(len, raw)) + d - 3 + 2 * len(contacts) > 6 * n - 12:
            continue
        for B0, h, flip in it.product(choices, range(d), (0, 1)):
            if h in B0:
                continue
            M = {h: G, **{v: i for i, v in enumerate((v for v in range(d) if v != h), 16)}}
            root = [old | {edge(M[u], M[v]) for u, v in p} for old, p in zip(pages, raw[::-1] if flip else raw)]
            gate = [edge(a, M[v]) for v in range(d) if v not in {h, *B0}]
            moved = [edge(u, M[v]) for u, v in it.product(contacts, B0)]
            F = set.union(*root) | set(gate) | set(moved)
            assert len(F) <= 6 * n - 12
            tried = [seat(root, gate + moved, j) for j in (q['active_page'], 1 - q['active_page'])]
            tried.append(seat(root, moved + gate, q['active_page']))
            board = max(tried, key=lambda v: sum(map(len, v)))
            tested += 1
            merit = sum(map(len, board)), len(Q), -h
            if best is None or merit > best[0]:
                if max(map(len, nx.find_cliques(nx.Graph(sorted(F))))) >= 9:
                    continue
                best = merit, q, M, h, flip, B0, contacts, gate, moved, root, F, board
                print('best', merit[0], 'of', len(F), 'docks', [(h, tuple(B0)), arm_size], 'tried', tested, flush=True)
    _, q, M, h, flip, B0, contacts, gate, moved, root, F, board = best
    for _ in range(1000):
        candidate = seat(root, gate + moved, rng.randrange(2), rng)
        if sum(map(len, candidate)) > sum(map(len, board)):
            board = candidate
    clauses, _ = colouring(n, F, 10)
    with Solver(name='cadical195', bootstrap_with=clauses) as s:
        assert s.solve()
        ten = word_from(s.get_model(), n, 10)
    drawing = set.union(*board)
    clauses, _ = colouring(n, drawing, 9)
    with Solver(name='cadical195', bootstrap_with=clauses) as s:
        nine = word_from(s.get_model(), n, 9) if s.solve() else None
    data = dict(n=n, edges=sorted(F), colouring10=ten, pages=[sorted(p) for p in board], partial_nine=nine,
                rotations=planar_rotations(n, board), right=q, donor_map=[M[v] for v in range(d)],
                donor_hinge=h, donor_flip=flip, donor_residuals=list(B0), right_residuals=contacts,
                unplaced=sorted(F - drawing), placed_apex_spokes=len(drawing & set(gate)),
                placed_retargeted_spokes=len(drawing & set(moved)), tested=tested)
    print('exact target', n, len(F), 'pages', list(map(len, board)), 'unplaced', len(F - drawing), flush=True)
    return data


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('output', type=Path)
    p.add_argument('seeds', type=Path, nargs='+')
    a = p.parse_args()
    result = build(a.seeds)
    a.output.write_text(json.dumps(result, separators=(',', ':')) + '\n')
