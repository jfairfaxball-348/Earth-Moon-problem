#!/usr/bin/env python3
"""Seat the shared star and a separate repair through the same real leaf hinge."""

import argparse
import itertools as it
import json
from pathlib import Path

import networkx as nx

from shared_star import charts, edge, lower_bound, optimize, plan, right


def chart_pages(spec, hinge, swap, begin):
    name, order, raw = spec
    M = dict(zip((v for v in range(order) if v != hinge), range(begin, begin + order - 1)))
    M[hinge] = 0
    pages = [{edge(M[u], M[v]) for u, v in p} for p in raw[::swap]]
    return dict(name=name, hinge=hinge, swap=swap, mapping=M, pages=pages)


def candidate(P, group, maps, leaf=None):
    first, second = maps
    base = [page | first['pages'][j] | second['pages'][j] for j, page in enumerate(P)]
    options = {}
    cliques = []
    for i, ((terminal, partners), d) in enumerate(zip(group, maps, strict=True)):
        D = set.union(*d['pages'])
        cliques.append([set(c) for c in nx.find_cliques(nx.Graph(D)) if len(c) == 8])
        for v in sorted(set(d['mapping'].values()) - {0}):
            F = {(1, edge(terminal, v))} | {(0, edge(t, v)) for t in partners}
            options[v] = {(mode, e): tuple(j for j, side in enumerate(base)
                                            if not (i == j == 0 and leaf in e) and plan(side | {e}))
                          for mode, e in sorted(F)}
    penalty = {v: tuple(sum(not p for (m, _), p in entries.items() if m == mode) for mode in (0, 1))
               for v, entries in options.items()}
    return dict(base=base, options=options, cliques=cliques[0], other_cliques=cliques[1],
                penalty=penalty, hinge=0)


def run(args):
    q = json.loads(args.frame.read_text())
    R = right(q['arm_size'])['edges']
    P = [set(map(tuple, page)) for page in q['pages']]
    gaps = sorted(R - set.union(*P))
    secondary = [f for f in gaps if 1 not in f]
    assert len(secondary) == 1 and q['leaf'] in secondary[0]
    tips = {2} | {u + v - 1 for u, v in gaps if 1 in (u, v)}
    group = [(1, sorted(tips)), (secondary[0][0], [secondary[0][1]])]
    assert all(edge(0, v) in set.union(*P) for t, ends in group for v in (t, *ends))
    specs = {c[0]: c for c in charts()}
    first, second = (specs[d] for d in args.donor)
    scored = []
    for (h1, s1), (h2, s2) in it.product(it.product(args.hinge, (1, -1)), it.product((0, 2, 16), (1, -1))):
        if h1 >= first[1] or h2 >= second[1]:
            continue
        maps = [chart_pages(first, h1, s1, 16), chart_pages(second, h2, s2, 16 + first[1] - 1)]
        c = candidate(P, group, maps, q['leaf'] if args.preserve_cut else None)
        scored.append((lower_bound(c, 'none'), maps, c))
    rows = []
    for initial, maps, c in sorted(scored, key=lambda row: row[0])[:args.top]:
        r = optimize(c, args.models, 'none', args.allow_phase)
        r.update(core_pages=q['pages'], port_leaf=q['leaf'], arm_size=q['arm_size'], covered=group,
                 preserve_cut=args.preserve_cut,
                 chart_floor=initial, donors=[{**d, 'pages': [sorted(p) for p in d['pages']]} for d in maps])
        rows.append(r)
        args.output.write_text(json.dumps(rows, separators=(',', ':')) + '\n')
        print([(d['name'], d['hinge'], d['swap']) for d in maps], initial,
              len(r['unplaced']) if 'unplaced' in r else r.get('status'), r.get('models', r.get('cuts')), flush=True)
        if 'edges' in r and (not r['unplaced'] or r['partial_nine'] is None):
            break


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('frame', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--donor', nargs=2, default=['hajos19', 'hajos19'])
    parser.add_argument('--hinge', type=int, nargs='+', default=[0, 11, 14, 16, 17])
    parser.add_argument('--top', type=int, default=8)
    parser.add_argument('--models', type=int, default=3500)
    parser.add_argument('--allow-phase', action='store_true')
    parser.add_argument('--preserve-cut', action='store_true', help='keep first donor contacts to the leaf on page 1')
    run(parser.parse_args())
