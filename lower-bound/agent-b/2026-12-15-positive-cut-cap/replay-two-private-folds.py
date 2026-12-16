"""Check private-site quotient geometry and complete seven-port spectra."""
import itertools
from pathlib import Path
from contextlib import redirect_stdout
from runpy import run_path
import io
import networkx as nx

ROOT=Path(__file__).resolve().parent
with redirect_stdout(io.StringIO()):
    env=run_path(str(ROOT/'replay-positive-transfer.py'))
load, verify, pairs= (env[k]for k in ('load','verify','pairs'))
spectrum=run_path(str(ROOT/'replay-cross-agent-vetoes.py'))['spectrum']
def counts(S):
    return len(S),sum(z[0]!=z[1] and z[2]!=z[3] and z[4]!=z[5] and z[4]!=z[6]for z in S)
def e(u,v):
    return tuple(sorted((u,v)))

for n,m,L,base,mid,final in [
    (29,152,[78,74],(62,22),(27,14),(15,8)),
    (39,207,[106,101],(116,45),(52,30),(37,22)),
    (44,238,[121,117],(127,42),(54,27),(38,20))]:
    d=load(ROOT/f'two-private-folds-{n}-{m}.json')
    E,P=verify(d,(n,m),L)
    N,M=d['source'];A=load(ROOT/f'B0110-cross-agent-{N}-{M}.json')
    image=dict(d['images'])
    assert set(image)==set(range(N)) and set(image.values())==set(range(n))
    B=[{u for u in image if image[u]==v}for v in range(n)]
    assert {tuple(sorted(b))for b in B if len(b)>1}=={(15,16),(17,27)}
    assert d['ports']==[image[u]for u in A['ports']] and len(set(d['ports']))==7
    S=[{e(image[a],image[b])for a,b in p}for p in A['pages']]
    F=set.union(*S)
    added={tuple(q):j for q,j in d['comparison']}
    target={e(image[15],image[18]):1}
    if n==29:target[e(image[15],image[19])]=1
    assert added==target and not (F&added.keys())
    for j in (0,1):
        assert P[j]-added.keys()<=S[j] and set(p for p,k in added.items()if k==j)<=P[j]
    assert E==F|added.keys()
    assert {e(image[1],image[15]),e(image[12],image[15])}<=F
    assert counts(spectrum(N,pairs(A['edges']),A['ports']))==base
    assert counts(spectrum(n,F,d['ports']))==mid
    W=spectrum(n,E,d['ports'])
    assert counts(W)==final and W==set(d['words']) and '0123456'in W
    for z,w in d['words'].items():
        assert all(w[u]!=w[v]for u,v in E)
        assert z==''.join(str(w[u])for u in d['ports'])
    print(f'{n}/{m}: exact {base} → {mid} → {final} (total, dormant)')
