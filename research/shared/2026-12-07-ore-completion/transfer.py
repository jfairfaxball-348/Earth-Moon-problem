#!/usr/bin/env python3
"""Bounded simultaneous page transfers around a literal planar restriction."""

import argparse
from functools import lru_cache
import json
from pathlib import Path

import planarity


def indices(bits):
    while bits:
        bit = bits & -bits
        yield bit.bit_length() - 1
        bits ^= bit


class Drawing:
    def __init__(self, edges, pages):
        self.edges = tuple(sorted(map(tuple, edges)))
        self.edge_index = {edge: i for i, edge in enumerate(self.edges)}
        self.full = (1 << len(self.edges)) - 1
        self.pages = tuple(self.mask(p) for p in pages)
        assert not self.pages[0] & self.pages[1]
        assert not any(self.obstruction(p) for p in self.pages)

    def mask(self, edges):
        return sum(1 << self.edge_index[tuple(sorted(f))] for f in edges)

    def unpack(self, bits):
        return [self.edges[i] for i in indices(bits)]

    @lru_cache(maxsize=100000)
    def obstruction(self, bits):
        if bits.bit_count() < 9:
            return 0
        graph = planarity.PGraph(self.unpack(bits))
        if graph.is_planar():
            return 0
        return self.mask(graph.kuratowski_edges())

    def page_obstruction(self, page, bits):
        return self.obstruction(bits)

    def extend(self, pages, edge_index, page, budget, node_limit):
        added = 1 << edge_index
        mutable = pages[0] | pages[1]
        assert not added & mutable
        initial = list(pages)
        initial[page] |= added
        visited = set()

        def visit(flipped):
            if flipped in visited or len(visited) >= node_limit:
                return None
            visited.add(flipped)
            state = (initial[0] ^ flipped, initial[1] ^ flipped)
            obstructions = [hit for j, p in enumerate(state) if (hit := self.page_obstruction(j, p))]
            if not obstructions:
                return flipped
            if flipped.bit_count() == budget:
                return None
            eligible = mutable & ~flipped
            options = min((hit & eligible for hit in obstructions), key=int.bit_count)
            for i in indices(options):
                answer = visit(flipped | (1 << i))
                if answer is not None:
                    return answer
            return None

        result = visit(0)
        if result is None:
            return ('limit' if len(visited) >= node_limit else 'exhausted'), len(visited), None
        return 'augmented', len(visited), (initial[0] ^ result, initial[1] ^ result)


def search(fixture, budget, node_limit, drawing=None):
    if drawing is None:
        drawing = Drawing(fixture['edges'], fixture['pages'])
    pages = drawing.pages
    passes = []
    while True:
        transcript = []
        initial_pages = pages
        for i in indices(drawing.full ^ (pages[0] | pages[1])):
            for page in range(2):
                status, states, augmented = drawing.extend(pages, i, page, budget, node_limit)
                row = dict(edge=drawing.edges[i], page=page, status=status, states=states)
                transcript.append(row)
                if augmented is not None:
                    added = 1 << i
                    row['transferred'] = drawing.unpack((pages[0] ^ augmented[0]) & ~added)
                    pages = augmented
                    print('seated', drawing.edges[i], 'after', len(row['transferred']), 'transfers', flush=True)
                    break
            if pages != initial_pages:
                break
        passes.append(transcript)
        if pages == initial_pages:
            break
    return dict(n=fixture['n'], edges=fixture['edges'], pages=[drawing.unpack(p) for p in pages],
                unplaced=drawing.unpack(drawing.full ^ (pages[0] | pages[1])),
                transfer_budget=budget, node_limit=node_limit, passes=passes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('fixture', type=Path)
    parser.add_argument('out', type=Path)
    parser.add_argument('--budget', type=int, default=4)
    parser.add_argument('--limit', type=int, default=60000)
    args = parser.parse_args()
    result = search(json.loads(args.fixture.read_text()), args.budget, args.limit)
    args.out.write_text(json.dumps(result, separators=(',', ':')) + '\n')
    print([len(p) for p in result['pages']], 'unplaced', len(result['unplaced']),
          'total visited', sum(r['states'] for sweep in result['passes'] for r in sweep), flush=True)


if __name__ == '__main__':
    main()
