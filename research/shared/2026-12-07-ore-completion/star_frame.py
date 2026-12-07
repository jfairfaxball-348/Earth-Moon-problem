#!/usr/bin/env python3
"""Pack the Ore frame with a real terminal isolated on one page."""

import argparse
import itertools
import json
from pathlib import Path
import random
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / '2026-12-07-ore-seam-geometry'))
from panels import planar_rotations, right
from transfer import Drawing, indices


def pack(seed, seconds, arm_size, initial, goal, leaf=None):
    generator = random.Random(seed)
    frame = right(arm_size)
    drawing = Drawing(frame['edges'], [set(), set()])
    star = drawing.mask(f for f in frame['edges'] if 1 in f)
    inner = drawing.full ^ star
    required_edges = {(0, 1)} if leaf is None else {(0, 1), (0, leaf)}
    required = drawing.mask(required_edges)
    owner = [[], []]
    for i, e in enumerate(drawing.edges):
        if e in required_edges or (1 in e and leaf not in e):
            owner[0].append(i)
        elif leaf is not None and leaf in e and 1 not in e:
            owner[1].append(i)
        elif 1 not in e:
            owner[0].append(i)
            owner[1].append(i)
    allowed = [sum(1 << i for i in layer) for layer in owner]

    def quality(a, b):
        used = a | b
        return (used & inner).bit_count(), (used & required) == required, (used & star).bit_count()

    def sides(bit):
        return [j for j in ((0, 1) if generator.randrange(2) else (1, 0)) if bit & allowed[j]]

    primary = [drawing.mask(tuple(f) for f in p if tuple(f) in drawing.edge_index) & mask
               for p, mask in zip(initial['pages'], allowed)]
    assert not any(drawing.obstruction(p) for p in primary)
    best = tuple(primary)
    start = time.monotonic()
    visited = 0
    for restart in itertools.count():
        if time.monotonic() - start > seconds:
            break
        P = list(primary if not restart % 6 else best)
        for j in range(2):
            if restart % 6:
                present = list(indices(P[j]))
                for i in generator.sample(present, min(len(present), 1 + restart % 5)):
                    P[j] ^= 1 << i
        missing = list(indices(drawing.full ^ (P[0] | P[1])))
        generator.shuffle(missing)
        missing.sort(key=lambda i: ((1 << i) & star != 0, (1 << i) & required == 0))
        for i in missing:
            bit = 1 << i
            for j in sides(bit):
                if not drawing.obstruction(P[j] | bit):
                    P[j] |= bit
                    break
        seen = {tuple(P)}
        for _ in range(140):
            visited += 1
            if quality(*P) > quality(*best):
                best = tuple(P)
                print(seed, arm_size, 'placed core/star', quality(*best), 'after', visited, flush=True)
            if quality(*best) >= (inner.bit_count(), True, goal) or time.monotonic() - start > seconds:
                break
            options = []
            missing = list(indices(drawing.full ^ (P[0] | P[1])))
            generator.shuffle(missing)
            for i in missing:
                new = 1 << i
                for j in sides(new):
                    add = P[j] | new
                    hit = drawing.obstruction(add)
                    if not hit:
                        Q = P.copy()
                        Q[j] = add
                        options.append((quality(*Q), generator.random(), Q))
                        continue
                    for k in indices(hit & P[j]):
                        old = 1 << k
                        if drawing.obstruction(add ^ old):
                            continue
                        Q = P.copy()
                        Q[j] = add ^ old
                        if allowed[1-j] & old and not drawing.obstruction(P[1-j] | old):
                            Q[1-j] |= old
                        if tuple(Q) in seen:
                            continue
                        options.append((quality(*Q), generator.random(), Q))
            if not options:
                break
            _, _, P = max(options)
            seen.add(tuple(P))
        if quality(*best) >= (inner.bit_count(), True, goal):
            break
    pages = list(map(drawing.unpack, best))
    return dict(n=frame['n'], case='right', arm_size=arm_size, seed=seed, star_terminal=1, leaf=leaf,
                pages=pages, missing=drawing.unpack(drawing.full ^ (best[0] | best[1])),
                rotations=planar_rotations(frame['n'], pages), visited=visited, restarts=restart+1)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('initial', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--seed', type=int, default=11)
    p.add_argument('--seconds', type=float, default=45)
    p.add_argument('--arm-size', type=int, default=1)
    p.add_argument('--goal', type=int, default=12)
    p.add_argument('--leaf', type=int)
    args = p.parse_args()
    result = pack(args.seed, args.seconds, args.arm_size, json.loads(args.initial.read_text()), args.goal, args.leaf)
    args.output.write_text(json.dumps(result, separators=(',', ':')) + '\n')
    print('page lengths', list(map(len, result['pages'])), 'missing', result['missing'], flush=True)


if __name__ == '__main__':
    main()
