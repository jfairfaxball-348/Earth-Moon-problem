#!/usr/bin/env python3
"""Replay all 21 certified sum-17 C5 obstructions used in ORDER18.md §7.2-7.3.

Usage: replay_c5_certs.py OUT_S025.json OUT_S027.json [--workers W]

Read-only use of the earlier programme's evidence and generators:
  S025 (CLM-0092, 18 graphs): tools/s025_regen_cnf.py regenerates the CNF from
      validation/S025/certs/C5-TAG.{edges,lemmas.json.gz}; its sha256 is
      compared with validation/S025/C5_CERTIFICATES.json, and drat-trim checks
      the stored proof C5-TAG.drat.gz against it.
  S027 (CLM-0105, 3 graphs): the CNF is rebuilt with tools/s027_two_branch.py's
      TwoBranchK from validation/S027/local/C5-TAG/{graph.edges,lemmas.json.gz}
      (as its 'regen' mode does, without the comparison against a CNF file that
      is not stored); sha256 of CNF and proof are compared with
      minor.certificate.json, and drat-trim checks minor.drat.gz.
Work files go to a temporary directory and are deleted.
"""
import gzip
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
NATIVE = os.environ.get('EM_NATIVE', os.path.join(REPO, 'artifacts', 'tmp', 'native', 'bin'))
WORK = tempfile.mkdtemp(prefix='c5certs_')


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def drat_trim(cnf, drat):
    r = subprocess.run([os.path.join(NATIVE, 'drat-trim'), cnf, drat, '-t', '20000'], capture_output=True, text=True)
    return 'VERIFIED' if 's VERIFIED' in r.stdout else 'FAILED'


def s025(x):
    tag, d = x['tag'], os.path.join(REPO, 'validation/S025/certs')
    cnf, drat = os.path.join(WORK, tag + '.cnf'), os.path.join(WORK, tag + '.drat')
    t = time.time()
    r1 = subprocess.run([sys.executable, os.path.join(REPO, 'tools/s025_regen_cnf.py'), f'{d}/C5-{tag}.edges',
                         f'{d}/C5-{tag}.lemmas.json.gz', cnf], capture_output=True, text=True)
    with gzip.open(f'{d}/C5-{tag}.drat.gz', 'rb') as f, open(drat, 'wb') as g:
        shutil.copyfileobj(f, g)
    out = {'tag': tag, 'graph': x['graph'], 'regen_rc': r1.returncode,
           'cnf_sha256_match': sha(cnf) == x['cnf_sha256'], 'drat_trim': drat_trim(cnf, drat),
           'secs': round(time.time() - t, 1)}
    for p in (cnf, drat):
        os.remove(p)
    return out


def s027(tag):
    sys.path.insert(0, os.path.join(REPO, 'tools'))
    from s027_two_branch import TwoBranchK
    from biplanar_cnf import read_edges
    d = os.path.join(REPO, f'validation/S027/local/C5-{tag}')
    t = time.time()
    with gzip.open(d + '/lemmas.json.gz', 'rt') as f:
        L = json.load(f)
    size = int(L['flags'][L['flags'].index('--two-branch') + 1])
    c = TwoBranchK(read_edges(d + '/graph.edges'), size)
    gen = json.loads(json.dumps(c.data()))
    same = all(gen[k] == L[k] for k in gen if k != 'lemmas')
    c.lemmas = [[tuple(e) for e in K] for K in L['lemmas']]
    cls = c.clauses()
    cnf, drat = os.path.join(WORK, f's027_{tag}.cnf'), os.path.join(WORK, f's027_{tag}.drat')
    with open(cnf, 'w', newline='\n') as f:
        f.write(f'p cnf {c.nv} {len(cls)}\n' + ''.join(' '.join(map(str, cl)) + ' 0\n' for cl in cls))
    cert = json.load(open(d + '/minor.certificate.json'))
    with gzip.open(d + '/minor.drat.gz', 'rb') as f, open(drat, 'wb') as g:
        shutil.copyfileobj(f, g)
    out = {'tag': tag, 'families_regenerated_equal': same, 'cnf_sha256_match': sha(cnf) == cert['cnf_sha256'],
           'drat_sha256_match': sha(drat) == cert['drat_sha256'], 'drat_trim': drat_trim(cnf, drat),
           'secs': round(time.time() - t, 1)}
    for p in (cnf, drat):
        os.remove(p)
    return out


def main():
    o25, o27 = sys.argv[1], sys.argv[2]
    w = int(sys.argv[sys.argv.index('--workers') + 1]) if '--workers' in sys.argv else 4
    certs = [x for x in json.load(open(os.path.join(REPO, 'validation/S025/C5_CERTIFICATES.json'))) if x.get('certified')]
    with Pool(w) as p:
        r25 = list(p.imap_unordered(s025, certs))
        r27 = list(p.imap_unordered(s027, ['23435', '24344', '24425']))
    json.dump(sorted(r25, key=lambda r: r['tag']), open(o25, 'w'), indent=1)
    json.dump(sorted(r27, key=lambda r: r['tag']), open(o27, 'w'), indent=1)
    ok = all(r['regen_rc'] == 0 and r['cnf_sha256_match'] and r['drat_trim'] == 'VERIFIED' for r in r25) and \
        all(r['families_regenerated_equal'] and r['cnf_sha256_match'] and r['drat_trim'] == 'VERIFIED' for r in r27)
    print(json.dumps({'s025': len(r25), 's027': len(r27), 'all_verified': ok}))
    shutil.rmtree(WORK, ignore_errors=True)
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
