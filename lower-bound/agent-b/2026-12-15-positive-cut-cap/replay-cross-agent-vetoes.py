"""Cross-check literal spoke placement and complete seven-port spectra."""
from itertools import combinations
from pathlib import Path
from contextlib import redirect_stdout
from runpy import run_path
import io
from pysat.solvers import Cadical195

ROOT=Path(__file__).resolve().parent
with redirect_stdout(io.StringIO()):
    env=run_path(str(ROOT/'replay-positive-transfer.py'))
load,verify,colour,pairs=(env[k]for k in ('load','verify','colour','pairs'))
def parts(n,w=()):
    if len(w)==n:
        yield w
        return
    for c in range(max(w,default=-1)+2):
        yield from parts(n,w+(c,))
def dormant(h):
    return h[0]!=h[1] and h[2]!=h[3] and h[4]!=h[5] and h[4]!=h[6]
def spectrum(n,E,ports):
    x=lambda u,c:1+9*u+c
    C=[[x(u,c) for c in range(9)]for u in range(n)]
    C += [[-x(u,c),-x(v,c)]for u,v in E for c in range(9)]
    C += [[-x(u,c),-x(u,b)]for u in range(n)for c,b in combinations(range(9),2)]
    with Cadical195(bootstrap_with=C)as S:
        return {''.join(map(str,z))for z in parts(7)
                if S.solve(assumptions=[x(u,c)for u,c in zip(ports,z)])}

for n,m,layers,before,after in [
        (31,163,[84,79],(102,52),(62,22)),
        (41,218,[111,107],(186,97),(144,62)),
        (41,219,[112,107],(186,97),(116,45)),
        (46,250,[127,123],(196,97),(127,42))]:
    D=load(ROOT/f'B0110-cross-agent-{n}-{m}.json')
    E,P=verify(D,(n,m),layers)
    A=load(ROOT/D['parent'])
    base=pairs(A['edges'])
    ports=D['ports']
    assert ports==[17,18,19,20,1,12,15]
    assert pairs(e for e,j in D['spokes'])==E-base
    assert all(j==0 and tuple(e) in {(1,17),(1,20),(12,19)} for e,j in D['spokes'])
    assert P[0]==pairs(A['pages'][0])|(E-base)
    assert P[1]==pairs(A['pages'][1])
    a=spectrum(n,base,ports);b=spectrum(n,E,ports)
    assert (len(a),sum(map(dormant,a)))==before
    assert (len(b),sum(map(dormant,b)))==after
    assert set(D['words'])==b and set(D['lost_words'])==a-b
    for rows,edges in [(D['words'],E),(D['lost_words'],base)]:
        for z,w in rows.items():
            colour(w,n,edges)
            assert ''.join(map(str,(w[u]for u in ports)))==z
    print(f'{n}/{m}: {before[0]} to {after[0]} total and {before[1]} to {after[1]} dormant modes')
