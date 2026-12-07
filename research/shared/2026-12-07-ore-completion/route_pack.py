#!/usr/bin/env python3
"""Augment a seed while preserving its required exterior separations."""

import argparse
from functools import lru_cache
import json
from pathlib import Path

import networkx as nx

from route import edge, forbidden_paths
from transfer import Drawing, search


def path(G, a, b):
    if a not in G or b not in G:
        return []
    try:
        sequence = nx.shortest_path(G, a, b)
    except nx.NetworkXNoPath:
        return []
    return [edge(x, y) for x, y in zip(sequence, sequence[1:])]


class RoutedDrawing(Drawing):
    def __init__(self, q):
        super().__init__(q['edges'], q['pages'])
        G = nx.Graph(self.edges)
        static = [(a, b, self.mask(E)) for a, b, _, E in forbidden_paths(G)]
        self.cuts = [list(static), list(static)]
        self.selected = []
        for i, ((a, ends), donor) in enumerate(zip(q['covered'], q['donors'], strict=True)):
            # Use the isolate for group zero and the leaf for group one.
            side = 1 - i
            excluded = set(donor['mapping'].values())
            exterior = self.mask(f for f in self.edges if not set(f) & excluded)
            for b in ends:
                self.cuts[side].append((a, b, exterior))
                self.selected.append((side, a, b))
        assert not any(self.page_obstruction(j, p) for j, p in enumerate(self.pages))

    @lru_cache(maxsize=250000)
    def path_obstruction(self, a, b, edges):
        return self.mask(path(nx.Graph(self.unpack(edges)), a, b))

    @lru_cache(maxsize=100000)
    def page_obstruction(self, page, bits):
        hit = self.obstruction(bits)
        if hit:
            return hit
        for a, b, exterior in self.cuts[page]:
            if hit := self.path_obstruction(a, b, bits & exterior):
                return hit
        return 0


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--budget', type=int, default=3)
    p.add_argument('--limit', type=int, default=12000)
    args = p.parse_args()
    fixture = json.loads(args.input.read_text())
    drawing = RoutedDrawing(fixture)
    result = search(fixture, args.budget, args.limit, drawing=drawing)
    result['fixed_separations'] = drawing.selected
    args.output.write_text(json.dumps(result, separators=(',', ':')) + '\n')
    print('with all exterior cuts:', list(map(len, result['pages'])), len(result['unplaced']), 'open', flush=True)
