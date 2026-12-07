#!/usr/bin/env python3
"""Replay labelled panel obstructions and the physical repair constructions."""

import base64
import gzip
import itertools as it
import json
import re
from pathlib import Path

import networkx as nx

from panels import B, HERE, at, check_fixed_inputs, clique, edge, right, side, verify_rotation, wing


LOG = HERE.parent.parent / 'AI_AGENT_A_SEARCH_LOG.md'
SPARSE = B / '2026-12-07-grow-sparse-donors-by-real-bridges' / 'literal-sparse-nine-27-120.json.gz.b64'
COMMON = B / '2026-12-07-share-a-real-sparse-tip' / 'literal-common-tip-47-221.json.gz.b64'


def proper(label_count, edges, word, k):
    assert len(word) == label_count and all(0 <= int(c) < k for c in word)
    assert all(word[u] != word[v] for u, v in edges)


def verify_boards(z, n, E=None):
    pages = [set(map(tuple, p)) for p in z['pages']]
    assert all(len(p) == len(raw) for p, raw in zip(pages, z['pages']))
    assert not pages[0] & pages[1]
    if E is not None:
        assert set.union(*pages) == E
    for p, order in zip(pages, z['rotations'], strict=True):
        verify_rotation(n, p, {int(v): row for v, row in order.items()})
    return pages


def certify_phase(E, F, Q, a, b, x, y, middle):
    assert len(F) == 10 and len(Q) == 9 and {a, b} <= F & Q
    assert {x, y, middle} <= F - Q
    assert clique(F) - {edge(a, b), edge(x, y)} <= E
    assert clique(Q) - {edge(a, b)} <= E


def known_phase(target, name):
    E = target['edges']
    F, Q = [set(it.chain.from_iterable(v)) for v in target['masks']]
    if name == 'right':
        a, b, x, y, r = 1, 2, 3, 4, 5
    else:
        a, b, x, y, r = 2, 3, 0, 1, 5
    certify_phase(E, F, Q, a, b, x, y, r)
    return F, Q, (a, b, x, y, r)


def find_phase(E, n):
    graph = nx.Graph(sorted(E))
    graph.add_nodes_from(range(n))
    N = {u: set(graph[u]) for u in graph}
    for a, b in it.combinations(range(n), 2):
        if (a, b) in E:
            continue
        common = N[a] & N[b]
        if len(common) < 7:
            continue
        frames = [set(w) for C in nx.find_cliques(graph.subgraph(sorted(common))) if len(C) >= 7
                  for w in it.combinations(sorted(C), 7)]
        for x, y in it.combinations(sorted(common), 2):
            if (x, y) in E:
                continue
            extra = common & N[x] & N[y]
            if len(extra) < 6:
                continue
            for C in frames:
                if x in C or y in C:
                    continue
                Q = C | {a, b}
                for anchors in nx.find_cliques(graph.subgraph(sorted(extra))):
                    if len(anchors) < 6:
                        continue
                    for keep in it.combinations(sorted(anchors), 6):
                        candidates = set(keep) - Q
                        if candidates:
                            F = set(keep) | {a, b, x, y}
                            r = min(candidates)
                            certify_phase(E, F, Q, a, b, x, y, r)
                            return F, Q, (a, b, x, y, r)
    return None


def input_targets():
    check_fixed_inputs()
    for arm in (1, 2, 3):
        known_phase(right(arm), 'right')
    for arm in (1, 2):
        known_phase(side(arm), 'side')
    for n in (29, 34):
        z = wing(n)
        a = z['left_donor_order']
        M = {0: z['guard'], **{i: a + i - 1 for i in range(1, 16)}}
        E = set(map(tuple, z['edges']))
        assert {edge(M[u], M[v]) for u, v in right()['edges']} <= E
        proper(n, E, z['colouring10'], 10)
    data, _ = agent_a_overlaps()
    right_to_old = {0: 12, **{k: k + 18 for k in range(1, 16)}}
    for z in data:
        target = z['target']
        E = set(map(tuple, target['edges']))
        M = dict(z['original_map'])
        mapped = {v: M[u] for v, u in right_to_old.items()}
        assert target['n'] == 33 and len(E) == 183 and len(set(mapped.values())) == 16
        assert {edge(mapped[u], mapped[v]) for u, v in right()['edges']} <= E
        proper(33, E, target['ten'], 10)
    print('Phase obstruction replayed for all panel arms and the three 33/183 overlaps')


def agent_a_overlaps():
    section = LOG.read_text().split('actually overlap B', 1)[1]
    packets = re.findall(r'```text\n([A-Za-z0-9+/=]+)\n```', section)[:2]
    return [json.loads(gzip.decompress(base64.b64decode(encoded))) for encoded in packets]


def base_colours():
    q = at(SPARSE)['base']
    E = set(map(tuple, q['edges_part1'] + q['edges_part2']))
    A, C = set(range(11)), set(q['k9_lobe'])
    h, b = (q[key] for key in ('hinge', 'literal_bridge'))
    e1, e2 = map(tuple, (q['deleted_q_edge'], q['deleted_k9_edge']))
    part = {f for f in E if set(f) <= A}
    G = nx.Graph(sorted(part | {e1}))
    universal = {u for u, d in G.degree if d == 10}
    rim = G.subgraph(set(G) - universal)
    assert len(G) == 11 and len(universal) == 6 and len(rim) == 5
    assert nx.is_connected(rim) and all(d == 2 for _, d in rim.degree)
    assert A & C == set(e1) & set(e2) == {h}
    assert set(b) == (set(e1) | set(e2)) - {h}
    assert E == part | (clique(C) - {e2}) | {tuple(b)} and len(E) == 85
    # Restoring the two deleted edges gives two exact-nine pieces.
    # Under eight colours their missing pairs must agree, in conflict with b.
    return q, E


def clique_bound(E, n):
    G = nx.Graph(sorted(E))
    G.add_nodes_from(range(n))
    return max(map(len, nx.find_cliques(G)))


def cover_repair(path):
    q = json.loads(path.read_text())
    n, E = q['n'], set(map(tuple, q['edges']))
    drawn = set.union(*verify_boards(q, n))
    proper(n, E, q['colouring10'], 10)
    proper(n, drawn, q['partial_nine'], 9)
    assert drawn < E and E - drawn == set(map(tuple, q['unplaced']))
    R = right(q['original_arms'])['edges']
    initial = {tuple(f) for p in q['initial_right_pages'] for f in p}
    assert initial == R - set(map(tuple, q['restored_by_colour']))
    claimed = set(initial)
    _, D = base_colours()
    disjoint = set(range(16))
    assert {tuple(z['terminals']) for z in q['capsules']} == {(1, 2), *map(tuple, q['restored_by_colour'])}
    for z in q['capsules']:
        M = z['mapping']
        h, a, b = z['hinge'], *z['terminals']
        assert len(M) == len(set(M)) == 19 and set(M) & disjoint == {h}
        assert M[z['donor_hinge']] == h and {(edge(h, a)), (edge(h, b))} <= initial
        # Every other literal label is covered by exactly one terminal.
        assert {v for v, t in z['contacts']} == set(M) - {h} and len(z['contacts']) == len(M) - 1
        assert {t for _, t in z['contacts']} <= {a, b}
        claimed.update(edge(M[u], M[v]) for u, v in D)
        claimed.update(edge(*f) for f in z['contacts'])
        disjoint.update(M)
    assert E == claimed and disjoint == set(range(n))
    assert clique_bound(E, n) == 8
    phase = find_phase(E, n)
    if 'mask_exclusions' in q:
        assert phase is None
    else:
        assert phase is not None
        print(path.name, 'nonbiplanar by a retained phase configuration', phase)
    print(n, len(E), 'exact ten by three covered inequalities;', len(drawn), 'planar edges with same labels')


def star_repair(path):
    q = json.loads(path.read_text())
    n, E = q['n'], set(map(tuple, q['edges']))
    actual = set.union(*verify_boards(q, n))
    R = q['right']
    P = verify_boards(R, 16)
    R0 = set.union(*P)
    right_all = right(R['arm_size'])['edges'] | {(1, 2)}
    assert right_all - R0 == {edge(1, v) for v in q['right_residuals']}
    assert all(1 not in f for f in P[1 - R['active_page']])
    donor = at(COMMON)
    M = q['donor_map']
    assert len(M) == len(set(M)) == donor['n'] and set(M) & set(range(16)) == {0}
    assert 0 not in {M[u] for u in q['donor_residuals']} and M[q['donor_hinge']] == 0
    C = {M[u] for u in q['donor_residuals']}
    D = {edge(M[u], M[v]) for u, v in donor['edges_part1'] + donor['edges_part2']}
    from_right = {edge(v, u) for u, v in it.product(C, q['right_residuals'])}
    from_apex = {edge(1, u) for u in set(M) - C - {0}}
    assert E == R0 | D | from_right | from_apex
    assert actual <= E and E - actual == set(map(tuple, q['unplaced']))
    assert len(actual & from_right) == q['placed_retargeted_spokes']
    assert len(actual & from_apex) == q['placed_apex_spokes']
    assert clique_bound(E, n) == 8
    phase = find_phase(E, n)
    assert phase is not None
    print(path.name, 'retains a new phase obstruction', phase)
    proper(n, E, q['colouring10'], 10)
    proper(n, actual, q['partial_nine'], 9)
    print(n, len(E), 'exact ten by a shared missed-colour set;', len(actual), 'native planar edges')


if __name__ == '__main__':
    input_targets()
    for p in sorted(HERE.glob('panel-*.json')):
        q = json.loads(p.read_text())
        E = side(q['arm_size'])['edges'] if q['case'] == 'side' else right(q['arm_size'])['edges']
        E = {f for f in E if not (set(f) & set(q.get('omit_vertex', [])))}
        assert E - set(map(tuple, q['missing'])) == set.union(*verify_boards(q, q['n']))
    q = json.loads((HERE / 'literal-15-68.json').read_text())
    P = verify_boards(q, 15)
    M = q['right_label_map']
    E = set.union(*P)
    assert len(E) == 68 and len(set(M)) == 15 and 1 not in M
    assert {edge(M[u], M[v]) for u, v in E} == {f for f in right(q['arm_size'])['edges'] if 1 not in f}
    proper(15, E, q['colouring9'], 9)
    print('Literal two-anchor Ore donor', 15, 68, list(map(len, P)), 'exact nine')
    for p in sorted(HERE.glob('covered-*.json')):
        cover_repair(p)
    for p in sorted(HERE.glob('repaired-star-*.json')):
        star_repair(p)
