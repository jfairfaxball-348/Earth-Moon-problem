#!/usr/bin/env python3
"""Replace omitted Ore edges by complementary contacts to native nine-donors."""

import argparse
import itertools as it
import json
from pathlib import Path

import networkx as nx
from pysat.examples.rc2 import RC2
from pysat.formula import IDPool, WCNF
from pysat.solvers import Solver

from panels import B, at, edge, planar_rotations, right
from repair import colouring, plan, word_from


def data_library():
    sparse = B / '2026-12-07-grow-sparse-donors-by-real-bridges'
    sources = [(f, at(f)) for f in sorted(sparse.glob('literal-sparse-nine-*.b64'))]
    sources += [(sources[0][0], sources[0][1]['base'])]
    ore = B / '2026-12-07-build-k8-free-ore-cones'
    sources.extend((f, at(f)) for f in sorted(ore.glob('literal-no-K8-*.b64')))
    return sorted(sources, key=lambda row: row[1]['n'])


def donor_pages(d):
    return [set(map(tuple, d[f'edges_part{j}'])) for j in (1, 2)]


def face_options(E, n, hinge, ports, boundary):
    graph = nx.Graph()
    graph.add_nodes_from(range(n))
    graph.add_edges_from(sorted(E))
    components = sorted(nx.connected_components(graph.subgraph(set(range(n)) - {hinge})), key=min)
    for part in components:
        connected_to_hinge = bool(part & set(graph[hinge]))
        G = graph.subgraph(part | {hinge})
        ok, drawing = nx.check_planarity(G)
        assert ok
        faces = {frozenset(part)} if len(part) == 1 else set()
        done = set()
        for u, v in drawing.edges:
            if (u, v) in done:
                continue
            face = set(drawing.traverse_face(u, v, done))
            if hinge in face or not connected_to_hinge:
                faces.add(frozenset(face - {hinge}))
        maximal = sorted((s for s in faces if s and not any(s < t for t in faces)), key=lambda x: sorted(x))
        yield [(-1, frozenset(), False)] + [(t, face, connected_to_hinge) for t in ports for face in maximal
                                           if t in boundary or not connected_to_hinge]


def select(P, D, n, h, old_h, ports):
    pool = IDPool()
    choices = WCNF()
    cover = {v: [] for v in range(n) if v != old_h}
    by_var = {}
    for j in (0, 1):
        boundary = {t for t in ports if plan(P[j] | {edge(t, h)})}
        joint = len(boundary) < 2 or plan(P[j] | {edge(t, h) for t in ports})
        using = {t: [] for t in ports}
        for comp in face_options(D[j], n, old_h, ports, boundary):
            variables = []
            for port, part, need_edge in comp:
                a = pool.id()
                variables.append(a)
                by_var[a] = (j, port, part, need_edge)
                if need_edge:
                    using[port].append(a)
                for u in sorted(part):
                    cover[u].append(a)
            choices.append(variables)
            for x, y in it.combinations(variables, 2):
                choices.append([-x, -y])
        if not joint:
            for x, y in it.product(*(using[t] for t in ports)):
                choices.append([-x, -y])
    unattached = sum(not domain for domain in cover.values())
    for domain in cover.values():
        if domain:
            choices.append(domain, weight=1)
    with RC2(choices) as solver:
        model = set(solver.compute())
        solution = [by_var[v] for v in sorted(by_var) if v in model]
        return n - 1 - unattached - solver.cost, solution


def graft(P, D, n, start, h, old_h, slots, terminals):
    M = {old_h: h, **{v: i for i, v in enumerate((v for v in range(n) if v != old_h), start)}}
    fresh = [{edge(M[u], M[v]) for u, v in page} for page in D]
    Q = [a | b for a, b in zip(P, fresh)]
    placed = {}
    for j, t, part, need_edge in slots:
        if need_edge:
            Q[j].add(edge(h, t))
        for v in sorted(part):
            if v not in placed:
                Q[j].add(edge(t, M[v]))
                placed[v] = t
    for j in (0, 1):
        assert plan(Q[j])
        for _, t, _, need_edge in slots:
            if need_edge and edge(h, t) not in P[j]:
                Q[j].discard(edge(h, t))
    assert not Q[0] & Q[1]
    covered = len(placed)
    # Complete the explicit colour gadget using the best actual owner labels
    # from the drawing. Every residual has one contact in the exact target.
    default = min(terminals)
    contact = {v: placed.get(v, default) for v in M if v != old_h}
    return Q, covered, dict(mapping=[M[v] for v in range(n)], hinge=h, donor_hinge=old_h,
                            source_pages=[sorted(p) for p in D], contacts=[[M[v], t] for v, t in sorted(contact.items())])


def pack(args):
    source = json.loads(args.panel.read_text())
    assert source['case'] == 'right'
    spine = right(source['arm_size'])
    R = spine['edges']
    P = [set(map(tuple, p)) for p in source['pages']]
    absent = sorted(R - set.union(*P))
    assert absent == list(map(tuple, source['missing'])) and (1, 2) not in absent
    g, a, b = 0, 1, 2
    demands = [(a, b)] + absent
    charts = data_library()
    if args.base_only:
        charts = [(f, q) for f, q in charts if q['n'] == 19]
        assert len(charts) == 1
    number = 16
    targets = set.union(*P)
    records = []
    for pair in demands:
        common = [v for v in range(16) if v not in pair and all(edge(v, t) in targets for t in pair)]
        assert common
        best = None
        for path, donor in charts:
            n = donor['n']
            raw = donor_pages(donor)
            for old_h in range(n):
                for h in common:
                    for D in (raw, raw[::-1]):
                        score, placement = select(P, D, n, h, old_h, pair)
                        quality = (score / (n - 1), score, -n)
                        if best is None or quality > best[0]:
                            best = quality, path, n, old_h, h, D, placement
            if best[0][0] == 1:
                break
        (_, score, _), path, n, old_h, h, D, layout = best
        page_count = sum(map(len, P))
        P, placed, record = graft(P, D, n, number, h, old_h, layout, pair)
        assert placed == score and sum(map(len, P)) == page_count + len(set.union(*D)) + placed
        record.update(source=str(path.relative_to(B)), source_variant=n, terminals=pair, retained=placed)
        targets |= {edge(u, v) for u, v in record['contacts']}
        M = record['mapping']
        targets |= {edge(M[u], M[v]) for u, v in set.union(*D)}
        records.append(record)
        number += n - 1
        print('ports', pair, 'hinge', h, 'seated', placed, 'of', n - 1, flush=True)
    drawn = set.union(*P)
    assert drawn <= targets
    q, _ = colouring(number, targets, 10)
    with Solver(name='cadical195', bootstrap_with=q) as solver:
        assert solver.solve()
        ten = word_from(solver.get_model(), number, 10)
    q, _ = colouring(number, drawn, 9)
    with Solver(name='cadical195', bootstrap_with=q) as solver:
        nine = word_from(solver.get_model(), number, 9) if solver.solve() else None
    record = dict(n=number, edges=sorted(targets), initial_right_pages=source['pages'],
                  restored_by_colour=absent, original_arms=source['arm_size'], capsules=records,
                  colouring10=ten, pages=[sorted(page) for page in P], partial_nine=nine,
                  rotations=planar_rotations(number, P), unplaced=sorted(targets - drawn))
    args.output.write_text(json.dumps(record, separators=(',', ':')) + '\n')
    print(number, len(targets), list(map(len, P)), len(targets - drawn), 'unplaced', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('panel', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--base-only', action='store_true', help='use just the 19-vertex source chart')
    pack(parser.parse_args())
