#!/usr/bin/env python3
# Independently validate exterior list case coverage and CEGAR partition clauses,
# then produce/replay pinned solver proof (no PySAT).
import itertools as I,json,sys,subprocess,hashlib,tempfile,os
from collections import Counter
E=tuple(p for p in I.combinations(range(8),2) if min(p)<4)
def check_cases(R):
 expected={(frozenset(A),frozenset(H)) for r in range(4) for A in I.combinations(E,r) for H in I.combinations(range(8),8-2*r) if max(H)>=4}
 got=set()
 perms=[a+b for a in I.permutations(range(4)) for b in I.permutations(range(4,8))]
 for r in R:
  A=[p for i,p in enumerate(E) if r['R']>>i&1]
  H=[v for v in range(8) if r['H']>>v&1]
  orbit={(frozenset(tuple(sorted((p[x],p[y]))) for x,y in A),frozenset(p[x] for x in H)) for p in perms}
  assert not orbit&got, r['i']
  got|=orbit
 assert got==expected,(len(got),len(expected))
 return len(got)
def cnf(r):
 A={p for i,p in enumerate(E) if r['R']>>i&1};G=set(E)-A
 H={i for i in range(8) if r['H']>>i&1}
 f=[(0 if i<4 else 3)+int(i in H)+sum(i in p for p in A) for i in range(8)]
 assert f==r['f']
 if 7 in f:
  assert r['status']=='EMPTY_LIST' and r['i'] in (271,272,275)
  return None
 assert r['status']=='ALL_COLOURABLE'
 C=[]
 def var(i,c):return 7*i+c+1
 for i,k in enumerate(f):
  V=[var(i,c) for c in range(7)]
  if k<7:C.extend(tuple(-v for v in S) for S in I.combinations(V,k+1))
  if k>0:C.extend(tuple(S) for S in I.combinations(V,8-k))
 row=r['fixedrow'];assert 0<=row<8
 C.extend((var(row,c) if c<f[row] else -var(row,c),) for c in range(7))
 for part in r['parts']:
  assert len(part)==8
  assert set(part)==set(range(max(part)+1))
  assert all(part[a]!=part[b] for a,b in G)
  for P in I.permutations(range(7),max(part)+1):
   if P[part[row]]>=f[row]:
    C.append(tuple(var(v,P[part[v]]) for v in range(8)))
 return f'p cnf 56 {len(C)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in C)
if __name__=='__main__':
 R=[json.loads(l) for l in open(sys.argv[1])]
 assert [r['i'] for r in R]==list(range(297))
 print('coverage',check_cases(R),file=sys.stderr)
 lo,hi=map(int,sys.argv[2:4])
 for r in R[lo:hi]:
  data=cnf(r)
  if data is None:
   print(r['i'],'EMPTY_VERIFY',flush=True);continue
  with tempfile.TemporaryDirectory(prefix='q21listcert-') as d:
   a=d+'/a.cnf';b=d+'/a.drat';open(a,'w').write(data)
   ca=subprocess.run(['/tmp/cadical-rel-1.7.4/build/cadical','--no-binary',a,b],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
   assert ca.returncode==20,(r,ca.returncode)
   dr=subprocess.run(['/tmp/drat-trim-master/drat-trim',a,b],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
   assert dr.returncode==0 and b's VERIFIED' in dr.stdout
   print(r['i'],'VERIFIED',hashlib.sha256(data.encode()).hexdigest(),hashlib.sha256(open(b,'rb').read()).hexdigest(),len(data),os.path.getsize(b),flush=True)
