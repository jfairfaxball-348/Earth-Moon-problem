#!/usr/bin/env python3
# Check independent graph legality and exact forbidden cardinalities, then regenerate and DRAT-check.
import json,glob,itertools as I,sys,os,subprocess,tempfile,collections,hashlib
E=[(i,j) for i in range(5) for j in range(i+1,9)]
def clauses(d):
 R,H=d['R'],d['H']
 f=[min(6,((H>>i)&1)+sum(1 for k,p in enumerate(E) if i in p and R>>k&1)+(2 if i>=5 else -1))for i in range(9)]
 assert f==d['f'] and min(f)>=0
 C=[]
 def b(i,k):return 1+7*i+k
 # Direct combination exact constraints (no external SAT encoder).
 for i,k in enumerate(f):
  for S in I.combinations(range(7),k+1):C.append([-b(i,c)for c in S])
  for S in I.combinations(range(7),8-k):C.append([b(i,c)for c in S])
 for p in d['parts']:
  assert all(0<=c<7 for c in p) and len(p)==9
  assert all(p[i]!=p[j] for k,(i,j) in enumerate(E)if not(R>>k&1))
  for pat in I.permutations(range(7),max(p)+1):
   C.append([b(i,pat[p[i]]) for i in range(9)])
 return 'p cnf 63 %d\n'%len(C)+''.join(' '.join(map(str,c))+' 0\n' for c in C)
def check(d):
 s=clauses(d);sha=hashlib.sha256(s.encode()).hexdigest()
 with tempfile.TemporaryDirectory() as t:
  c=t+'/x.cnf';p=t+'/x.drat';open(c,'w').write(s)
  r=subprocess.run(['/tmp/cadical-rel-1.7.4/build/cadical','-q',c,p],stdout=subprocess.PIPE)
  if r.returncode!=20:raise RuntimeError((d['i'],r.returncode,r.stdout))
  r=subprocess.run(['/tmp/drat-trim-master/drat-trim',c,p],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  if r.returncode or b'VERIFIED' not in r.stdout:raise RuntimeError((d['i'],r.stdout))
 return (d['i'],sha)
if __name__=='__main__':
 D=sorted([json.loads(l)for f in glob.glob('/tmp/o23j14repair/*.jsonl')for l in open(f)],key=lambda d:d['i'])
 assert len(D)==1118 and all(d['status']=='ALL_COLOURABLE' for d in D)
 # Ensure exactly one certificate per independently regenerated structural orbit.
 A=[(int(l.split()[0]),int(l.split()[1]),int(l.split()[2]),l.split()[3:])for l in open('/tmp/o23j14alt.txt')]
 assert sorted(A)==sorted((d['r'],d['R'],d['H'],d['profiles'])for d in D)
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(max_workers=6) as pool:
  for i,sha in pool.map(check,D):print(i,sha,flush=True)
