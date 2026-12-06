"""Literal-palette verifier for the global rainbow subset master."""
import argparse,itertools as I,json
from pathlib import Path

def audit(g,q):
 n=g.get('n',g.get('num_vertices'));E=set(map(tuple,g['edges_part1']+g['edges_part2']))
 assert n==q['n'];K=q['ports'];P=q['palettes'];B={}
 for j,c in enumerate(P):
  assert len(c)==n and all(type(x)==int and 0<=x<9 for x in c)
  assert all(c[u]!=c[v] for u,v in E)
  Z=[[] for _ in range(9)]
  for i,k in enumerate(c):Z[k].append(i)
  for V in Z:
   for e in I.combinations(V,2):B[e]=B.get(e,0)|(1<<j)
 full=(1<<len(P))-1
 if q['state'] not in ('closed','classified-with-status'):
  return dict(archived_palettes=len(P),state='no complete coverage asserted')
 missed={tuple(z['ports']) for z in q['non_rainbow']}
 assert all(len(z)==K for z in missed)
 C=0;O=[]
 for U in I.combinations(range(n),K):
  s=0
  for e in I.combinations(U,2):s|=B.get(e,0)
  if s!=full:C+=1
  else:O.append(U)
 assert set(O)<=missed
 return dict(archived_palettes=len(P),covered_subsets=C,unresolved_or_non_rainbow=len(O))

if __name__=='__main__':
 import gzip
 with gzip.open(Path(__file__).with_name('evidence.json.gz'),'rt') as f:R=json.load(f)
 A=[audit(r['graph'],r['cover']) for r in R]
 assert A==[dict(archived_palettes=131,covered_subsets=501942,unresolved_or_non_rainbow=0),dict(archived_palettes=72,covered_subsets=237330,unresolved_or_non_rainbow=6)]
 for z in A:print(z)
