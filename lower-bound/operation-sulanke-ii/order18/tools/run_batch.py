#!/usr/bin/env python3
"""Decide biplanarity of complements of candidate graphs, with DRAT checks.

Usage: run_batch.py CANDIDATES.g6 RESULTS.jsonl [--workers 4] [--solve-limit S]
                    [--cegar-limit S] [--max-wall S]

For each candidate H (graph6), G = complement(H):
  1. build the facedec3 CNF (no cuts), solve with native CaDiCaL writing a DRAT
     proof (wall limit --solve-limit); if UNSAT, check the proof with drat-trim;
  2. if that CNF is SAT, run the lazy-cut loop (facedec3.decide); a genuine
     model is a biplanar witness (recorded with both layers); an UNSAT verdict
     is re-solved with its cuts by CaDiCaL + drat-trim (certify.py).
Results are appended as JSON lines; candidates already present are skipped,
so the run is resumable.  Nothing is claimed for TIMEOUT lines.
"""
import argparse
import json
import multiprocessing as mp
import os
import subprocess
import sys
import time

import networkx as nx

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import facedec3 as F  # noqa: E402
import certify as C  # noqa: E402

WORK = os.environ.get('EM_WORK', os.path.join(__import__('tempfile').gettempdir(), 'em_order18_work'))


def drat_base(g6, solve_limit):
    os.makedirs(WORK, exist_ok=True)
    tag = f'{os.getpid()}_{abs(hash(g6))}'
    cnf = os.path.join(WORK, tag + '.cnf')
    drat = os.path.join(WORK, tag + '.drat')
    cls, maxvar = C.build_cnf(g6, [])
    C.write_dimacs(cnf, cls, maxvar)
    t = time.time()
    try:
        r = subprocess.run([os.path.join(C.NATIVE, 'cadical'), '-q', '--no-binary', cnf, drat],
                           capture_output=True, text=True, timeout=solve_limit)
        rc = r.returncode
    except subprocess.TimeoutExpired:
        rc = None
    ts = time.time() - t
    res = {10: 'SAT', 20: 'UNSAT'}.get(rc, 'TIMEOUT')
    drt = None
    if res == 'UNSAT':
        r2 = subprocess.run([os.path.join(C.NATIVE, 'drat-trim'), cnf, drat, '-t', '20000'],
                            capture_output=True, text=True)
        drt = 'VERIFIED' if 's VERIFIED' in r2.stdout else 'FAILED'
    for p in (cnf, drat):
        if os.path.exists(p):
            os.remove(p)
    return res, drt, ts, len(cls), maxvar


def work(args):
    g6, solve_limit, cegar_limit = args
    t0 = time.time()
    H = nx.from_graph6_bytes(g6.encode())
    s = H.number_of_edges() - 57
    out = {'g6': g6, 's': s}
    res, drt, ts, ncl, nv = drat_base(g6, solve_limit)
    out.update({'base': res, 'clauses': ncl, 'vars': nv, 'base_secs': round(ts, 2)})
    if res == 'UNSAT':
        out.update({'verdict': 'NONBIPLANAR' if drt == 'VERIFIED' else 'UNCHECKED', 'drat': drt, 'cuts': []})
    elif res == 'SAT':
        n, ge = F.complement_edges(H)
        r, cuts, layers = F.decide(n, ge, time_limit=cegar_limit)
        cuts = [list(c) for c in cuts]
        out['cuts'] = cuts
        if r == 'SAT':
            out.update({'verdict': 'BIPLANAR', 'layers': layers})
        elif r == 'UNSAT':
            c = C.certify(g6, cuts, WORK)
            out.update({'verdict': 'NONBIPLANAR' if c['drat'] == 'VERIFIED' else 'UNCHECKED',
                        'drat': c['drat'], 'cert_solve_secs': c['solve_secs']})
        else:
            out.update({'verdict': 'TIMEOUT'})
    else:
        out.update({'verdict': 'TIMEOUT'})
    out['secs'] = round(time.time() - t0, 2)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cands')
    ap.add_argument('results')
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--solve-limit', type=float, default=120)
    ap.add_argument('--cegar-limit', type=float, default=300)
    ap.add_argument('--max-wall', type=float, default=1700)
    a = ap.parse_args()
    done = set()
    if os.path.exists(a.results):
        for line in open(a.results):
            try:
                done.add(json.loads(line)['g6'])
            except Exception:
                pass
    todo = [l.strip() for l in open(a.cands) if l.strip() and l.strip() not in done]
    print(f'{len(done)} done, {len(todo)} to do', file=sys.stderr, flush=True)
    t0 = time.time()
    stats = {}
    with mp.Pool(a.workers) as pool, open(a.results, 'a') as fo:
        for out in pool.imap_unordered(work, [(g, a.solve_limit, a.cegar_limit) for g in todo]):
            fo.write(json.dumps(out) + '\n')
            fo.flush()
            stats[out['verdict']] = stats.get(out['verdict'], 0) + 1
            if out['verdict'] == 'BIPLANAR':
                print('WITNESS', out['g6'], file=sys.stderr, flush=True)
            if time.time() - t0 > a.max_wall:
                print('max wall reached; stopping', file=sys.stderr, flush=True)
                pool.terminate()
                break
    print(json.dumps(stats), f'{time.time()-t0:.0f}s', file=sys.stderr, flush=True)


if __name__ == '__main__':
    main()
