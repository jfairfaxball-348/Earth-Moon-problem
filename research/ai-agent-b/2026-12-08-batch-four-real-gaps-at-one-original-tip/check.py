"""Replay the compact single-batch target and its first dense path condition."""
import importlib.util,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
OLD=HERE.parent/'2026-12-08-batch-a-profile-stars-real-holes-through-one-donor'/'check.py'
s=importlib.util.spec_from_file_location('batch_replay',OLD)
a=importlib.util.module_from_spec(s);s.loader.exec_module(a)
z=json.loads((HERE/'exact-63-364.json').read_text())
assert a.exact_batch(z)==(63,364,-13)
F=z['starter'];p,q=F['p'],F['q'];x=z['batch_probe'];w=z['private_reserve']
M=z['body_map'];V={M[v] for v in range(8)}|{p,x};E=a.es(z['edges'])
assert len(V)==10 and V&set(range(12))=={p,q,x} and w in V
H=a.K(V)-E
assert H=={a.edge(M[0],M[1]),a.edge(x,w)}
assert not set.intersection(*map(set,H))
print('63/364 exact ten; inherited Euler max -13; first rooted cap is literally K10 minus the two disjoint gaps.')
