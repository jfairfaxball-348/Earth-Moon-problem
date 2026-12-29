#!/usr/bin/env python3
import itertools as I,json,sys,tempfile,subprocess,hashlib,collections
from concurrent.futures import ProcessPoolExecutor
N=9;ALL=(1<<N)-1
def adj(g):
 A=[0]*N;bits=[(ord(c)-63)>>i&1 for c in g[1:]for i in range(5,-1,-1)]
 for k,(i,j)in enumerate((i,j)for j in range(1,N)for i in range(j)):
  if bits[k]:A[i]|=1<<j;A[j]|=1<<i
 return A
def proof(row):
 g,H,d=row;D=adj(g);A=[ALL^D[i]^(1<<i)for i in range(N)];f=[7-A[i].bit_count()+(H>>i&1)for i in range(N)]
 def b(i,c):return 1+7*i+c
 C=[]
 for i,k in enumerate(f):
  C.extend([-b(i,c)for c in P]for P in I.combinations(range(7),k+1))
  C.extend([b(i,c)for c in P]for P in I.combinations(range(7),8-k))
 assert d['status']=='REDUCIBLE'
 for p in d['data']:
  assert len(p)==N and max(p)<7 and set(p)==set(range(max(p)+1))
  assert all(p[i]!=p[j]or (D[i]>>j&1)for i,j in I.combinations(range(N),2))
  C.extend([b(i,P[p[i]])for i in range(N)]for P in I.permutations(range(7),max(p)+1))
 s='p cnf 63 %d\n'%len(C)+''.join(' '.join(map(str,c))+' 0\n'for c in C)
 with tempfile.TemporaryDirectory()as t:
  f=t+'/a.cnf';p=t+'/a.drat';open(f,'w').write(s)
  r=subprocess.run(['/tmp/cadical-rel-1.7.4/build/cadical','-q',f,p],stdout=subprocess.PIPE);assert r.returncode==20
  r=subprocess.run(['/tmp/drat-trim-master/drat-trim',f,p],stdout=subprocess.PIPE,stderr=subprocess.STDOUT);assert b's VERIFIED'in r.stdout
 return g,H,hashlib.sha256(s.encode()).hexdigest()
def tarjan(A,S):
 disc=[0]*N;low=[0]*N;stack=[];t=0;ok=True
 def dfs(u,p):
  nonlocal t,ok
  t+=1;disc[u]=low[u]=t
  for v in range(N):
   if v==p or not((S&A[u])>>v&1):continue
   if not disc[v]:
    stack.append((u,v));dfs(v,u);low[u]=min(low[u],low[v])
    if low[v]>=disc[u]:
     deg=collections.Counter();e=0
     while True:
      x,y=stack.pop();deg[x]+=1;deg[y]+=1;e+=1
      if(x,y)==(u,v):break
     k=len(deg)
     ok&=(2*e==k*(k-1)or(k%2 and all(d==2 for d in deg.values())))
   elif disc[v]<disc[u]:stack.append((u,v));low[u]=min(low[u],disc[v])
 for u in range(N):
  if S>>u&1 and not disc[u]:dfs(u,-1)
 return ok
def autos(D):
 # Independent adjacency backtracking grouped by degree and already assigned neighbours.
 dg=[d.bit_count()for d in D];order=sorted(range(N),key=lambda i:(sum(x==dg[i]for x in dg),-dg[i]));p=[-1]*N
 def go(k,U):
  if k==N:yield p[:];return
  u=order[k]
  for v in range(N):
   if U>>v&1 or dg[u]!=dg[v]:continue
   if any((D[u]>>w&1)!=(D[v]>>p[w]&1)for w in order[:k]):continue
   p[u]=v;yield from go(k+1,U|(1<<v))
 yield from go(0,0)
def quick(D,H):
 f=[D[i].bit_count()-1+(H>>i&1)for i in range(N)]
 assert min(f)>=0
 # Independent generate all 7-part partitions by independent class cover in D.
 def rec(S,k,L):
  if not S:
   if k==0:return all(x>=i for i,x in enumerate(sorted(L),1))
   return False
  if S.bit_count()<k or k<1:return False
  u=(S&-S).bit_length()-1
  for n in range(1,min(3,S.bit_count()-k+1)+1):
   for R in I.combinations([v for v in range(N)if v!=u and S>>v&1 and D[u]>>v&1],n-1):
    if any(not(D[v]>>w&1)for v,w in I.combinations(R,2)):continue
    T=(u,)+R;M=sum(1<<v for v in T)
    if rec(S^M,k-1,L+[max(0,7-sum(f[v]for v in T))]):return True
  return False
 return rec(ALL,7,[])
def coverage():
 Ds={d['g']:d for l in open('/tmp/terminal9cases.jsonl')for d in [json.loads(l)]}
 Q={d['g']:d for l in open('/tmp/terminal9quick.jsonl')for d in [json.loads(l)]}
 R={(d['g'],d['H']):d for l in open('/tmp/terminal9list.jsonl')for d in [json.loads(l)]}
 count=collections.Counter()
 for g in subprocess.check_output(['/tmp/nauty2_8_9/geng','-q','-D3','9']).decode().splitlines():
  D=adj(g);A=[ALL^D[i]^(1<<i)for i in range(N)];V=range(N)
  def clique(S):return all(A[i]>>j&1 for i,j in I.combinations(S,2))
  if any(clique(S)for S in I.combinations(V,8)):count['K8']+=1;continue
  if any(clique(S)and sum(sum(A[v]>>u&1 for u in S)>=5 for v in V if v not in S)>=2 for S in I.combinations(V,7)):count['heavy']+=1;continue
  # K7-minus-edge core forced high via all seven-subsets.
  force=sum(1<<u for u in V if D[u]==0)
  for S in I.combinations(V,7):
   missing=[(u,v)for u,v in I.combinations(S,2)if D[u]>>v&1]
   if len(missing)==1:
    force|=sum(1<<i for i in S if i not in missing[0])
  flags=[H for H in range(1<<N)if H&force==force and all(not(H>>u&1)or D[u].bit_count()<3 for u in V)and tarjan(A,ALL^H)]
  P=[(X,Y)for X,Y in I.combinations_with_replacement(flags,2)if all(((X>>u)&1)+((Y>>u)&1)<=A[u].bit_count()-5 for u in V)]
  if not P:assert g not in Ds;count['nopair']+=1;continue
  perms=list(autos(D));Hs={x for p in P for x in p};canon={H:min(sum(1<<p[u]for u in V if H>>u&1)for p in perms)for H in Hs}
  Ps=set(tuple(sorted((canon[X],canon[Y])))for X,Y in P);HH=set(canon.values())
  assert HH==set(Ds[g]['H']);assert Ps==set(map(tuple,Ds[g]['P']))
  # Need not independently prove every quick flag in case exact other member reduces.
  for H in HH:
   if(g,H)in R:count['exact']+=1
   else:assert quick(D,H);count['quick']+=1
  count['graphs']+=1;count['pairs']+=len(Ps)
 print('COVERAGE',count,flush=True)
if __name__=='__main__':
 if len(sys.argv)>1 and sys.argv[1]=='coverage':coverage()
 else:
  jobs=[(d['g'],d['H'],d)for l in open('/tmp/terminal9list.jsonl')for d in [json.loads(l)]]
  with ProcessPoolExecutor(max_workers=6)as p:
   for r in p.map(proof,jobs):print(json.dumps(r),flush=True)
