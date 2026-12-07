#!/usr/bin/env python3
"""Choose missing spoke owners without changing the already planar drawing."""

import argparse
import json
from pathlib import Path

import networkx as nx
from pysat.solvers import Solver

from panels import clique, edge
from repair import colouring, word_from
from verify import find_phase


def run(args):
    z = json.loads(args.input.read_text())
    n = z['n']
    E = set(map(tuple, z['edges']))
    drawn = {tuple(f) for p in z['pages'] for f in p}
    changes = []
    choice = {}
    adjusted = [dict(c) for c in z['capsules']]
    for capsule in adjusted:
        pair = tuple(capsule['terminals'])
        for v, t in capsule['contacts']:
            if edge(v, t) not in drawn:
                i = len(changes) + 1
                changes.append((v, pair, capsule))
                choice[edge(v, pair[0])] = i
                choice[edge(v, pair[1])] = -i
    clauses = []
    for i in range(1, len(changes) + 1):
        clauses.append([i, -i])
    old_missing_contacts = {edge(v, t) for c in z['capsules'] for v, t in c['contacts'] if edge(v, t) not in drawn}
    statics = E - old_missing_contacts
    assert statics | old_missing_contacts == E and not statics & choice.keys()
    cuts = []
    with Solver(name='cadical195', bootstrap_with=clauses) as s:
        while len(cuts) < args.models and s.solve():
            states = set(s.get_model())
            F = statics | {f for f, l in choice.items() if l in states}
            G = nx.Graph(sorted(F))
            K = next((k for k in nx.find_cliques(G) if len(k) >= 9), None)
            cert = find_phase(F, n) if K is None else None
            if K is not None:
                required = clique(sorted(K)[:9])
            elif cert is not None:
                A, B, (a, b, x, y, _) = cert
                required = (clique(A) - {edge(a, b), edge(x, y)}) | (clique(B) - {edge(a, b)})
            else:
                formula, _ = colouring(n, F, 10)
                with Solver(name='cadical195', bootstrap_with=formula) as upper:
                    assert upper.solve()
                    z['colouring10'] = word_from(upper.get_model(), n, 10)
                for i, (v, pair, c) in enumerate(changes, 1):
                    owner = pair[int(i not in states)]
                    c['contacts'] = [[u, owner if u == v else t] for u, t in c['contacts']]
                z.update(edges=sorted(F), unplaced=sorted(F - drawn), capsules=adjusted,
                         original_mask=z['edges'], mask_exclusions=len(cuts))
                args.output.write_text(json.dumps(z, separators=(',', ':')) + '\n')
                print('found new mask after', len(cuts), 'literal obstruction cuts', flush=True)
                return
            clause = [-choice[f] for f in sorted(required) if f in choice]
            assert clause and all(-v in states for v in clause)
            s.add_clause(clause)
            cuts.append(clause)
    print('no mask saved after', len(cuts), 'cuts', flush=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--models', type=int, default=5000)
    run(p.parse_args())
