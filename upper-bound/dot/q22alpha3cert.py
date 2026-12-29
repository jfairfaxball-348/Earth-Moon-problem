#!/usr/bin/env python3
# Independent transparent CNF generation for order22 alpha3 complements.
import itertools as I,sys,hashlib,os,subprocess,tempfile
N=22
def make(case):
 h,z,b,a=[(1,0,[5,5,5],[2,1,1]),(0,0,[5,5,4],[2,2,1]),(0,1,[5,5,5],[1,1,1])][case]
 # Unlike primary ordering, interleave the single and double types.
 typ=[]
 for i in range(3):typ+= [('A',i)]*a[i]+[('B',i)]*b[i]
 typ += [('Z',0)]*z
 typ=[('T',i) for i in range(3)]+typ
 fixed={};var={}
 for u,v in I.combinations(range(N),2):
  X,Y=typ[u],typ[v]
  if X[0]==Y[0]=='T':fixed[u,v]=1
  elif X[0]=='T':
   k=X[1];fixed[u,v]=int(Y==('A',k) or (Y[0]=='B' and Y[1]!=k))
  elif X==Y and X[0]=='B':fixed[u,v]=0
  else:var[u,v]=len(var)+1
 V=len(var);flags=list(range(V+1,V+1+N));V+=N;C=[]
 def clause(*L):C.append(L)
 def atmost(L,cap):
  nonlocal V
  if cap<0:clause();return
  if cap>=len(L):return
  prev={}
  for x in L:
   new={}
   for j in range(1,min(cap+1,len(prev)+1)+1):
    V+=1;new[j]=V
    if j in prev:clause(-prev[j],V)
    if j==1:clause(-x,V)
    elif j-1 in prev:clause(-prev[j-1],-x,V)
   prev=new
  clause(-prev[cap+1])
 for v in range(N):
  base=sum(value for p,value in fixed.items() if v in p)
  L=[x for p,x in var.items() if v in p]+[-flags[v]]
  # Count all these literals exactly 14-base.
  k=14-base
  atmost(L,k);atmost([-x for x in L],len(L)-k)
 if h:
  clause(flags[0]);clause(-flags[1]);clause(-flags[2]);atmost(flags,6)
 else:
  for x in flags:clause(-x)
 for p in I.combinations(range(N),2):
  u,v=p
  if p in var:clause(-flags[u],-flags[v],-var[p])
  elif fixed[p]:clause(-flags[u],-flags[v])
 for k,val in [(4,1),(7,0)]:
  for U in I.combinations(range(N),k):
   L=[]
   for p in I.combinations(U,2):
    if p in fixed:
     if fixed[p]!=val:break
    else:L.append(-var[p] if val else var[p])
   else:clause(*L)
 return f'p cnf {V} {len(C)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in C)
if __name__=='__main__':
 for k in range(3):
  data=make(k)
  with tempfile.TemporaryDirectory(prefix='q22alpha3-') as d:
   a=d+'/g.cnf';p=d+'/g.drat';open(a,'w').write(data)
   c=subprocess.run(['/tmp/cadical-rel-1.7.4/build/cadical','--no-binary',a,p],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
   assert c.returncode==20,(k,c.stdout)
   r=subprocess.run(['/tmp/drat-trim-master/drat-trim',a,p],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
   assert r.returncode==0 and b's VERIFIED' in r.stdout
   print(k,'VERIFIED',hashlib.sha256(data.encode()).hexdigest(),hashlib.sha256(open(p,'rb').read()).hexdigest(),len(data),os.path.getsize(p),flush=True)
