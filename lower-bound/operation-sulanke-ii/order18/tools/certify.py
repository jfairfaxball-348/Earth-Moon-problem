#!/usr/bin/env python3
"""DRAT certification of one facedec3 refutation.

Rebuilds the CNF of facedec3 (base encoding + recorded cuts), writes DIMACS,
solves it with the native CaDiCaL writing a DRAT proof, and checks the proof
with drat-trim.  Usage:
    certify.py G6 CUTS_JSON WORKDIR
CUTS_JSON is the JSON list of cuts recorded by run_batch.py.
Prints one JSON line: {"g6":..., "cadical":..., "drat":..., "clauses":..., "secs":...}
"""
import json
import os
import subprocess
import sys
import time

import networkx as nx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facedec3 as F  # noqa: E402

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
# pinned CaDiCaL and drat-trim, built by scripts/cloud_setup.sh
NATIVE = os.environ.get('EM_NATIVE', os.path.join(REPO, 'artifacts', 'tmp', 'native', 'bin'))


def build_cnf(g6, cuts):
    H = nx.from_graph6_bytes(g6.encode())
    n, ge = F.complement_edges(H)
    enc = F.Enc(n, ge)
    base, maxvar = enc.base()
    cls = list(base)
    for c in cuts:
        c = [c[0]] + list(c[1:])
        cl = enc.cut_clause(tuple(c))
        if cl is not None:
            cls.append(cl)
    return cls, maxvar


def write_dimacs(path, cls, maxvar):
    with open(path, 'w') as f:
        f.write(f'p cnf {maxvar} {len(cls)}\n')
        for c in cls:
            f.write(' '.join(map(str, c)) + ' 0\n')


def certify(g6, cuts, work, keep=False):
    os.makedirs(work, exist_ok=True)
    tag = str(abs(hash(g6)))
    cnf = os.path.join(work, tag + '.cnf')
    drat = os.path.join(work, tag + '.drat')
    cls, maxvar = build_cnf(g6, cuts)
    write_dimacs(cnf, cls, maxvar)
    t = time.time()
    r = subprocess.run([os.path.join(NATIVE, 'cadical'), '-q', '--no-binary', cnf, drat],
                       capture_output=True, text=True)
    cad = 'UNSAT' if r.returncode == 20 else ('SAT' if r.returncode == 10 else f'rc{r.returncode}')
    t1 = time.time() - t
    drt = None
    if cad == 'UNSAT':
        r2 = subprocess.run([os.path.join(NATIVE, 'drat-trim'), cnf, drat, '-t', '20000'],
                            capture_output=True, text=True)
        drt = 'VERIFIED' if 's VERIFIED' in r2.stdout else 'FAILED'
    out = {'g6': g6, 'cadical': cad, 'drat': drt, 'clauses': len(cls), 'vars': maxvar,
           'solve_secs': round(t1, 2), 'secs': round(time.time() - t, 2)}
    if not keep:
        for p in (cnf, drat):
            if os.path.exists(p):
                os.remove(p)
    return out


if __name__ == '__main__':
    g6, cutsfile, work = sys.argv[1], sys.argv[2], sys.argv[3]
    cuts = json.load(open(cutsfile)) if cutsfile != '-' else []
    print(json.dumps(certify(g6, cuts, work)))
