#!/usr/bin/env python3
import itertools as I,json,sys,tempfile,subprocess,hashlib,collections
from concurrent.futures import ProcessPoolExecutor
N=11;ALL=(1<<N)-1
def adj(g):
 A=[0]*N;bits=[(ord(c)-63)>>i&1 for c in g[1:]for i in range(5,-1,-1)]
 for k,(i,j)in enumerate((i,j)for j in range(1,N)for i in range(j)):
  if bits[k]:A[i]|=1<<j;A[j]|=1<<i
 return A
def proof(row):
 from pysat.formula import CNF,IDPool
 from pysat.card import CardEnc,EncType
 g,H,d=row;D=adj(g);A=[ALL^D[i]^(1<<i)for i in range(N)];f=[7-A[i].bit_count()+(H>>i&1)for i in range(N)]
 V=IDPool(start_from=78);C=CNF()
 def b(i,c):return 1+7*i+c
 for i,k in enumerate(f):
  C.extend([-b(i,c)for c in P]for P in I.combinations(range(7),k+1))
  C.extend([b(i,c)for c in P]for P in I.combinations(range(7),8-k))
 i=max(range(N),key=lambda i:min(f[i],7-f[i]))
 for c in range(7):C.append([b(i,c)if c<f[i]else -b(i,c)])
 assert d['status']=='REDUCIBLE'
 for p in d['data']:
  assert len(p)==N and max(p)<7 and set(p)==set(range(max(p)+1))
  assert all(p[i]!=p[j]or (D[i]>>j&1)for i,j in I.combinations(range(N),2))
  # Exact Hall witness for partition uncolourability: chosen classes X and
  # common forbidden colours Y, with |X|+|Y|>=8, completely blocked on XxY.
  X=[V.id()for j in range(max(p)+1)];Y=[V.id()for c in range(7)]
  C.extend(CardEnc.atleast(X+Y,8,vpool=V,encoding=EncType.seqcounter).clauses)
  for j,x in enumerate(X):
   for c,y in enumerate(Y):C.append([-x,-y]+[b(i,c)for i in range(N)if p[i]==j])
 s='p cnf %d %d\n'%(max(77,C.nv),len(C.clauses))+''.join(' '.join(map(str,c))+' 0\n'for c in C.clauses)
 with tempfile.TemporaryDirectory()as t:
  f=t+'/a.cnf';p=t+'/a.drat';open(f,'w').write(s)
  r=subprocess.run(['/tmp/cadical-rel-1.7.4/build/cadical','-q',f,p],stdout=subprocess.PIPE);assert r.returncode==20
  r=subprocess.run(['/tmp/drat-trim-master/drat-trim',f,p],stdout=subprocess.PIPE,stderr=subprocess.STDOUT);assert b's VERIFIED'in r.stdout
 return g,H,hashlib.sha256(s.encode()).hexdigest()
if __name__=='__main__':
 D={}
 for f in ['/tmp/terminal11list.jsonl','/tmp/terminal11list_rest.jsonl']:
  for l in open(f):
   d=json.loads(l);D[d['g'],d['H']]=d
 import glob
 P=[]
 for f in glob.glob('/tmp/terminal11runs/*.txt'):
  for l in open(f):
   t=l.split();P.extend((t[0],tuple(map(int,p.split(':'))))for p in t[2:])
 choose=set()
 for g,p in P:
  valid=[h for h in p if (g,h)in D and D[g,h]['status']=='REDUCIBLE'];assert valid
  choose.add((g,min(valid,key=lambda h:len(D[g,h]['data']))))
 jobs=[(g,H,D[g,H])for g,H in sorted(choose)]
 from concurrent.futures import as_completed
 with ProcessPoolExecutor(max_workers=6)as pool:
  fs=[pool.submit(proof,j)for j in jobs]
  for f in as_completed(fs):print(json.dumps(f.result()),flush=True)
 print('ALL_PAIRS_COVERED',len(P),'CERTIFICATES',len(jobs),flush=True)
