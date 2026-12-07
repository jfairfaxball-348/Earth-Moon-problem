#!/usr/bin/env python3
"""Produce and independently replay a nine-word for each single-edge deletion."""

import argparse
import json
from pathlib import Path

from pysat.solvers import Solver

from repair import colouring, word_from
from verify import agent_a_overlaps, proper


def instances():
    originals, native = agent_a_overlaps()
    for z, b in zip(originals, native, strict=True):
        yield z['original_labels'], set(map(tuple, b['target']['edges']))


def generate():
    rows = []
    for pair, E in instances():
        edges = sorted(E)
        clauses, gate = colouring(33, E, 9, optional=edges)
        with Solver(name='cadical195', bootstrap_with=clauses) as sat:
            words = []
            for missing in edges:
                assert sat.solve(assumptions=[gate[f] if f != missing else -gate[f] for f in edges])
                word = word_from(sat.get_model(), 33, 9)
                words.append(''.join(map(str, word)))
            rows.append(dict(original_labels=pair, edges=edges, words=words))
    return rows


def replay(rows):
    count = 0
    for (pair, E), r in zip(instances(), rows, strict=True):
        assert pair == r['original_labels'] and sorted(E) == list(map(tuple, r['edges']))
        for f, colour in zip(sorted(E), r['words'], strict=True):
            proper(33, E - {f}, colour, 9)
            count += 1
    print(count, 'single-edge-deletion nine-words verified')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('path', type=Path)
    p.add_argument('--generate', action='store_true')
    a = p.parse_args()
    if a.generate:
        a.path.write_text(json.dumps(generate(), separators=(',', ':')) + '\n')
    replay(json.loads(a.path.read_text()))
