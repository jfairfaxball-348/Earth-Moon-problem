#!/usr/bin/env python3
# Standalone verification of exterior list cases for regular order22, J13.
import itertools as I,json,sys,subprocess,hashlib,tempfile,os
E=tuple(p for p in I.combinations(range(9),2) if p[0]<5)
def check_cases(R,mode):
 maxr=3 if mode=='all' else 5
 expected={frozenset(A) for r in range(maxr+1) for A in I.combinations(E,r)}
 got=set()
 perms=[a+b for a in I.permutations(range(5)) for b in I.permutations(range(5,9))] if mode=='all' else [a+(5,)+b for a in I.permutations(range(5)) for b in I.permutations(range(6,9))]
 for r in R:
  A=[p for i,p in enumerate(E) if r['R']>>i&1]
  orbit={frozenset(tuple(sorted((p[x],p[y]))) for x,y in A) for p in perms}
  assert not orbit&got,r['i']
  got|=orbit
 assert got==expected,(len(got),len(expected))
 return len(got)
def cnf(r,mode):
 A={p for i,p in enumerate(E) if r['R']>>i&1}
 m=[sum(v in p for p in A) for v in range(9)]
 if mode=='all':
  n,k=9,7
  f=[m[v] if v<5 else 3+m[v] for v in range(n)]
  if max(f)==6:f[f.index(6)]=5 # only exceptional T, list improved by merging nonadjacent neighbours
 else:
  n,k=6,6;f=m[:5]+[min(5,2+m[5])]
 assert f==r['f']
 if r['status']=='BAD_LISTS':
  assert mode=='special' and r['r']==5 and m[:5]==[1]*5 and m[5]==0 and all(u<5<=v for u,v in A)
  return None
 assert r['status']=='ALL_COLOURABLE'
 G={p for p in E if max(p)<n and p not in A};C=[]
 def var(i,c):return k*i+c+1
 for i,z in enumerate(f):
  V=[var(i,c) for c in range(k)]
  if z<k:C.extend(tuple(-v for v in S) for S in I.combinations(V,z+1))
  if z>0:C.extend(tuple(S) for S in I.combinations(V,k+1-z))
 row=r['fixedrow'];assert 0<=row<n
 C.extend((var(row,c) if c<f[row] else -var(row,c),) for c in range(k))
 for part in r['parts']:
  assert len(part)==n and set(part)==set(range(max(part)+1))
  assert all(part[a]!=part[b] for a,b in G)
  for P in I.permutations(range(k),max(part)+1):
   if P[part[row]]>=f[row]:C.append(tuple(var(v,P[part[v]]) for v in range(n)))
 return f'p cnf {n*k} {len(C)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in C)
if __name__=='__main__':
 mode=sys.argv[1];R=[json.loads(l) for l in open(sys.argv[2])]
 assert [r['i'] for r in R]==list(range(33 if mode=='all' else 798))
 print('coverage',mode,check_cases(R,mode),file=sys.stderr)
 lo,hi=map(int,sys.argv[3:5])
 for r in R[lo:hi]:
  data=cnf(r,mode)
  if data is None:
   print(r['i'],'DIRECT_EXCEPTION',flush=True);continue
  with tempfile.TemporaryDirectory(prefix='q22j13-') as d:
   a=d+'/g.cnf';b=d+'/g.drat';open(a,'w').write(data)
   ca=subprocess.run(['/tmp/cadical-rel-1.7.4/build/cadical','--no-binary',a,b],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
   assert ca.returncode==20,(r,ca.returncode)
   dr=subprocess.run(['/tmp/drat-trim-master/drat-trim',a,b],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
   assert dr.returncode==0 and b's VERIFIED' in dr.stdout
   print(r['i'],'VERIFIED',hashlib.sha256(data.encode()).hexdigest(),hashlib.sha256(open(b,'rb').read()).hexdigest(),len(data),os.path.getsize(b),flush=True)
