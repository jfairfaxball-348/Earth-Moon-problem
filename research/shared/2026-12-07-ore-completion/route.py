#!/usr/bin/env python3
"""Search whole literal partitions, enforcing all exposed K9-minus-edge paths."""

import argparse
import itertools as it
import json
from pathlib import Path
from time import monotonic

import networkx as nx
import planarity
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver

from shared_star import edge, planar_rotations
from triangle_pages import separate


def forbidden_paths(graph):
    for a, b in it.combinations(sorted(graph), 2):
        if graph.has_edge(a, b):
            continue
        common = set(graph[a]) & set(graph[b])
        if len(common) < 7:
            continue
        cores = {C for clique in nx.find_cliques(graph.subgraph(sorted(common))) if len(clique) >= 7
                 for C in it.combinations(sorted(clique), 7)}
        for H in sorted(cores):
            # Edges outside the seven fixed frame vertices form the only
            # paths that could be shortened to the absent frame edge.
            allowed = graph.subgraph(set(graph) - set(H))
            if not nx.has_path(allowed, a, b):
                continue
            component = nx.node_connected_component(allowed, a)
            yield a, b, H, {edge(u, v) for u, v in allowed.subgraph(component).edges}


def setup(q, fixed_cuts=False, fixed_core=False):
    E = sorted(map(tuple, q['edges']))
    n = q['n']
    cap = 3 * n - 6
    graph = nx.Graph(E)
    graph.add_nodes_from(range(n))
    pool = IDPool()
    assignment = {f: pool.id(f) for f in E}
    choices = [assignment, {f: -v for f, v in assignment.items()}]
    cnf = [[assignment[E[0]]]]  # A global exchange of the two pages is harmless.
    if fixed_core:
        cnf.extend([choices[j][tuple(f)]] for j, page in enumerate(q['core_pages']) for f in page)
    for layer in choices:
        cnf.extend(CardEnc.atmost(list(layer.values()), bound=cap, vpool=pool,
                                  encoding=EncType.seqcounter).clauses)
    certificates = []
    for a, b, H, edges in forbidden_paths(graph):
        for layer in choices:
            separate(pool, cnf, layer, edges, a, b, ())
        certificates.append([a, b, H])
    cliques = 0
    for C in nx.enumerate_all_cliques(graph):
        if len(C) > 5:
            break
        if len(C) == 5:
            faces = [edge(u, v) for u, v in it.combinations(C, 2)]
            cnf.extend([-layer[f] for f in faces] for layer in choices)
            cliques += 1
    for i, ((a, ports), donor) in enumerate(zip(q.get('covered', []), q.get('donors', []), strict=True)):
        private = set(donor['mapping'].values()) - {0}
        off_donor = {f for f in E if not set(f) & (private | {0})}
        for b in ports:
            if not {a, b} <= set(it.chain.from_iterable(off_donor)):
                continue
            if fixed_cuts:
                separate(pool, cnf, choices[1 - i], off_donor, a, b, ())
            else:
                pick = pool.id()
                for j, layer in enumerate(choices):
                    separate(pool, cnf, layer, off_donor, a, b, (), condition=pick if j == 0 else -pick)
    return choices, cnf, pool.top, certificates, cliques


def search(q, seconds, cap, fixed_cuts=False, fixed_core=False):
    choices, formula, variables, cuts, cliques = setup(q, fixed_cuts, fixed_core)
    metadata = dict(n=q['n'], m=len(q['edges']), clauses=len(formula), variables=variables,
                    exposed_frames=cuts, seeded_k5=cliques, fixed_cuts=fixed_cuts, fixed_core=fixed_core)
    histories = []
    start = monotonic()
    with Solver(name='cadical195', bootstrap_with=formula) as s:
        seeds = [set(map(tuple, raw)) for raw in q['pages']]
        if min(choices[0]) in seeds[1]:
            seeds.reverse()
        s.set_phases([choices[j][f] for j, p in enumerate(seeds) for f in sorted(p)])
        for step in range(cap):
            if monotonic() - start > seconds:
                break
            s.conf_budget(4000)
            answer = s.solve_limited()
            if answer is None:
                continue
            if not answer:
                return {**metadata, 'conclusion': 'solver UNSAT', 'cuts': histories}, formula
            model = set(s.get_model())
            split = [{f for f, v in layer.items() if v in model} for layer in choices]
            added = False
            for j, part in enumerate(split):
                probe = planarity.PGraph(sorted(part))
                if probe.is_planar():
                    continue
                obs = sorted(edge(*f) for f in probe.kuratowski_edges())
                assert obs and set(obs) <= part
                clause = [-choices[j][f] for f in obs]
                histories.append(dict(page=j, obstruction=obs))
                s.add_clause(clause)
                formula.append(clause)
                added = True
            if not added:
                return {**metadata, 'conclusion': 'literal split', 'pages': [sorted(p) for p in split],
                        'rotations': planar_rotations(q['n'], split), 'cuts': histories}, formula
    return {**metadata, 'conclusion': 'capped', 'cuts': histories}, formula


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('fixture', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--seconds', type=float, default=45)
    parser.add_argument('--cap', type=int, default=10000)
    parser.add_argument('--cnf', type=Path)
    parser.add_argument('--fixed-cuts', action='store_true', help='hold the original sides of the split cones')
    parser.add_argument('--fixed-core', action='store_true', help='hold the original 16-label frame page assignments')
    args = parser.parse_args()
    data = json.loads(args.fixture.read_text())
    result, formula = search(data, args.seconds, args.cap, args.fixed_cuts, args.fixed_core)
    args.output.write_text(json.dumps(result, separators=(',', ':')) + '\n')
    if args.cnf is not None:
        args.cnf.write_text(f'p cnf {result["variables"]} {len(formula)}\n' +
                            ''.join(' '.join(map(str, c)) + ' 0\n' for c in formula))
    print(result['conclusion'], len(result['exposed_frames']), 'exposed frames',
          len(result['cuts']), 'lazy cuts', result['clauses'], 'static clauses', flush=True)
