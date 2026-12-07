#!/usr/bin/env python3
"""Independently check exact-ten targets, forbidden completions and page receipts."""

import itertools as it
import json
from pathlib import Path

import networkx as nx


HERE = Path(__file__).resolve().parent
OLD = HERE.parent / '2026-12-07-sparse-donor-residual-transversals'
BALANCED = HERE.parent.parent / 'ai-agent-b' / '2026-12-07-balance-the-residual-lobes'
SPREAD = HERE.parent.parent / 'ai-agent-b' / '2026-12-07-distribute-residual-hinges'


def e(u, v):
    return (u, v) if u < v else (v, u)


def read(path):
    return json.loads(path.read_text())


def checked_edges(q):
    assert all(0 <= u < v < q['n'] for u, v in q['edges'])
    listed = set(map(tuple, q['edges']))
    assert len(listed) == len(q['edges'])
    word(q['n'], listed, q['colouring10'], 10)
    return listed


def word(n, edges, colours, k):
    assert len(colours) == n and set(colours) <= set(range(k))
    assert all(colours[u] != colours[v] for u, v in edges)


def h11(D, labels=None):
    H = nx.Graph(sorted(D))
    assert len(H) == 11 and len(D) == 50
    if labels is not None:
        assert set(H) == set(labels)
    K = {v for v, d in H.degree if d == 10}
    assert len(K) == 6
    R = H.subgraph(set(H) - K)
    assert len(R) == 5 and nx.is_connected(R) and all(d == 2 for _, d in R.degree)
    # K6 and its joined odd rim need disjoint palettes of 6 and 3.
    return K | set(next(iter(R.edges)))


def hajos21(D):
    left, right = set(range(11)), set(range(10, 21))
    A = {f for f in D if set(f) <= left}
    B = {f for f in D if set(f) <= right}
    assert len(D) == 99 and A | B | {(9, 18)} == D
    assert (9, 10) not in D and (10, 18) not in D
    h11(A | {(9, 10)}, left)
    h11(B | {(10, 18)}, right)
    # With only eight colours, each removed edge's endpoints would agree.
    # Both 9 and 18 would have the hinge's colour, contradicting 9--18.
    K = next(c for c in nx.find_cliques(nx.Graph(sorted(D))) if len(c) == 8)
    return set(K)


def disjoint_target(q, modules, groups):
    literal = checked_edges(q)
    z = q.get('z', q.get('apex'))
    V = [{f['off'] + v for v in range(f['n'])} for f in modules]
    assert set.union(*V) | {z} == set(range(q['n']))
    assert sum(map(len, V)) + 1 == q['n']
    R = [{f['off'] + v for v in f['res']} for f in modules]
    assert all(res and res < vertices for res, vertices in zip(R, V))
    assert len(groups) == len(modules) - 1 and all(groups)
    assert set().union(*map(set, groups)) == R[0]
    assert sum(map(len, groups)) == len(R[0])
    built = set()
    cliques = []
    for i, (f, vertices, res) in enumerate(zip(modules, V, R)):
        D = set(map(tuple, f['edges']))
        K = (hajos21 if f['n'] == 21 else h11)(D)
        assert f['n'] in (11, 21) and len(K) == 8 and len(D & set(it.combinations(sorted(K), 2))) == 28
        cliques.append(sorted(v + f['off'] for v in K))
        built.update(e(f['off'] + u, f['off'] + v) for u, v in D)
        built.update(e(v, z) for v in vertices - res)
        if i:
            built.update(e(u, v) for u, v in it.product(groups[i - 1], res))
    assert built == literal
    # Every leaf and the central donor have nonbiplanar universal cones,
    # each via the eight-clique just verified. Apply the theorem in README.
    return cliques


def verify_original():
    pin = read(OLD / 'donors.json')['21']
    donor_edges = set(map(tuple, pin['edges_part1'] + pin['edges_part2']))
    hajos21(donor_edges)
    word(21, donor_edges, pin['colouring9'], 9)
    for path in sorted(OLD.glob('residual-target-*.json')):
        q = read(path)
        modules = [dict(off=d['offset'], n=d['n'], res=d['residual'], edges=d['edges']) for d in q['donors']]
        cliques = disjoint_target(q, modules, q['central_groups'])
        if q['n'] == 64:
            edges = checked_edges(q)
            block = set(range(10, 21)) | {63}
            assert sum(set(f) <= block for f in edges) == 58
            K = {42, 44, 45, 47, 48, 49, 50, 51}
            assert set(it.combinations(sorted(K), 2)) <= edges
            assert {(v, 63) for v in K - {42}} <= edges and (13, 42) in edges
        print(path.name, 'exact ten; nonbiplanar by extraction', cliques)

    for path in sorted(BALANCED.glob('*-leaf-*.json')):
        q = read(path)
        modules = [dict(off=21 * i, n=21, res=r, edges=q['donor']) for i, r in enumerate(q['residuals'])]
        cliques = disjoint_target(q, modules, q['groups'])
        print(path.name, 'exact ten; nonbiplanar by extraction', cliques)


def verify_rotation(vertices, edges, order):
    graph = nx.Graph()
    graph.add_nodes_from(vertices)
    graph.add_edges_from(edges)
    assert set(order) == set(vertices)
    for v in vertices:
        assert len(order[v]) == len(graph[v]) and set(order[v]) == set(graph[v])
    for component in nx.connected_components(graph):
        darts = {(u, v) for u in component for v in graph[u]}
        walked = set()
        faces = int(not darts)
        for start in darts:
            if start in walked:
                continue
            faces += 1
            u, v = start
            while (u, v) not in walked:
                walked.add((u, v))
                u, v = v, order[v][(order[v].index(u) + 1) % len(order[v])]
            assert (u, v) == start
        assert walked == darts and len(component) - len(darts) // 2 + faces == 2
    assert nx.check_planarity(graph)[0]


def verify_coordinates(n, edges, points):
    assert len(points) == n and len({tuple(p) for p in points}) == n
    assert all(len(p) == 2 and all(isinstance(x, int) for x in p) for p in points)

    def turn(u, v, w):
        (a, b), (c, d), (x, y) = (points[i] for i in (u, v, w))
        return (c - a) * (y - b) - (d - b) * (x - a)

    for u, v in edges:
        for w in set(range(n)) - {u, v}:
            on_box = all(min(a, b) <= c <= max(a, b) for a, b, c in zip(points[u], points[v], points[w]))
            assert not (on_box and turn(u, v, w) == 0)
    for (u, v), (x, y) in it.combinations(edges, 2):
        assert not (turn(u, v, x) * turn(u, v, y) < 0 and turn(x, y, u) * turn(x, y, v) < 0)


def ring_density(edges, z, bags, circuits, starts):
    """Exact max_{|S|>=3} (|E(S)|-6|S|) by retaining both row counts."""
    result = -10**9
    for apex in (0, 1):
        states = []
        for i, (left, right) in enumerate(bags):
            nodes = list(range(11 * i, 11 * (i + 1)))
            by_count = {}
            for size in range(12):
                for subset in it.combinations(nodes, size):
                    state = (len(set(left).intersection(subset)), len(set(right).intersection(subset)), min(3, size))
                    weight = (sum(f in edges for f in it.combinations(subset, 2)) - 6 * size +
                              apex * sum(e(v, z) in edges for v in subset))
                    by_count[state] = max(by_count.get(state, -10**9), weight)
            states.append(by_count)
        for root, root_weight in states[0].items():
            total = {min(3, root[-1] + apex): root_weight - 6 * apex}
            for cycle, start in zip(circuits, starts):
                dp = {(root, 0): 0}
                for index, node in enumerate(cycle[1:]):
                    row = (start + index) % 2
                    step = {}
                    for (before, used), weight in dp.items():
                        for after, own_weight in states[node].items():
                            key = after, min(3, used + after[-1])
                            val = weight + own_weight + before[row] * after[row]
                            step[key] = max(step.get(key, -10**9), val)
                    dp = step
                row = (start + len(cycle) - 1) % 2
                cycle_scores = {}
                for (last, used), value in dp.items():
                    cycle_scores[used] = max(cycle_scores.get(used, -10**9), value + last[row] * root[row])
                joined = {}
                for size, value in total.items():
                    for used, extra in cycle_scores.items():
                        key = min(3, size + used)
                        joined[key] = max(joined.get(key, -10**9), value + extra)
                total = joined
            result = max(result, total[3])
    return result


def verify_ring(q):
    E = checked_edges(q)
    z, n, bags = q['z'], q['n'], q['bags']
    assert z == n - 1 == 11 * len(bags)
    modules = []
    constructed = set()
    for i, (left, right) in enumerate(bags):
        V = set(range(11 * i, 11 * (i + 1)))
        assert left and right and set(left).isdisjoint(right) and set(left + right) < V
        D = {f for f in E if set(f) <= V}
        h11(D, V)
        modules.append(V)
        constructed |= D | {e(v, z) for v in V - set(left + right)}
    assert len(q['circuits']) == 2 and set(q['start_rows']) == {0, 1}
    assert set.intersection(*map(set, q['circuits'])) == {0}
    assert set.union(*map(set, q['circuits'])) == set(range(len(bags)))
    circuits = []
    for cycle, start in zip(q['circuits'], q['start_rows']):
        assert cycle[0] == 0 and len(cycle) % 2 and len(cycle) == len(set(cycle))
        for j, i in enumerate(cycle):
            other, row = cycle[(j + 1) % len(cycle)], (start + j) % 2
            edges = sorted(e(u, v) for u, v in it.product(bags[i][row], bags[other][row]))
            constructed.update(edges)
            circuits.append(dict(donors=[i, other], row=row, edges=list(map(list, edges))))
    assert E == constructed and circuits == q['cross']
    # Independent direct check of the binary relation of the two odd circuits.
    assert all(any(s[i] == s[j] == b['row'] for b in circuits for i, j in [b['donors']])
               for s in it.product((0, 1), repeat=len(bags)))
    density = ring_density(E, z, bags, q['circuits'], q['start_rows'])
    print(n, len(E), 'exact ten, Euler maximum', density)
    if 'pages' in q:
        a, b = [set(map(tuple, layer)) for layer in q['pages']]
        assert not a & b and a | b <= E and E - a - b == set(map(tuple, q['unplaced']))
        for layer, rotation in zip((a, b), q['rotations']):
            verify_rotation(range(n), layer, {int(v): x for v, x in rotation.items()})
        if q['partial_colouring9'] is not None:
            word(n, a | b, q['partial_colouring9'], 9)
        print('literal page sizes', len(a), len(b), 'unplaced', len(q['unplaced']))
    return E, modules


def verify_hinge(q):
    E = checked_edges(q)
    h, z = q['hinge'], q['z']
    D = {f for f in E if max(f) < 21}
    hajos21(D)
    assert h not in q['central_residuals'] and h not in q['leaf_residuals']
    assert sorted(x['contact'] for x in q['leaves']) == sorted(q['central_residuals'])
    expected = D | {e(v, z) for v in range(21) if v not in q['central_residuals']}
    used = set(range(22))
    for leaf in q['leaves']:
        mapping, contact = leaf['mapping'], leaf['contact']
        assert len(set(mapping)) == len(mapping) == 21 and mapping[h] == h and set(mapping) & used == {h}
        assert contact not in mapping
        used.update(mapping)
        expected.update(e(mapping[a], mapping[b]) for a, b in D)
        expected.update(e(z, v) for i, v in enumerate(mapping) if i not in q['leaf_residuals'])
        expected.update(e(contact, mapping[i]) for i in q['leaf_residuals'])
    assert E == expected and used == set(range(q['n']))
    print(q['n'], len(E), 'exact ten by overlapping donor transversals')
    if 'central_pages' in q:
        root = q['central_pages']
        pages = [set(map(tuple, p)) for p in root['pages']]
        centre = set.union(*pages)
        assert not pages[0] & pages[1] and centre == {f for f in E if max(f) < 22}
        word(22, centre, root['colouring9'], 9)
        reached = []
        for page, points in zip(pages, root['coordinates']):
            G = nx.Graph(sorted(page))
            G.add_nodes_from(range(22))
            assert nx.check_planarity(G)[0]
            verify_coordinates(22, page, points)
            G.remove_node(h)
            reached.append(nx.node_connected_component(G, z))
        assert not (set(q['central_residuals']) & set.intersection(*reached))
        print('hinge-compatible centre', list(map(len, pages)), 'off-hinge guard components', list(map(len, reached)))


def verify_agent_a():
    from hinge_centre import agent_a_packets

    data = agent_a_packets()[1]
    root = data['root']
    h, z = 10, 21
    pages = [set(map(tuple, p)) for p in root['pages']]
    assert not pages[0] & pages[1]
    word(22, set.union(*pages), root['nine'], 9)
    D = {f for f in set.union(*pages) if z not in f}
    hajos21(D)
    for p in pages:
        g = nx.Graph(sorted(p))
        assert nx.check_planarity(g)[0]
        g.remove_node(10)
        assert set(root['residuals']) <= nx.node_connected_component(g, 21)
    # Independently reconstruct the revised 126/735 target. The four
    # disjoint leaves have qualifying K8s, so their groups can be restored.
    apex = 126
    full = D | {e(v, apex) for v in range(21) if v not in root['residuals']}
    held = []
    assert data['single'] == [115]
    for i, leaf in enumerate(data['leaves'], 1):
        donor = leaf['donor']
        offset = 21 * i
        private = {tuple(f) for p in donor['pages'] for f in p if z not in f}
        hajos21(private)
        full.update(e(offset + u, offset + v) for u, v in private)
        full.update(e(offset + v, apex) for v in range(21) if v not in donor['residuals'])
        full.update(e(u, offset + v) for u, v in it.product(leaf['group'], donor['residuals']))
        if offset + h == 115:
            held = leaf['group']
    assert len(full) == 736 and held == [3]

    def fold(v):
        if v == 115:
            return h
        return v - (v > 115)

    folded = {e(fold(u), fold(v)) for u, v in full}
    assert len(folded) == 735 and all(u < v for u, v in folded)
    word(126, folded, data['single_ten'], 10)
    # Use an intact K8 in the opposite lobe, away from the sole held role 3.
    K = {11, 12, 13, 15, 16, 17, 18, 19}
    assert not K.intersection(held) and set(it.combinations(sorted(K), 2)) <= D
    print('Agent A: 22/112 pages verified; all eight residuals reachable off hinge on both pages')
    print('Agent A: revised 126/735 nonbiplanar by extraction restoring seven spokes', sorted(K))


def verify_spread():
    q = read(SPREAD / 'actual-spread-82-474.json')['target']
    E = checked_edges(q)
    assert q['n'] == 82 and len(E) == 474
    z = q['common']
    donors = [set(map(tuple, f)) for f in q['donors']]
    V = [set(it.chain.from_iterable(D)) for D in donors]
    h11(donors[0], V[0])
    keep = {f for f in E if set(f) <= V[0] | {z}}
    held = []
    interiors = set()
    paths = []
    for i, (h, u) in enumerate(zip(q['leaf_hinges'], q['central_pivots'], strict=True), 1):
        inner = V[i] - {h}
        assert V[i] & V[0] == {h} and not (inner & interiors) and u not in V[i]
        interiors.update(inner)
        off = []
        for page in q['central_pages']:
            graph = nx.Graph(page)
            assert nx.check_planarity(graph)[0]
            graph.remove_node(h)
            off.append(nx.shortest_path(graph, z, u))
        paths.append(off)
        if len(donors[i]) != 50:
            held.append(u)
            continue
        h11(donors[i], V[i])
        assert sum(h in f for f in donors[i]) == 10 and e(z, u) not in E
        assert {e(h, z), e(h, u)} <= E
        assert all(e(z, v) in E or e(u, v) in E for v in inner)
        keep.add(e(z, u))
    assert held == [3]
    K = {0, 1, 2, 4, 5, 6, 7, 8, 9}
    assert set(it.combinations(sorted(K), 2)) <= keep
    print('Agent B: 82/474 nonbiplanar by five anchored capsules', sorted(K))
    print('82/474 fixed centre paths off each assigned hinge', paths)


def verify_native_hinge(target, q):
    n, z, h = target['n'], target['z'], target['hinge']
    assert (q['n'], q['z'], q['h']) == (n, z, h)
    E = checked_edges(target)
    P = [set(map(tuple, layer)) for layer in q['pages']]
    present = set.union(*P)
    assert not P[0] & P[1] and present <= E and E - present == set(map(tuple, q['unplaced']))
    word(n, present, q['colouring9'], 9)
    for layer, rotation in zip(P, q['rotations']):
        verify_rotation(range(n), layer, {int(v): row for v, row in rotation.items()})
    fans = set()
    root = [set(map(tuple, p)) for p in target['central_pages']['pages']]
    baseline = [set(p) for p in root]
    for leaf, receipt in zip(target['leaves'], q['fan_counts'], strict=True):
        u = leaf['contact']
        labels = [*leaf['mapping'], z]
        edges = {e(u, labels[v]) for v in target['leaf_residuals']}
        fans.update(edges)
        assert u == receipt['contact'] and len(edges & present) == receipt['seated']
        for j, p in enumerate(root):
            side = j ^ receipt['flipped']
            baseline[side].update(e(labels[a], labels[b]) for a, b in p if side == 0 or (a, b) != e(h, z))
    assert all(a <= b for a, b in zip(baseline, P)) and present | fans == E
    print('Same-label native shared-hinge drawing', list(map(len, P)), 'real fan contacts', len(present & fans),
          'unplaced', len(E - present))


def verify_crossbar():
    from crossbar import compact_original, original

    centres, stem, E = original()
    for pages in centres:
        union = set.union(*pages)
        assert not pages[0] & pages[1] and len(union) == 58
        h11({f for f in union if 0 not in f})
    D = set(map(tuple, stem['donor']))
    A, B = map(set, stem['lobes'])
    assert A & B == {stem['h']} and A | B == set(range(21))
    assert set(map(tuple, stem['deleted'])).isdisjoint(D)
    pa, pb = map(tuple, stem['deleted'])
    X, Y = ({f for f in D if set(f) <= side} for side in (A, B))
    h11(X | {pa}, A)
    h11(Y | {pb}, B)
    assert D == X | Y | {tuple(stem['bridge'])}
    assert {stem['h']} == set(pa) & set(pb)
    assert tuple(stem['bridge']) == tuple(sorted((set(pa) | set(pb)) - {stem['h']}))
    assert any(len(K) == 8 for K in nx.find_cliques(nx.Graph(sorted(D))))
    # Two 58-edge centres force connectivity on each hypothetical page.
    # Their paths merge all three exterior labels of any cell on each page.
    print('Agent A: 212/1196 nonbiplanar by the three-terminal cell reduction')
    compact_original()
    print('Agent A: 107/598 nonbiplanar by the same reduction with two 59-edge centres')
    for path in sorted(HERE.glob('crossbar-*.json')):
        q = read(path)
        literal = checked_edges(q)
        assert q['leaf_structure'] == json.loads(json.dumps(stem))
        z, n = q['z'], q['n']
        assert z == 21 and sorted((cell['row'], cell['column']) for cell in q['cells']) == sorted(it.product(q['rows'], q['columns']))
        C = [set(range(21)), set(range(22, 33))]
        guard_sets = [q['rows'], q['columns']]
        H = [{e for e in literal if set(e) <= labels} for labels in C]
        hajos21(H[0])
        h11(H[1], C[1])
        expected = set.union(*H)
        for labels, uncovered in zip(C, guard_sets):
            assert set(uncovered) < labels
            expected.update(e(z, v) for v in labels - set(uncovered))
        assert [cell['start'] for cell in q['cells']] == list(range(33, n, 21))
        for cell in q['cells']:
            offset, left, right = (cell[key] for key in ('start', 'left', 'right'))
            assert left and right and set(left).isdisjoint(right) and set(left + right) < set(range(21))
            expected.update(e(offset + u, offset + v) for u, v in D)
            expected.update(e(z, offset + v) for v in set(range(21)) - set(left + right))
            expected.update(e(cell['row'], offset + v) for v in left)
            expected.update(e(cell['column'], offset + v) for v in right)
        assert expected == literal
        pages = [set(map(tuple, p)) for p in q['pages']]
        drawing = set.union(*pages)
        assert not pages[0] & pages[1] and drawing <= literal
        assert set(map(tuple, q['unplaced'])) == literal - drawing
        for p, rotation in zip(pages, q['rotations']):
            verify_rotation(range(n), p, {int(v): seq for v, seq in rotation.items()})
        word(n, drawing, q['colouring9'], 9)
        print('Guard-isolated crossbar', n, len(literal), 'exact ten', list(map(len, pages)),
              'unplaced', len(q['unplaced']))


if __name__ == '__main__':
    verify_original()
    q = read(HERE / 'block-ring-78-434.json')
    E, modules = verify_ring(q)
    # K2,2 linking two nonadjacent pairs from two private intact rims.
    A, B = (52, 54), (63, 65)
    assert set(A) <= modules[4] and set(B) <= modules[5]
    assert A not in E and B not in E and all(e(a, b) in E for a, b in it.product(A, B))
    print('78/434: K2,2 forces a forbidden rim chord', A, B)
    verify_agent_a()
    verify_spread()
    verify_crossbar()
    for path in sorted(HERE.glob('shared-hinge-*.json')):
        verify_hinge(read(path))
    verify_native_hinge(read(HERE / 'shared-hinge-282-1654.json'), read(HERE / 'native-hinge-282.json'))
    for path in sorted(HERE.glob('seated-ring-*.json')):
        verify_ring(read(path))
