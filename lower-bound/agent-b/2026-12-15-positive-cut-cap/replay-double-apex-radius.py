"""Rebuild the finite exchange-cover CNFs; optionally create DRAT with Glucose4."""
import argparse
import hashlib
from itertools import combinations
import json
from pathlib import Path
from pysat.card import CardEnc
from pysat.formula import IDPool

ROOT = Path(__file__).resolve().parent
def load(f):
    return json.loads((ROOT / f).read_text())

def build(k):
    assert 1 <= k <= 4
    d = load('double-apex-control.json')
    edges = list(combinations(range(17), 2))
    body = {tuple(e) for e in d['edges'] if e[1] < 17}
    pool = set(edges) - body
    assert len(body) == 65 and len(pool) == 71
    V = IDPool()
    U = {f: V.id(f) for f in edges}
    C = CardEnc.atmost([U[f] for f in sorted(pool)], k+2, vpool=V).clauses
    C += CardEnc.equals([-U[f] for f in sorted(body)], k, vpool=V).clauses
    W = load('radius-four-seven-words.json')
    assert len(W) == 600
    for w in W:
        assert len(w) == 17 and all(0 <= c < 7 for c in w)
        bad = [U[u,v] for u,v in edges if w[u] == w[v]]
        if len(bad) <= len(edges)-67:
            C.append(bad)
    if k > 1:
        C.extend([-U[f] for f in combinations(Q,2)] for Q in combinations(range(17),7))
    return V.top, C

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('output',type=Path)
    p.add_argument('--prove',action='store_true',help='emit a Glucose4 DRAT proof; check it independently with drat-trim')
    p.add_argument('--radii',type=int,nargs='+',default=[1,2,3,4])
    a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
    for k in a.radii:
        n,C=build(k)
        dimacs=f'p cnf {n} {len(C)}\n'+''.join(' '.join(map(str,c))+' 0\n'for c in C)
        (a.output/f'radius-{k}.cnf').write_text(dimacs)
        print(k,n,len(C),hashlib.sha256(dimacs.encode()).hexdigest())
        if a.prove:
            from pysat.solvers import Glucose4
            with Glucose4(bootstrap_with=C,with_proof=True) as s:
                assert not s.solve()
                proof='\n'.join(s.get_proof())+'\n'
            (a.output/f'radius-{k}.drat').write_text(proof)
