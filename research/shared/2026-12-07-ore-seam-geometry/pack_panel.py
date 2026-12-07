#!/usr/bin/env python3
"""Find a large literal subgraph of a panel using alternating edge moves."""

import argparse
from functools import lru_cache
import itertools as it
import json
from pathlib import Path
import random
import time

import planarity

from panels import WINGS, at, edge, planar_rotations, right, side


def starting_right(n):
    m = {29: 160, 34: 185}[n]
    q = at(WINGS / f'wing-{n}-{m}.json.gz.b64')['lift']
    M = q['quotient_map']
    l, g = q['target']['left_donor_order'], q['target']['guard']
    R = {g: 0, **{v: i for i, v in enumerate(range(l, n), 1)}}
    return [{edge(R[M[u]], R[M[v]]) for u, v in q[f'edges_part{j}'] if M[u] in R and M[v] in R}
            for j in (1, 2)]


def run(args):
    rng = random.Random(args.seed)
    fixture = json.loads(args.fixture.read_text()) if args.fixture else None
    target = ((right(args.arm_size) if args.case == 'right' else side(args.arm_size)) if fixture is None
              else {'n': fixture['n'], 'edges': set(map(tuple, fixture['edges']))})
    labels = target['n']
    muted = set(args.omit_vertex)
    E = sorted(f for f in target['edges'] if not (set(f) & muted))
    index = {f: i for i, f in enumerate(E)}
    full = (1 << len(E)) - 1
    max_edges = 3 * labels - 6

    def mask(edges):
        return sum(1 << index[f] for f in edges)

    def unpack(value):
        result = []
        while value:
            lowest = value & -value
            result.append(E[lowest.bit_length() - 1])
            value ^= lowest
        return result

    @lru_cache(maxsize=180000)
    def obstruction(value):
        probe = planarity.PGraph(unpack(value))
        return 0 if probe.is_planar() else mask(edge(*f) for f in probe.kuratowski_edges())

    best = (0, 0)
    total_walks = 0
    elapsed = time.monotonic
    start = elapsed()

    def seed(round_no):
        if fixture is not None and round_no == 0:
            P = [mask(map(tuple, v)) for v in fixture['pages']]
        elif fixture is None and args.case == 'right' and args.arm_size == 1 and round_no % 5 in (0, 1):
            P = [mask(A & index.keys()) for A in starting_right((29, 34)[round_no % 5])]
            for j in (0, 1):
                while hit := obstruction(P[j]):
                    P[j] ^= 1 << index[rng.choice(unpack(hit))]
        elif any(best) and (fixture is not None or round_no % 4):
            P = list(best)
            for j in (0, 1):
                for f in rng.sample(unpack(P[j]), min(2 + round_no % 5, P[j].bit_count())):
                    P[j] ^= 1 << index[f]
        else:
            P = [0, 0]
        missing = unpack(full ^ (P[0] | P[1]))
        rng.shuffle(missing)
        for f in missing:
            bit = 1 << index[f]
            for j in (0, 1) if rng.randrange(2) else (1, 0):
                if P[j].bit_count() < max_edges and not obstruction(P[j] | bit):
                    P[j] |= bit
                    break
        return P

    def moves(P):
        missing = unpack(full ^ (P[0] | P[1]))
        rng.shuffle(missing)
        for f in missing:
            fresh = 1 << index[f]
            for j in (0, 1) if rng.randrange(2) else (1, 0):
                joined = P[j] | fresh
                hit = obstruction(joined)
                if not hit:
                    Q = list(P)
                    Q[j] = joined
                    yield 1, Q
                    continue
                displaced = unpack(hit & ~fresh)
                rng.shuffle(displaced)
                for e0 in displaced:
                    bit = 1 << index[e0]
                    alternative = joined ^ bit
                    if obstruction(alternative):
                        continue
                    Q = list(P)
                    Q[j] = alternative
                    Q[1 - j] |= bit
                    if not obstruction(Q[1 - j]):
                        yield 1, Q
                    else:
                        Q[1 - j] ^= bit
                        yield 0, Q

    def consider(P):
        nonlocal best
        quality = sum(v.bit_count() for v in P)
        if quality > sum(v.bit_count() for v in best):
            best = tuple(P)
            print(args.case, 'placed', quality, 'of', len(E), 'on', [v.bit_count() for v in P],
                  'steps', total_walks, flush=True)
        return quality >= len(E) - args.stop_missing

    for round_no in it.count():
        if elapsed() - start > args.seconds:
            break
        P = seed(round_no)
        if consider(P):
            break
        seen = {tuple(P)}
        for _ in range(160):
            if elapsed() - start > args.seconds:
                break
            total_walks += 1
            chosen = None
            for gain, Q in moves(P):
                if tuple(Q) in seen or tuple(Q[::-1]) in seen:
                    continue
                if chosen is None or gain:
                    chosen = Q
                if gain:
                    break
            if chosen is None:
                break
            P = chosen
            seen.add(tuple(P))
            if consider(P):
                break
        if sum(v.bit_count() for v in best) >= len(E) - args.stop_missing:
            break
    pages = [unpack(x) for x in best]
    q = dict(n=labels, case=args.case, arm_size=args.arm_size, seed=args.seed, rounds=round_no + 1,
             moves=total_walks, omit_vertex=args.omit_vertex, pages=pages,
             missing=unpack(full ^ (best[0] | best[1])),
             rotations=planar_rotations(labels, pages), oracle=obstruction.cache_info()._asdict())
    args.output.write_text(json.dumps(q, separators=(',', ':')) + '\n')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('case', choices=('right', 'side'))
    p.add_argument('output', type=Path)
    p.add_argument('--arm-size', type=int, default=1)
    p.add_argument('--seed', type=int, default=1)
    p.add_argument('--seconds', type=float, default=30)
    p.add_argument('--stop-missing', type=int, default=1)
    p.add_argument('--omit-vertex', type=int, action='append', default=[])
    p.add_argument('--fixture', type=Path, help='use a literal target and its actual partial pages')
    run(p.parse_args())
