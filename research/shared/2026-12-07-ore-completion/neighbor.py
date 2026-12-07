#!/usr/bin/env python3
"""Check optional chords after every legal single transfer of a drawn edge."""

import argparse
import itertools as it
import json
from pathlib import Path

from augment import plan, proper_word, solve


def search(q, seconds):
    n = q['n']
    pages = [set(map(tuple, p)) for p in q['pages']]
    drawn = set.union(*pages)
    unplaced = sorted(set(it.combinations(range(n), 2)) - drawn)
    results = []
    for j, P in enumerate(pages):
        for e in sorted(P):
            if not plan(pages[1-j] | {e}):
                continue
            changed = [p.copy() for p in pages]
            changed[j].remove(e)
            changed[1-j].add(e)
            menu = [{f for f in unplaced if plan(p | {f})} for p in changed]
            candidate = set.union(*menu) | drawn
            word = proper_word(n, candidate, 9)
            result = dict(source_page=j, transfer=e, menu_sizes=list(map(len, menu)))
            if word is not None:
                result.update(conclusion='all menus nine', word=word)
            else:
                change = {**q, 'pages': [sorted(p) for p in changed]}
                run = solve(change, seconds, sparse=True)
                result.update(conclusion=run['conclusion'], models=run['models'],
                              colour_cuts=sum('word' in c for c in run.get('cuts', [])))
                if run['conclusion'] in ('witness', 'exhausted'):
                    result.update(certificate=run)
            results.append(result)
            print(j, e, result['conclusion'], result.get('models', ''), flush=True)
            if result['conclusion'] == 'witness':
                return results
    return results


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('fixture', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--seconds', type=float, default=8, help='time for each surviving chord menu')
    args = parser.parse_args()
    q = json.loads(args.fixture.read_text())
    result = search(q, args.seconds)
    args.output.write_text(json.dumps(dict(n=q['n'], pages=q['pages'], transfers=result), separators=(',', ':')) + '\n')
    print(len(result), 'legal one-edge transfers', flush=True)
