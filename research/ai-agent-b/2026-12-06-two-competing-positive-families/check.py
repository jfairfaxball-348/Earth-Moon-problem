"""Rebuild the two roots, four isolated wings, and each half-seam cross constraint."""
import itertools,json,runpy,gzip
from pathlib import Path
p=Path(__file__).resolve().parent
E=runpy.run_path(str(p.parent/'2026-12-06-arbitrary-signed-clause-expansion'/'check.py'))
e=E['edge'];plane=E['plane']
def mp(x):return {int(u):v for u,v in x.items()}
def emb(Q,R,M,sw):
 for j in (0,1):Q[j]|={e(M[u],M[v])for u,v in R[j^sw]}
def verify(z):
 root=E['root'](z['root_nand']);tiles=[E['root'](T)for T in z['templates']]
 assert root['bad']==1 and len(root['U'])==2 and all(t['bad']==0 for t in tiles)
 W=[set(),set()];V=[];Q=[];used=set()
 for o in z['geometric_origin']:
  D=mp(o['root_map']);assert len(D)==root['n'] and len(set(D.values()))==root['n']
  share=set(D.values())&used;assert len(share)<=1
  emb(W,root['P'],D,o['root_flip']);used|=set(D.values());k=len(V)
  for u,(M0,sf,j) in zip(root['U'],o['wings'],strict=True):
   t=tiles[j];M=mp(M0);S=t['seam'];assert len(M)==t['n'] and len(set(M.values()))==t['n']
   assert {D[v]for v in u}=={M[v]for v in t['U'][S]}==set(M.values())&used
   emb(W,t['P'],M,sf);V.extend(e(M[u],M[v])for i,(u,v)in enumerate(t['U'])if i!=S)
   used|=set(M.values())
  Q.append(list(range(k,len(V))))
 n=len(used);assert used==set(range(n));plane(n,W)
 assert Q==z['or_groups'] and len(Q)==2
 constraints=set()
 for f in z['steps']:
  P=[set(map(tuple,W0))for W0 in f['source_pages']];assert P[0]|P[1]==W[0]|W[1]
  assert list(map(tuple,f['source_ports']))==V
  i,j=f['opposed'];D0=f['old_map'];u,v=f['identified'];assert i in Q[0] and j in Q[1]
  assert len(D0)==n and D0[u]==D0[v]
  C={}
  for a,b in enumerate(D0):C.setdefault(b,[]).append(a)
  assert {frozenset(a)for a in C.values()if len(a)>1}==({frozenset((u,v))}if u!=v else set())
  U=[e(D0[u],D0[v])for u,v in V];X=set(U[i])&set(U[j]);assert len(X)==1
  c0=tuple(sorted((set(U[i])|set(U[j]))-X));assert c0==tuple(f['added_edge'])
  F={e(D0[u],D0[v])for u,v in P[0]|P[1]};F.add(c0);assert all(u!=v for u,v in F)
  n=len(C);V=U;constraints.add((i,j))
  W=[F,set()]
  # Later steps and the final certificate check the actual partition.
 P=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)]
 assert n==z['n'] and P[0]|P[1]==W[0]|W[1];plane(n,P)
 assert list(map(tuple,z['ports']))==V and sorted(constraints)==list(map(tuple,z['anti_pairs']))
 assert not any(e0 in P[0]|P[1]for e0 in V)
 allowed={(a,b)for a,b in itertools.product(*Q)}-constraints;X=set()
 for b,c in z['singleton_pairs_checked']:
  E['colour_ok'](n,P,c);assert tuple(int(c[u]==c[v])for u,v in V)==tuple(b)
  pair=tuple(i for i,y in enumerate(b)if y);assert pair in allowed;X.add(pair)
 assert X==allowed
 print(n,len(P[0]|P[1]),[len(x)for x in Q],'positive choices,',len(X),'literal single-choice pairs,',len(constraints),'coupled exclusions')
for z in json.loads(gzip.decompress((p/'controls.json.gz').read_bytes())):verify(z)
