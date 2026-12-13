"""Independently derive the dual-receiver finite master from valid positive words and planar necessities."""
from pathlib import Path
from itertools import combinations,permutations
import argparse,base64,gzip,json
P=Path(__file__).parent
class Formula:
 def __init__(self,n):self.n=n;self.C=[]
 def add(self,L):self.C.append(tuple(L))
 def atmost(self,L,k):
  if k<0:self.add([]);return
  if k>=len(L):return
  if k==0:
   for x in L:self.add([-x])
   return
  prior=[]
  for i,x in enumerate(L):
   size=min(k,i+1);now=list(range(self.n+1,self.n+size+1));self.n+=size
   self.add([-x,now[0]])
   for j,y in enumerate(prior):
    self.add([-y,now[j]])
    if j+1<size:self.add([-x,-y,now[j+1]])
   if len(prior)==k:self.add([-x,-prior[-1]])
   prior=now
 def text(self):return f'p cnf {self.n} {len(self.C)}\n'+'\n'.join(' '.join(map(str,c))+' 0'for c in self.C)+'\n'
def read():
 return json.loads(gzip.decompress(base64.b64decode((P/'cert.b64').read_bytes())))
def make(d):
 old=d['source'];n=old['n'];V=set(range(n));F={tuple(f)for p in old['pages']for f in p}
 a,b,c=n,n+1,n+2;N=n+3;X={(u,r):2*u+1+(r==c)for u in V for r in (b,c)}
 assert (n,len(F))==(22,91)
 assert all(f in X and X[f]==j for u,r,j in d['select']for f in [(u,r)])
 M=Formula(2*n);base=F|{(u,a)for u in V}|{(a,b),(a,c),(b,c)};cap=6*N-12-len(base);assert cap==22
 M.atmost(sorted(X.values()),cap)
 def six(Q,C=()):
  if len(C)==6:yield C;return
  Q=Q.copy()
  while len(Q)>=6-len(C):
   v=min(Q);Q.remove(v)
   yield from six({u for u in Q if (v,u)in F},(*C,v))
 for C in six(V):M.add([-X[u,r]for u in C for r in (b,c)])
 old_pairs=set()
 for w in d['colour_words']:
  assert len(w)==n and set(w)==set(range(8))and all(w[u]!=w[v]for u,v in F)
  H=[{u for u in V if w[u]==i}for i in range(8)]
  for i,j in permutations(range(8),2):
   z=tuple(sorted([X[u,b]for u in H[i]]+[X[u,c]for u in H[j]]))
   if z not in old_pairs:old_pairs.add(z);M.add(z)
 for j,S,k in d['hereditary']:
  U=set(S);assert U and U<=V and j in (0,1,2)
  Y=[(u,r)for u in U for r in (b,c)if j==0 or r==(b if j==1 else c)]
  B=U|{a}|({b,c}if j==0 else {b if j==1 else c})
  # Any biplanar target restricts to an Euler-bounded two-layer graph.
  assert k==6*len(B)-12-sum(set(p)<=B for p in base)
  M.atmost([X[p]for p in Y],k)
 assert not d['blocked_candidates']
 return M, len(old_pairs)
if __name__=='__main__':
 cli=argparse.ArgumentParser(description=__doc__)
 cli.add_argument('--emit',required=True,type=Path,help='Output path for the reconstructed DIMACS formula')
 a=cli.parse_args();M,n=make(read());a.emit.write_text(M.text())
