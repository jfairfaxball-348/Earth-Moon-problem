#!/usr/bin/env python3
"""Use one nine-colour donor to restore all inequalities of a missing star."""

import argparse
import itertools as it
import json
from pathlib import Path
import sys

import networkx as nx
import planarity
from pysat.examples.rc2 import RC2
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool, WCNF
from pysat.solvers import Solver

SEAMS = Path(__file__).resolve().parent.parent / '2026-12-07-ore-seam-geometry'
sys.path.insert(0, str(SEAMS))
from panels import B, at, clique, edge, planar_rotations, right
from repair import colouring, plan, word_from
from verify import find_phase


def charts():
    q = json.loads((SEAMS / 'literal-15-68.json').read_text())
    yield ('ore15', q['n'], q['pages'])
    source = B / '2026-12-07-grow-sparse-donors-by-real-bridges' / 'literal-sparse-nine-27-120.json.gz.b64'
    data = at(source)
    for d in (data['base'], data):
        yield (f'hajos{d["n"]}', d['n'], [d['edges_part1'], d['edges_part2']])
    source = B / '2026-12-07-build-k8-free-ore-cones' / 'literal-no-K8-27-129.json.gz.b64'
    d = at(source)
    yield ('ore27', d['n'], [d['edges_part1'], d['edges_part2']])


def core(frame):
    R = right(frame['arm_size'])['edges']
    P = [set(map(tuple, p)) for p in frame['pages']]
    assert not P[0] & P[1] and set.union(*P) <= R
    gaps = R - set.union(*P)
    assert all(1 in f for f in gaps) and (0, 1) not in gaps
    return P, {2} | {u + v - 1 for u, v in gaps}


def unpack_chart(P, ports, name, order, chart, hinge, swap):
    private = [u for u in range(order) if u != hinge]
    labels = dict(zip(private, range(16, 16 + len(private))))
    if hinge is not None:
        labels[hinge] = 0
    D = [{edge(labels[u], labels[v]) for u, v in page} for page in chart[::swap]]
    assert not set.union(*P) & set.union(*D)
    base = [p | d for p, d in zip(P, D)]
    native = sorted(labels[u] for u in private)
    options = {}
    for v in native:
        choices = {1: (edge(1, v),), 0: tuple(edge(t, v) for t in sorted(ports))}
        options[v] = {(mode, e): tuple(j for j, side in enumerate(base) if plan(side | {e}))
                      for mode, edges in choices.items() for e in edges}
    cliques = [set(c) for c in nx.find_cliques(nx.Graph(set.union(*D))) if len(c) == 8]
    penalty = {
        v: tuple(sum(not use for (choice, e), use in entries.items() if choice == mode) for mode in (0, 1))
        for v, entries in options.items()
    }
    return dict(name=name, order=order, chart=chart, hinge=hinge, swap=swap, mapping=labels, base=base,
                donor=D, options=options, cliques=cliques, penalty=penalty)


def mixing(choose, record, rule):
    yield list(choose.values())
    yield [-v for v in choose.values()]
    for C in record['cliques']:
        lits = [choose[v] for v in sorted(C - {0})]
        yield lits
        yield [-x for x in lits]
        if rule == 'local' or (rule == 'global' and 0 not in C):
            for unique in lits:
                yield [-x for x in lits if x != unique]
    if rule == 'local' or (record['hinge'] is None and rule != 'none'):
        # The tested donors have nonbiplanar cones. With a fully private donor
        # or the certified isolate chart, a singleton bank would restore the
        # unsplit Ore side in two planar pages.
        lits = list(choose.values())
        for unique in lits:
            yield [-x for x in lits if x != unique]
    for C in record.get('other_cliques', []):
        lits = [choose[v] for v in sorted(C - {0})]
        yield lits
        yield [-x for x in lits]


def lower_bound(record, rule):
    choose = {v: i for i, v in enumerate(record['options'], 1)}
    clauses = WCNF()
    clauses.extend(mixing(choose, record, rule))
    constant = 0
    for v, (b, a) in record['penalty'].items():
        constant += min(a, b)
        if a != b:
            clauses.append([choose[v] if a < b else -choose[v]], weight=abs(a - b))
    with RC2(clauses) as solver:
        solver.compute()
        return constant + solver.cost


def proper_word(n, E, k):
    G = nx.Graph(sorted(E))
    fixed = sorted(max(nx.find_cliques(G), key=len))
    if len(fixed) > k:
        return None
    clauses, _ = colouring(n, E, k, fixed=fixed)
    with Solver(name='cadical195', bootstrap_with=clauses) as solver:
        if solver.solve():
            return word_from(solver.get_model(), n, k)
    return None


def optimize(record, limit, rule, allow_phase):
    base, options = record['base'], record['options']
    foundation = set.union(*base)
    n = 16 + len(options)
    pool = IDPool()
    choose = {v: pool.id(('mask', v)) for v in options}
    by_page = [{}, {}]
    source_mode = {}
    formula = WCNF()
    formula.extend(mixing(choose, record, rule))
    slack = 6 * n - 12 - len(foundation) - len(options)
    if slack < 0:
        return dict(status='Euler cap', cuts=0)
    wide = {v: sum(mode == 0 for mode, _ in entries) - 1 for v, entries in options.items()}
    weight = max(wide.values())
    limit_bank = slack // weight if weight else len(options)
    if weight:
        specials = [-choose[v] for v, extra in wide.items() if extra]
        assert set(wide.values()) <= {0, weight}
        if limit_bank < len(specials):
            formula.extend(CardEnc.atmost(specials, bound=limit_bank, vpool=pool,
                                          encoding=EncType.seqcounter).clauses)
    for v, entries in options.items():
        for (mode, e), possible_pages in entries.items():
            source = choose[v] if mode else -choose[v]
            source_mode[e] = source
            x = [pool.id((j, e)) for j in possible_pages]
            formula.append([-source, *x], weight=1)
            formula.extend([-u, source] for u in x)
            if len(x) == 2:
                formula.append([-x[0], -x[1]])
            for j, u in zip(possible_pages, x):
                by_page[j][e] = u
    scored = 0
    size = 0
    with RC2(formula, solver='cadical195') as solver:
        for attempt in range(1, limit + 1):
            values = solver.compute()
            if values is None:
                break
            model = set(values)
            want = {e for e, x in source_mode.items() if x in model}
            E = foundation | want
            G = nx.Graph(sorted(E))
            cuts = []
            for C in nx.find_cliques(G):
                if len(C) >= 9:
                    clauses = {-source_mode[e] for x, y in it.combinations(C, 2)
                               if (e := edge(x, y)) in want}
                    assert clauses, 'unexpected clique already in the core or donor'
                    cuts.append(sorted(clauses))
            if not cuts and not allow_phase:
                phase = find_phase(E, n)
                if phase is not None:
                    F, Q, (a, b, x, y, _) = phase
                    required = (clique(F) - {edge(a, b), edge(x, y)}) | (clique(Q) - {edge(a, b)})
                    eliminate = [-source_mode[e] for e in sorted(required & want)]
                    assert eliminate
                    cuts.append(eliminate)
            if cuts:
                for clause in cuts:
                    solver.add_clause(clause)
                size += len(cuts)
                continue
            placed = [{e for e, x in layer.items() if x in model} for layer in by_page]
            pages = [b | a for b, a in zip(base, placed)]
            for j, page in enumerate(pages):
                probe = planarity.PGraph(sorted(page))
                if not probe.is_planar():
                    obstruction = {edge(*f) for f in probe.kuratowski_edges()}
                    clauses = [-by_page[j][f] for f in sorted(obstruction & placed[j])]
                    assert clauses
                    cuts.append(clauses)
            if cuts:
                for clause in cuts:
                    solver.add_clause(clause)
                size += len(cuts)
                continue
            scored += 1
            word = proper_word(n, E, 10)
            if word is None:
                solver.add_clause([-choose[v] if choose[v] in model else choose[v] for v in choose])
                continue
            drawn = set.union(*pages)
            missing = sorted(E - drawn)
            assert len(missing) == solver.cost
            return dict(n=n, edges=sorted(E), pages=[sorted(p) for p in pages],
                        colour10=word, partial_nine=proper_word(n, drawn, 9),
                        a_neighbours=[v for v in choose if choose[v] in model],
                        bank=[v for v in choose if choose[v] not in model],
                        unplaced=missing, planarity_and_clique_cuts=size, models=attempt,
                        rotations=planar_rotations(n, pages))
    return dict(status='unfinished', geometrically_realised=scored, cuts=size)


def run(args):
    frame = json.loads(args.frame.read_text())
    P, ports = core(frame)
    if args.rule == 'local':
        isolates = [j for j, page in enumerate(P) if all(1 not in f for f in page)]
        assert len(isolates) == 1
        G = nx.Graph(P[1 - isolates[0]])
        G.remove_node(0)
        assert {1, *ports} <= set(G)
        assert all(nx.has_path(G, 1, t) for t in ports)
    candidates = []
    for name, n, chart in charts():
        if name not in args.donor:
            continue
        for hinge in [None, *range(n)]:
            for swap in (1, -1):
                record = unpack_chart(P, ports, name, n, chart, hinge, swap)
                record['floor'] = lower_bound(record, args.rule)
                candidates.append(record)
    trials = []
    for c in sorted(candidates, key=lambda c: (c['floor'], c['order'], c['hinge'] is None))[:args.top]:
        q = optimize(c, args.models, args.rule, args.allow_phase)
        q.update({key: c[key] for key in ('name', 'order', 'hinge', 'swap', 'mapping', 'floor')})
        q.update(ports=sorted(ports), arm_size=frame['arm_size'], rule=args.rule, allow_phase=args.allow_phase,
                 core_pages=[sorted(p) for p in P], donor_pages=[sorted(p) for p in c['donor']])
        trials.append(q)
        print(c['name'], c['hinge'], c['swap'], c['floor'], len(q.get('unplaced', []))
              if 'unplaced' in q else 'unfinished', q.get('models', q.get('cuts')), flush=True)
        args.output.write_text(json.dumps(trials, separators=(',', ':')) + '\n')
        if 'edges' in q and (not q['unplaced'] or q['partial_nine'] is None):
            break


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('frame', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--top', type=int, default=10)
    p.add_argument('--models', type=int, default=1400)
    p.add_argument('--donor', nargs='+', default=['ore15', 'hajos19'])
    p.add_argument('--rule', choices=('none', 'global', 'local'), default='global')
    p.add_argument('--allow-phase', action='store_true', help='replay the negative controls')
    run(p.parse_args())
