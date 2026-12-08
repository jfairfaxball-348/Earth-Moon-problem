"""Regenerate the necessary face formula on the forced right half and check DRAT."""
import argparse
from collections import defaultdict
import gzip
import hashlib
from itertools import combinations
import json
from pathlib import Path
import subprocess
import tempfile

from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool


def edge(u, v):
    return tuple(sorted((u, v)))


def pairs(labels):
    return set(combinations(sorted(labels), 2))


def literal_right(z):
    E = set(map(tuple, z['edges']))
    C, D = z['body']
    p = z['p']
    x, y = C[:2]
    assert z['n'] == len(z['ten']) == 26 and len(E) == 142
    assert all(z['ten'][u] != z['ten'][v] for u, v in E)
    assert {x, y} == set(D[:2])
    Q = set(C[:9] + D[:9] + [p])
    R = set(C[9:] + D[9:] + [p, x, y])
    assert Q & R == {p, x, y}
    assert E == (E & pairs(Q)) | (E & pairs(R))
    for A in (C[:9], D[:9]):
        assert len(set(A)) == 9 and set(A) & R == {x, y}
        assert E & pairs(A) == pairs(A) - {edge(x, y)}
    assert E & pairs(Q & R) == {edge(p, x), edge(p, y)}
    assert (len(R), len(E & pairs(R))) == (17, 84)
    return E & pairs(R), (R-{y}, R-{x}), x, y, p


def necessary(z):
    E, shores, x, y, p = literal_right(z)
    I = IDPool()
    X = {f: I.id(f) for f in sorted(E)}
    F = [[X[edge(x, p)]], [-X[edge(y, p)]]]
    for j, V in enumerate(shores):
        L = {f: (1-2*j)*v for f, v in X.items() if set(f) <= V}
        F += [[-(1-2*j)*v] for f, v in X.items() if f not in L]
        H = {t: I.id((j, t)) for t in combinations(sorted(V), 3) if pairs(t) <= L.keys()}
        J = defaultdict(list)
        for t, v in H.items():
            for f in pairs(t):
                J[f].append(v)
                F.append([-v, L[f]])
        for f, v in L.items():
            a = J[f]
            F += CardEnc.atmost(a, 2, vpool=I, encoding=EncType.seqcounter).clauses
            if len(a) < 2:
                F.append([-v])
            else:
                F.extend([[-v, *a[:k], *a[k+1:]] for k in range(len(a))])
        for a in V:
            F += CardEnc.atleast([v for f, v in L.items() if a in f], 3, vpool=I, encoding=EncType.seqcounter).clauses
        F += CardEnc.equals(list(L.values()), 3*len(V)-6, vpool=I, encoding=EncType.seqcounter).clauses
        for q in combinations(sorted(V), 4):
            A = list(combinations(q, 3))
            if all(t in H for t in A):
                F.append([-H[t] for t in A])
    return CNF(from_clauses=F)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--drat-trim', default='drat-trim')
    args = ap.parse_args()
    home = Path(__file__).parent
    F = necessary(json.loads((home/'original.json').read_text()))
    with tempfile.TemporaryDirectory() as t:
        c, p = Path(t)/'necessary.cnf', Path(t)/'checking.drat'
        F.to_file(str(c))
        assert hashlib.sha256(c.read_bytes()).hexdigest() == 'fd557cedd907e6fd769b943b4388a80bd584862b34da5a473813e8e8debe30dd'
        p.write_bytes(gzip.decompress((home/'right-proof.drat.gz').read_bytes()))
        out = subprocess.run([args.drat_trim, str(c), str(p), '-i', '-w'], check=True, capture_output=True, text=True)
        assert 's VERIFIED' in out.stdout, out.stdout
        print('26/142: original right half cannot split into its two forced 16-label triangulations; DRAT VERIFIED.')


if __name__ == '__main__':
    main()
