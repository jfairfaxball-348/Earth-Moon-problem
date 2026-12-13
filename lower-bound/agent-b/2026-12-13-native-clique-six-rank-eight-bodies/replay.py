"""Replay native clique-six rank-eight bodies and independent non-seven proofs."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json,itertools as I,sys,base64,gzip,subprocess
from rotcheck import e,planar_rotation

def cnf(n,F,k):
 row=[]
 for i in range(n):
  a=[1+k*i+c for c in range(k)];row.append(a)
  row.extend([-x,-y]for x,y in I.combinations(a,2))
 for u,v in sorted(F):row.extend([-1-k*u-c,-1-k*v-c]for c in range(k))
 return row

def body(z):
 q=[set(map(tuple,p))for p in z['pages']];n=z['n'];F=set.union(*q)
 assert len(q)==2 and not q[0]&q[1]
 for p,r in zip(q,z['rot']):planar_rotation(n,p,r)
 w=z['body8'];assert len(w)==n and set(w)==set(range(8))and all(w[u]!=w[v]for u,v in F)
 K=tuple(z['pin']);assert len(K)==6 and all(e(u,v)in F for u,v in I.combinations(K,2))
 N=[{v for v in range(n)if e(u,v)in F}for u in range(n)]
 def kcheck(L,t):
  if t==7:raise AssertionError('K7')
  while len(L)+t>=7:
   u=min(L);L.remove(u);kcheck(L&N[u],t+1)
 kcheck(set(range(n)),0)
 return n,F,K

def main(checker):
 p=Path(__file__).parent
 D=json.loads(gzip.decompress(base64.b64decode((p/'cert.b64').read_bytes())))
 with TemporaryDirectory()as tmp:
  W=Path(tmp)
  for i,z in enumerate(D,1):
   n,F,K=body(z)
   A=cnf(n,F,7)+[[1+7*u+j]for j,u in enumerate(K)]
   c=W/'input.cnf';q=W/'proof.drat'
   c.write_text(f'p cnf {7*n} {len(A)}\n'+'\n'.join(' '.join(map(str,t))+' 0'for t in A)+'\n')
   q.write_bytes(gzip.decompress(base64.b64decode((p/f'no-seven-{i}.b64').read_bytes())))
   q0=subprocess.run([checker,str(c),str(q)],capture_output=True,text=True,check=True)
   assert 's VERIFIED' in q0.stdout
   print('Native clique-6 rank-eight',n,len(F),'literal rotations and DRAT replay verified')
if __name__=='__main__':main(sys.argv[1]if len(sys.argv)>1 else 'drat-trim')
