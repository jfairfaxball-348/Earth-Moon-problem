#!/usr/bin/env python3
"""Seat both residual-choice circuits on actual masked donor drawings."""

import argparse
import itertools as it
import json
from functools import lru_cache
from pathlib import Path

import networkx as nx
import planarity

from construct import edge, proper_word
from search_capsule import extract_page


HERE = Path(__file__).resolve().parent
SOURCE = (HERE.parent.parent / 'ai-agent-b' / '2026-12-07-two-indirect-spare-supports' /
          'control-45.json')


def donor_patch():
    # Agent B's actual donor on 12--22. Vertex 9 keeps six edges of its
    # guard star, all on the second page. Its other guard edges are dropped.
    source = json.loads(SOURCE.read_text())
    old = list(range(17, 23)) + list(range(12, 17)) + [9]
    mapping = {v: u for u, v in enumerate(old)}
    guard = {15, 16, 17, 18, 19, 20}
    pages = [set() for _ in range(2)]
    for j, name in enumerate(('edges_part1', 'edges_part2')):
        for a, b in source[name]:
            if {a, b} <= mapping.keys() and (9 not in (a, b) or len({a, b} & guard) == 1):
                pages[j].add(edge(mapping[a], mapping[b]))
    assert list(map(len, pages)) == [27, 29]
    residual = tuple(sorted(mapping[v] for v in set(old) - guard - {9}))
    return pages, residual


def placed(pages, offset, apex):
    def label(v):
        return apex if v == 11 else offset + v
    return [set(edge(label(u), label(v)) for u, v in page) for page in pages]


def planar(edges):
    return planarity.PGraph(sorted(edges)).is_planar()


def ring_search(pages, residual, try_flips):
    arcs = [(0, 1, 0), (1, 2, 1), (2, 0, 0), (0, 3, 1), (3, 4, 0), (4, 0, 1)]
    apex = 55

    @lru_cache(maxsize=None)
    def base(flip):
        panels = [placed(pages[::(-1 if f else 1)], 11 * i, apex) for i, f in enumerate(flip)]
        return [set.union(*items) for items in zip(*panels)]

    @lru_cache(maxsize=None)
    def allow(left, right, first_flip, second_flip):
        connectors = [edge(u, v + 11) for u, v in it.product(left, right)]
        if first_flip:
            return [((1 << len(connectors)) - 1) ^ mask for mask in allow(left, right, 0, 1 - second_flip)]
        second = placed(pages[::(-1 if second_flip else 1)], 11, 22)
        pair_base = [a | b for a, b in zip(placed(pages, 0, 22), second)]
        page_patterns = []
        for selected in range(1 << len(connectors)):
            first = {e for k, e in enumerate(connectors) if selected >> k & 1}
            if not planar(pair_base[0] | first):
                continue
            if planar(pair_base[1] | (set(connectors) - first)):
                page_patterns.append(selected)
        return page_patterns

    domain = []
    for t in (2, 3, 3, 3, 3):
        domain.append([(s, tuple(v for v in residual if v not in s))
                       for s in it.combinations(residual, t)])

    def target(bags, flip):
        cross = []
        for a, b, row in arcs:
            left, right = bags[a][row], bags[b][row]
            links = [edge(11 * a + u, 11 * b + v) for u, v in it.product(left, right)]
            cross.append((links, allow(left, right, flip[a], flip[b])))
        return cross

    def seat(choices, overlay):
        if not choices:
            return overlay
        (_, links, patterns), *rest = choices
        for mask in patterns:
            sides = [{e for i, e in enumerate(links) if mask >> i & 1}]
            sides.append(set(links) - sides[0])
            updated = [a | b for a, b in zip(overlay, sides)]
            if all(planar(page) for page in updated):
                hit = seat(rest, updated)
                if hit is not None:
                    return hit
        return None

    flips = [(0, *rest) for rest in it.product((0, 1) if try_flips else (0,), repeat=4)]
    rows = 0
    pair_feasible = 0
    best_at = [[] for _ in range(len(arcs) + 1)]
    for flip, bags in it.product(flips, it.product(*domain)):
        rows += 1
        available = sum(bool(allow(bags[a][r], bags[b][r], flip[a], flip[b])) for a, b, r in arcs)
        best_at[available].append((flip, bags))
        if available != len(arcs):
            continue
        pair_feasible += 1
        cross = target(bags, flip)
        choices = sorted([(i, e, s) for i, (e, s) in enumerate(cross)], key=lambda c: len(c[2]))
        hit = seat(choices, base(flip))
        if hit is not None:
            return bags, hit, {'port_assignments': rows, 'pair_feasible': pair_feasible,
                               'page_flips': flip, 'distinct_pair_tests': allow.cache_info().currsize}

    # Find the maximum number of complete links that coexist. After that,
    # place as many individual edges of the remaining links as possible.
    best = None
    print('complete-link feasibility by number of links', list(map(len, best_at)), flush=True)
    for count in range(len(arcs) - 1, -1, -1):
        for flip, bags in it.chain.from_iterable(best_at[count:]):
            cross = target(bags, flip)
            choices = sorted([(i, e, s) for i, (e, s) in enumerate(cross) if s], key=lambda c: -len(c[1]))
            for selected in it.combinations(choices, count):
                hit = seat(sorted(selected, key=lambda c: len(c[2])), base(flip))
                if hit is None:
                    continue
                best = flip, bags, hit
                break
            if best is not None:
                break
        if best is not None:
            break
    flip, bags, hit = best
    added = set.union(*hit)
    missing = sorted(set(e for links, _ in target(bags, flip) for e in links) - added)
    for e in missing:
        for page in hit:
            if planar(page | {e}):
                page.add(e)
                break
    result = {'port_assignments': rows, 'pair_feasible': pair_feasible,
              'distinct_pair_tests': allow.cache_info().currsize, 'max_full_links': count,
              'page_flips': flip, 'pair_feasible_histogram': list(map(len, best_at)),
              'individual_edge_repair': 'one greedy pass on the first maximum complete-link placement'}
    return bags, hit, result


def package(bags, board, source_pages, result):
    z = 55
    circuits = [[0, 1, 2], [0, 3, 4]]
    starts = [0, 1]
    offsets = [11 * i for i in range(5)]
    cross = []
    for cycle, start in zip(circuits, starts):
        for index, x in enumerate(cycle):
            y = cycle[(index + 1) % len(cycle)]
            row = (start + index) % 2
            e = sorted(edge(offsets[x] + a, offsets[y] + b) for a, b in it.product(bags[x][row], bags[y][row]))
            cross.append(dict(donors=[x, y], row=row, edges=e))
    edges = set.union(*(set.union(*placed(source_pages, off, z)) for off in offsets))
    edges.update(e for link in cross for e in link['edges'])

    # Standard three-colouring of the two triangles of donor indices.
    palettes = [0, 1, 2, 1, 2]
    ten = []
    for i in palettes:
        # Relative colours in the same donor use 0..8. Choose distinct rim
        # palettes between neighbours. Since some ports are clique labels,
        # find the final word against the literal edge set below.
        ten.extend(sorted(set(range(9)) - set(range(3 * i, 3 * i + 3))) + [3 * i, 3 * i + 1, 3 * i, 3 * i + 1, 3 * i + 2])
    ten += [9]
    if not all(ten[u] != ten[v] for u, v in edges):
        ten = proper_word(56, sorted(edges), 10)
    assert ten is not None
    partial = set.union(*board)
    assert partial <= edges
    nine = proper_word(56, sorted(partial), 9)
    saved = dict(n=56, z=z, circuits=circuits, start_rows=starts,
                 bags=[[[off + v for v in side] for side in pairs] for off, pairs in zip(offsets, bags)],
                 cross=cross, edges=sorted(edges), colouring10=ten,
                 source_patch=[sorted(page) for page in source_pages],
                 pages=[sorted(page) for page in board], unplaced=sorted(edges - partial),
                 partial_colouring9=nine, rotations=[extract_page(range(56), page) for page in board],
                 search=result)
    return saved


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--flip-pages', action='store_true')
    options = parser.parse_args()
    pages, residual = donor_patch()
    bags, board, stats = ring_search(pages, residual, options.flip_pages)
    record = package(bags, board, pages, stats)
    options.output.write_text(json.dumps(record, separators=(',', ':')) + '\n')
    print(len(record['edges']), list(map(len, record['pages'])), len(record['unplaced']), stats, flush=True)
