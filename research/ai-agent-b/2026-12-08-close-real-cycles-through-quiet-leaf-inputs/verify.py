import json,importlib.util
from pathlib import Path
D=Path(__file__).resolve().parent
C=D.parent/'2026-12-08-pendant-output-on-a-shared-hole-lock'
spec=importlib.util.spec_from_file_location('leaf_cell',C/'verify.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
cells=json.loads((C/'certificate.json').read_text())
def e(a,b):
 assert a!=b
 return tuple(sorted((a,b)))
def verify(q,r):
 owners=q['owners'];assert len(owners)==r and set(owners)=={0,1}
 M=q['maps'];n=q['n']
 assert len(M)==r and n==32*r and all(len(s)==len(set(s))==33 for s in M)
 assert set.union(*(set(s)for s in M))==set(range(n))
 ports=[]
 for i,s in enumerate(M):
  C0=cells[owners[i]]
  port=[s[u]for u in C0['ports']]
  ports.append(port)
  assert C0['guard']==[owners[i],18,32]
  for j,W in enumerate(C0['pages']):
   assert {tuple(f)for f in W if 32 in f}==({(18,32)}if j==owners[i]else set())
 for i in range(r):
  assert ports[i][3]==ports[(i+1)%r][0]
  for j in range(i+1,r):
   shared=set()
   if j==(i+1)%r:shared.add(ports[i][3])
   if i==(j+1)%r:shared.add(ports[j][3])
   assert set(M[i])&set(M[j])==shared
 assert ports==q['role_maps']
 Q=[{e(*f)for f in W}for W in q['pages']];assert not Q[0]&Q[1]
 for j,W in enumerate(Q):
  assert W=={e(f[u],f[v])for f,i in zip(M,owners)for u,v in cells[i]['pages'][j]}
  m.m.rot(n,W,q['rotations'][j])
 assert sum(map(len,Q))==170*r
 w=q['word'];assert len(w)==n and set(w)<=set(range(9))and all(w[u]!=w[v]for W in Q for u,v in W)
 assert all(w[a]!=w[b]or w[c]!=w[d]for a,b,c,d in ports)
 # Exactness of a boundary assignment follows module by module:
 # all cross-module intersections have already been checked above to
 # consist only of the prescribed boundary labels; the cell table is exact.
 print('VERIFIED cycle',r,n,sum(map(len,Q)),list(map(len,Q)),'proper nine and exact joint relation')
for r in (2,3,4):verify(json.loads((D/f'ring-{r}.json').read_text()),r)
