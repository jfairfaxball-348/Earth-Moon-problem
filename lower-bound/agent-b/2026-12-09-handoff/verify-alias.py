"""Standard-library check of the final native layout and its conditional ablation."""
from pathlib import Path
import itertools as I
import json
import runpy
D=Path(__file__).resolve().parent
v=runpy.run_path(str(D.parents[2]/'research/ai-agent-b/2026-12-09-route-a-shared-fork-through-a-rank-nine-donor/verify.py'))
o=json.loads((D.parents[2]/'research/ai-agent-b/2026-12-09-route-a-shared-fork-through-a-rank-nine-donor/26-120.json').read_text())
q=json.loads((D/'33-170-alias.json').read_text())
edge=v['edge']; E=v['geometry'](q)
assert len(E)==170 and v['donor19'](o)<=E
f={int(k):w for k,w in q['fold'].items()}
A=q['source_a']; p=A['apex']; a,r=A['holes']; R=[r,*A['rim_order']]
K=set(range(12))-{p}
cyc={edge(a,b)for a,b in zip(R,R[1:]+R[:1])}
L={e for e in I.combinations(sorted(K),2)if not set(e)<=set(R)}|cyc|{edge(p,u)for u in K-{a,r}}
assert L=={tuple(e)for page in A['pages']for e in page}
assert {edge(f[u],f[w])for u,w in L}<=E
assert f[p]==29 and f[a]==24 and (0,19) in {edge(f[R[1]],f[R[3]]),edge(f[R[2]],f[R[4]])}
assert tuple(q['guard'])==(22,29) and tuple(q['alias'])==(0,31)
assert sorted(map(tuple,q['alias_edges']))==[(22,31),(23,31)]
assert {(22,29),(22,31),(23,31)}<=E
H={0,*range(19,26)}
legacy=[(0,19),(20,23),(21,22)]
assume=[(0,20),(12,23),(12,24)]
assert list(map(tuple,q['old']))==legacy and list(map(tuple,q['comparisons']))==assume
assert set(I.combinations(sorted(H),2))-E==set(legacy+[(0,20),(0,22),(0,23),(19,22),(22,24)])
assert {edge(a,b)for a in (12,13)for b in H}-E==set(assume[1:]) and {(12,13),(19,24)}<=E
def outside(branch,g):
 for w in branch.values():
  v['proper'](g,w,33,9)
  assert w[0]==w[31]
  assert all(w[a]!=w[b]for a,b in legacy+assume)
  assert w[24]==w[29]
  yield w[19]==w[22],w[22]==w[24]
assert set(outside(q['words'],E))=={(True,False)}
assert set(outside(q['ablation'],E-{(22,29)}))=={(True,False),(False,True)}
print('33/170 native and exactly nine; conditional guard and two ablation escapes verified.')
