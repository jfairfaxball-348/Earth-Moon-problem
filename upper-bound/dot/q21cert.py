#!/usr/bin/env python3
# Standalone verifier for order21 near-factor partition constraints.
# No PySAT/networkx. Enumerate row masks independently, use transparent unary counters.
import itertools as I,sys,subprocess,os,hashlib,tempfile,json
from collections import Counter
def get_types(kind):
 rE={(0,1)} if kind==1 else {(0,1),(1,2)}
 T=set()
 for rows in I.product(range(8),repeat=3):
  if any(r.bit_count()>2 for r in rows):continue
  cols=tuple(sorted(sum(((r>>j)&1)<<i for i,r in enumerate(rows)) for j in range(3)))
  adj=[0]*6
  E=rE|set(I.combinations((3,4,5),2))|{(i,j+3) for i,r in enumerate(rows) for j in range(3) if r>>j&1}
  for a,b in E:adj[a]|=1<<b;adj[b]|=1<<a
  def clique(U):return all(adj[v]&(U^(1<<v))==U^(1<<v) for v in range(6) if U>>v&1)
  if any(clique(sum(1<<v for v in S)) for S in I.combinations(range(6),4)):continue
  if any(clique(sum(1<<v for v in S)) and clique(63^sum(1<<v for v in S)) for S in I.combinations(range(6),3) if 0 in S):continue
  T.add((cols,tuple(2-r.bit_count() for r in rows)))
 return sorted(T)
def lists(kind,T):
 budget=(1,1,0) if kind==1 else (1,2,1)
 # Not all C(60+5,6); restrict individual types first, recursively accumulate deficits.
 candidates=[i for i,(c,D) in enumerate(T) if all(a<=b for a,b in zip(D,budget))]
 out=[]
 def rec(S,D,start):
  if len(S)==6:
   out.append((D,tuple(S)));return
  for j in range(start,len(candidates)):
   i=candidates[j];Q=tuple(a+b for a,b in zip(D,T[i][1]))
   if all(a<=b for a,b in zip(Q,budget)):rec(S+[i],Q,j)
 rec([], (0,0,0),0)
 return sorted(out)
def produce(kind,T,M):
 N=21
 var={};fixed={}
 rE={(0,1)} if kind==1 else {(0,1),(1,2)}
 for a,b in I.combinations(range(N),2):
  if b<3:fixed[a,b]=int((a,b) in rE)
  elif a<3:fixed[a,b]=int(bool(T[M[(b-3)//3]][0][(b-3)%3]>>a&1))
  elif (a-3)//3==(b-3)//3:fixed[a,b]=1
  else:var[a,b]=len(var)+1
 V=len(var);C=[]
 def clause(l):
  C.append(tuple(l))
 # At most cap of the signed literals L may hold. S(i,j) is a one-way
 # forced indicator for >=j true literals of first i; forbid overflow.
 def atmost(L,cap):
  nonlocal V
  if cap<0:clause([]);return
  if cap>=len(L):return
  last={}
  for lit in L:
   new={}
   for j in range(1,min(cap+1,len(last)+1)+1):
    V+=1;new[j]=V
    if j in last:clause([-last[j],V])
    if j==1:clause([-lit,V])
    elif j-1 in last:clause([-last[j-1],-lit,V])
   last=new
  clause([-last[cap+1]])
 for w in range(N):
  base=sum(k for p,k in fixed.items() if w in p)
  L=[v for p,v in var.items() if w in p]
  atmost(L,13-base)
  atmost([-x for x in L],len(L)-(12-base))
 def require_not_all(P,value):
  L=[]
  for a,b in P:
   p=(min(a,b),max(a,b))
   if p in fixed:
    if fixed[p]!=value:return
   else:L.append(-var[p] if value else var[p])
  clause(L)
 for U in I.combinations(range(N),4):require_not_all(I.combinations(U,2),1)
 # An independent seven-set cannot contain two from any fixed triangle;
 # enumerate all candidates by directly choosing eligible subsets.
 for R in I.chain(I.combinations(range(3),1),I.combinations(range(3),2),I.combinations(range(3),3)):
  for groups in I.combinations(range(6),7-len(R)):
   for vertices in I.product(*(range(3+3*g,6+3*g) for g in groups)):
    require_not_all(I.combinations(R+vertices,2),0)
 # Enumerate possible triangles in each nine-set, then exact-cover
 # recursively. Existing nonedges prune candidates. Every cover would
 # extend to full factor with four untouched original triangles.
 for g,h in I.combinations(range(6),2):
  U=(0,1,2)+tuple(range(3+3*g,6+3*g))+tuple(range(3+3*h,6+3*h))
  tr=[]
  for t in I.combinations(U,3):
   P=list(I.combinations(t,2))
   if any(p in fixed and not fixed[p] for p in P):continue
   tr.append((set(t),P))
  def rec(R,P):
   if not R:require_not_all(P,1);return
   a=min(R)
   for t,A in tr:
    if a in t and t<=R:rec(R-t,P+A)
  rec(set(U),[])
 out=f'p cnf {V} {len(C)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in C)
 return out
if __name__=='__main__':
 kind,start,end=map(int,sys.argv[1:4])
 T=get_types(kind);M=lists(kind,T)
 if len(sys.argv)==5 and sys.argv[4]=='list':
  print(json.dumps([T,M]));sys.exit()
 for i in range(start,min(end,len(M))):
  D,S=M[i]
  if kind==2 and D[1]==0:
   print(kind,i,'DEG14_DIRECT',flush=True);continue
  cnf=produce(kind,T,S)
  sha=hashlib.sha256(cnf.encode()).hexdigest()
  with tempfile.TemporaryDirectory(prefix='q21cert-') as d:
   f=d+'/g.cnf';p=d+'/g.drat';open(f,'w').write(cnf)
   cad=subprocess.run(['/tmp/cadical-rel-1.7.4/build/cadical','--no-binary',f,p],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
   if cad.returncode!=20:
    print(kind,i,'NOT_UNSAT',cad.returncode,sha,flush=True);continue
   drat=subprocess.run(['/tmp/drat-trim-master/drat-trim',f,p],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
   status='VERIFIED' if b's VERIFIED' in drat.stdout and drat.returncode==0 else 'FAIL'
   proofsha=hashlib.sha256(open(p,'rb').read()).hexdigest()
   print(kind,i,status,sha,proofsha,len(cnf),os.path.getsize(p),flush=True)
