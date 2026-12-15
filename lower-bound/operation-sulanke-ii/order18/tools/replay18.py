#!/usr/bin/env python3
"""Replay the order-18 refutations from a results file.

Usage: replay18.py CANDIDATES.g6 RESULTS.jsonl[.gz] [--slack S] [--every K]
                   [--workers W]

1. Coverage: every candidate with slack s = e(H) - 57 equal to S (all
   candidates if --slack is omitted) has exactly one result line, with verdict
   NONBIPLANAR.
2. Proofs: for every K-th such line (K = 1 replays everything), rebuild the
   DIMACS file from the graph6 string and the recorded cuts (certify.build_cnf),
   solve it with the pinned CaDiCaL writing a DRAT proof, and check that proof
   with drat-trim.  Exit status 0 only if all checks pass.
"""
import argparse
import gzip
import json
import multiprocessing as mp
import os
import sys
import tempfile

import networkx as nx

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import certify as C  # noqa: E402


def job(args):
    g6, cuts, work = args
    return C.certify(g6, cuts, work)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cands')
    ap.add_argument('results')
    ap.add_argument('--slack', type=int)
    ap.add_argument('--every', type=int, default=1)
    ap.add_argument('--workers', type=int, default=os.cpu_count() or 1)
    a = ap.parse_args()

    want = []
    for line in open(a.cands):
        g6 = line.strip()
        if not g6:
            continue
        s = nx.from_graph6_bytes(g6.encode()).number_of_edges() - 57
        if a.slack is None or s == a.slack:
            want.append(g6)
    op = gzip.open if a.results.endswith('.gz') else open
    res = {}
    dup = 0
    with op(a.results, 'rt') as f:
        for line in f:
            r = json.loads(line)
            if r['g6'] in res:
                dup += 1
            res[r['g6']] = r
    missing = [g for g in want if g not in res]
    bad = [g for g in want if g in res and res[g]['verdict'] != 'NONBIPLANAR']
    print(f'candidates {len(want)}; results {len(res)} (duplicates {dup}); '
          f'missing {len(missing)}; not NONBIPLANAR {len(bad)}', flush=True)
    todo = [(g, res[g].get('cuts', []), None) for g in want[::a.every] if g in res]
    work = tempfile.mkdtemp(prefix='replay18_')
    todo = [(g, c, work) for g, c, _ in todo]
    ok = fail = 0
    with mp.Pool(a.workers) as pool:
        for i, out in enumerate(pool.imap_unordered(job, todo), 1):
            if out['cadical'] == 'UNSAT' and out['drat'] == 'VERIFIED':
                ok += 1
            else:
                fail += 1
                print('FAIL', json.dumps(out), flush=True)
            if i % 200 == 0:
                print(f'{i}/{len(todo)} replayed, {fail} failures', flush=True)
    print(f'replayed {len(todo)}: verified {ok}, failed {fail}', flush=True)
    sys.exit(0 if not missing and not bad and not fail else 1)


if __name__ == '__main__':
    main()
