#!/usr/bin/env python3
"""Glue the actual guarded donors and fit complete literal fans where possible."""

import argparse
import json
from pathlib import Path

from construct import edge, proper_word
from search_capsule import extract_page
from seat_ring import planar


def translated(pages, mapping, apex):
    M = [*mapping, apex]
    return [{edge(M[u], M[v]) for u, v in p} for p in pages]


def fan_options(page, links):
    found = []

    def visit(start, selected, current):
        found.append((selected, current))
        for i in range(start, len(links)):
            contact = links[i]
            next_page = current | {contact}
            if planar(next_page):
                visit(i + 1, selected | (1 << i), next_page)

    visit(0, 0, page)
    return found


def maximize_fan(pages, links):
    d = [fan_options(page, links) for page in pages]
    score, x, y = max(((a | b).bit_count(), a, b) for a, _ in d[0] for b, _ in d[1] if not a & b)
    placed = [{f for i, f in enumerate(links) if (chosen >> i) & 1} for chosen in (x, y)]
    return score, placed, list(map(len, d))


def run(q):
    h, z = q['hinge'], q['z']
    root = [set(map(tuple, p)) for p in q['central_pages']['pages']]
    assert z == 21 and q['central_residuals'] == q['leaf_residuals']
    boards = []
    candidates = []
    shared_edge = edge(h, z)
    for leaf in q['leaves']:
        u = leaf['contact']
        links = sorted(edge(u, leaf['mapping'][i]) for i in q['leaf_residuals'])
        board = translated(root, leaf['mapping'], z)
        flipped = [board[1], board[0] - {shared_edge}]
        options = []
        for orientation, template in enumerate((board, flipped)):
            pair = [a | b for a, b in zip(root, template)]
            assert all(planar(p) for p in pair)
            size, _, counts = maximize_fan(pair, links)
            options.append((size, -orientation, counts, template))
        score, neg_flip, counts, winner = max(options, key=lambda x: x[:2])
        boards.append(winner)
        candidates.append((u, links, score, -neg_flip, counts, [option[0] for option in options]))
    baseline = [set.union(p, *(board[j] for board in boards)) for j, p in enumerate(root)]
    assert all(planar(p) for p in baseline) and not baseline[0] & baseline[1]
    result = [set(p) for p in baseline]
    outcome = []
    for u, links, pair_max, flipped, pair_counts, maxima in candidates:
        placed, winner, final_counts = maximize_fan(result, links)
        result = [a | b for a, b in zip(result, winner)]
        outcome.append(dict(contact=u, required=len(links), best_in_pair=pair_max,
                            seated=placed, flipped=flipped, maxima_by_flip=maxima,
                            pair_options=pair_counts, current_options=final_counts))
    drawn = set.union(*result)
    needed = set(map(tuple, q['edges'])) - drawn
    assert drawn <= set(map(tuple, q['edges'])) and not result[0] & result[1]
    record = dict(n=q['n'], h=h, z=z, pages=[sorted(p) for p in result],
                  unplaced=sorted(needed), rotations=[extract_page(range(q['n']), p) for p in result],
                  colouring9=proper_word(q['n'], sorted(drawn), 9), fan_counts=outcome)
    print(list(map(len, baseline)), list(map(len, result)), len(needed),
          [v['best_in_pair'] for v in outcome], [v['seated'] for v in outcome])
    return record


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', type=Path)
    parser.add_argument('output', type=Path)
    settings = parser.parse_args()
    result = run(json.loads(settings.target.read_text()))
    settings.output.write_text(json.dumps(result, separators=(',', ':')) + '\n')
