#!/usr/bin/env python3
"""Replace a dense choice link by an alternating three-link relay."""

import argparse
import itertools as it
import json
from functools import lru_cache
from pathlib import Path

from construct import edge, proper_word
from search_capsule import extract_page
from seat_ring import donor_patch, placed, planar


def check_apertures():
    (blue, red), residual = donor_patch()
    private_red = red - {f for f in red if 11 in f}
    reports = []
    for forward, backward in ((1, 0), (1, 1), (2, 1), (2, 2)):
        legal = []
        for A in map(set, it.combinations(sorted(blue), forward)):
            for B in map(set, it.combinations(sorted(private_red), backward)):
                left, right = blue - A | B, red - B | A
                if not (planar(right) and planar(left)):
                    continue
                face_ports = [ports for ports in it.combinations(residual, 3)
                              if not set(it.combinations(ports, 2)) <= left
                              and planar(left | {edge(v, 11) for v in ports})]
                red_ports = [v for v in residual if planar(right | {edge(v, 11)})]
                legal.append(dict(blue_to_red=sorted(A), red_to_blue=sorted(B),
                                  blue_face_ports=face_ports, red_guard_cofacial=red_ports))
        reports.append(dict(forward=forward, backward=backward, legal=legal))
    return reports


def run(output):
    source, residual = donor_patch()
    donor = set.union(*source)
    # Restoring one of the two single spokes previously present in the source
    # drawing leaves two possible 4-residual relay patches. The spoke is on
    # the first page, where z had been isolated.
    relay_anchors = (4, 6)
    circuits = [[0, 1, 2], [0, 3, 5, 6, 4]]
    starts = [0, 1]
    arcs = [(a, cycle[(k + 1) % len(cycle)], (k + start) % 2)
            for cycle, start in zip(circuits, starts) for k, a in enumerate(cycle)]
    apex = 77

    @lru_cache(maxsize=None)
    def local(anchor, flip):
        pages = [set(p) for p in source]
        if anchor is not None:
            pages[0].add(edge(anchor, 11))
            assert planar(pages[0])
        return pages[::-1] if flip else pages

    def choices(node):
        anchors = relay_anchors if node >= 5 else (None,)
        t = 2 if node in (0, 5, 6) else 3
        for anchor in anchors:
            R = set(residual) - {anchor}
            for left in it.combinations(sorted(R), t):
                right = tuple(sorted(R - set(left)))
                if any(len(group) == 2 and group not in donor for group in (left, right)):
                    continue
                for flip in ((0,) if node == 0 else (0, 1)):
                    yield anchor, flip, left, right

    domains = [tuple(choices(i)) for i in range(7)]

    @lru_cache(maxsize=None)
    def allow(a, b, left, right):
        # Reuse pair results across different nodes and circuits.
        A, B = (placed(local(*kind), offset, 22) for kind, offset in ((a, 0), (b, 11)))
        base = [u | v for u, v in zip(A, B)]
        cross = [edge(x, 11 + y) for x, y in it.product(left, right)]
        masks = []
        for mask in range(1 << len(cross)):
            first = {e for j, e in enumerate(cross) if mask >> j & 1}
            if planar(base[0] | first) and planar(base[1] | (set(cross) - first)):
                masks.append(mask)
        return masks

    relations = []
    for i, j, r in arcs:
        table = {}
        for a, b in it.product(domains[i], domains[j]):
            patterns = allow(a[:2], b[:2], a[2 + r], b[2 + r])
            if patterns:
                table[a, b] = patterns
        relations.append(table)
    print('relay domain sizes', list(map(len, domains)), 'pair tables', list(map(len, relations)), flush=True)

    def solve_domains(indices):
        constraints = [set() for _ in domains]
        for k in indices:
            i, j, _ = arcs[k]
            constraints[i].add(k)
            constraints[j].add(k)

        def visit(partial, domains_left):
            if not domains_left:
                yield [partial[i] for i in range(7)]
                return
            i = min(domains_left, key=lambda j: (len(domains_left[j]), -len(constraints[j])))
            queue = {j: samples for j, samples in domains_left.items() if j != i}
            for val in domains_left[i]:
                reduced = dict(queue)
                for k in constraints[i]:
                    u, v, _ = arcs[k]
                    if u == i and v in reduced:
                        reduced[v] = [x for x in reduced[v] if (val, x) in relations[k]]
                    elif v == i and u in reduced:
                        reduced[u] = [x for x in reduced[u] if (x, val) in relations[k]]
                if all(reduced.values()):
                    yield from visit({**partial, i: val}, reduced)
        # A module with no chosen links meets the existing pages at z only.
        # Its internal choices cannot affect planarity of these links.
        active = {i: scope if constraints[i] else scope[:1] for i, scope in enumerate(domains)}
        return visit({}, active)

    def cross_edges(values, k):
        a, b, r = arcs[k]
        return [edge(11 * a + u, 11 * b + v) for u, v in it.product(values[a][2 + r], values[b][2 + r])]

    def embed(indices, values):
        panels = [placed(local(*sample[:2]), 11 * i, apex) for i, sample in enumerate(values)]
        initial = [set.union(*p) for p in zip(*panels)]
        choices = []
        for k in indices:
            a, b, _ = arcs[k]
            choices.append((cross_edges(values, k), relations[k][values[a], values[b]]))
        choices.sort(key=lambda row: len(row[1]))

        def place(index, current):
            if index == len(choices):
                return current
            cross, masks = choices[index]
            for mask in masks:
                first = {edge for j, edge in enumerate(cross) if mask >> j & 1}
                a, b = current[0] | first, current[1] | (set(cross) - first)
                if planar(a) and planar(b):
                    result = place(index + 1, (a, b))
                    if result:
                        return result
            return None
        return initial, place(0, initial)

    visits = 0
    answer = None
    for count in range(len(arcs), -1, -1):
        for indices in it.combinations(range(len(arcs)), count):
            if any(not relations[k] for k in indices):
                continue
            for values in solve_domains(indices):
                visits += 1
                initial, result = embed(indices, values)
                if result is not None:
                    answer = values, initial, result
                    break
            if answer is not None:
                break
        if answer is not None:
            break
    values, initial, result = answer
    exact = set.union(*initial)
    cross = []
    for k, (a, b, row) in enumerate(arcs):
        links = sorted(cross_edges(values, k))
        exact.update(links)
        cross.append(dict(donors=[a, b], row=row, edges=links))
    current = set.union(*result)
    for link in sorted(exact - current):
        for page in result:
            if planar(page | {link}):
                page.add(link)
                break
    drawn = set.union(*result)
    ten = proper_word(78, sorted(exact), 10)
    assert ten is not None
    nine = proper_word(78, sorted(drawn), 9)
    q = dict(n=78, z=apex, circuits=circuits, start_rows=starts,
             bags=[[[11 * i + v for v in group] for group in x[2:]] for i, x in enumerate(values)],
             cross=cross, edges=sorted(exact), colouring10=ten, pages=[sorted(p) for p in result],
             unplaced=sorted(exact - drawn), partial_colouring9=nine,
             rotations=[extract_page(range(78), p) for p in result],
             source_patch=[sorted(p) for p in source], selected_panels=values,
             search=dict(pair_cache=allow.cache_info().currsize, domains=list(map(len, domains)),
                         relations=list(map(len, relations)), max_full_links=count, full_links=indices, visits=visits))
    output.write_text(json.dumps(q, separators=(',', ':')) + '\n')
    print(len(exact), list(map(len, result)), len(q['unplaced']), q['search'], flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--apertures', action='store_true')
    config = parser.parse_args()
    if config.apertures:
        reports = check_apertures()
        config.output.write_text(json.dumps(reports, separators=(',', ':')) + '\n')
        print([(r['forward'], r['backward'], len(r['legal'])) for r in reports])
    else:
        run(config.output)
