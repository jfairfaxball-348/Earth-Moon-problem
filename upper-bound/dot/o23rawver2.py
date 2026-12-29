#!/usr/bin/env python3
# Transparent independent CNF: every variable-count condition uses exact unary recurrence.
# No PySAT, no networkx. Structural constraints and Hall obstruction proofs.
import itertools as I,json,os,sys,tempfile,subprocess,hashlib,glob
E=[(i,j) for i in range(6) for j in range(i+1,10)]
class CNF:
 def __init__(self):self.n=0;self.C=[];self.memo={};self.true=self.new();self.add([self.true])
 def new(self):self.n+=1;return self.n
 def add(self,L):self.C.append(list(L))
 def atleast(self,L,k):
  L=tuple(L)
  if k<=0:return self.true
  if k>len(L):return -self.true
  key=(L,k)
  if key in self.memo:return self.memo[key]
  u=self.atleast(L[:-1],k);v=self.atleast(L[:-1],k-1);x=L[-1];z=self.new()
  # z <=> u OR (v AND x)
  self.add([-u,z]);self.add([-v,-x,z]);self.add([-z,u,v]);self.add([-z,u,x])
  self.memo[key]=z;return z
 def ge(self,L,k,guard=[]):self.add(guard+[self.atleast(L,k)])
 def le(self,L,k,guard=[]):self.add(guard+[-self.atleast(L,k+1)])
 def out(self):return 'p cnf %d %d\n'%(self.n,len(self.C))+''.join(' '.join(map(str,c))+' 0\n'for c in self.C)
def base(EE,g,hu,j):
 C=CNF();m={p:C.new()for p in E};H=set(range(hu))|set(range(6,6+g));h=len(H);HJ=2*EE-161-h
 if not 0<=HJ<=13:C.add([])
 C.le(list(m.values()),EE-j-31-h)
 for u in range(6):C.ge([x for p,x in m.items()if u in p],2-int(u in H))
 high=[m[p]for p in E if p[1]>=6 and p[1]in H];low=[m[p]for p in E if p[1]>=6 and p[1]not in H]
 if g<=2:C.ge(high+high+low,2*HJ-3*g-4)
 elif g==3:C.ge(high,HJ-6)
 for S in I.combinations(range(10),4):
  if len(set(S)&H)>g:C.add([-m[p]for p in I.combinations(S,2)if p in m])
 for t in range(6,10):C.add([m[p]for p in I.combinations(tuple(range(6))+(t,),2)])
 for S in I.combinations([v for v in range(10)if v not in H],4):
  P=list(I.combinations(S,2))
  for R in [(p,)for p in P]+[(a,b)for a,b in I.combinations(P,2)if not(set(a)&set(b))]:
   if any(p not in m and p not in R for p in P):continue
   C.add([-m[p] if p in R else m[p]for p in P if p in m])
 return C,m,H
def connected(S,edges):
 if not S:return True
 R={min(S)}
 while True:
  new=R|{v for u,v in edges if u in R and v in S}|{u for u,v in edges if v in R and u in S}
  if new==R:return R==set(S)
  R=new
def gallai_clause(c,m,H):
 # original solver's m variables 1..39 in E order; our variables shifted by true constant.
 ps={E[abs(x)-1]:x for x in c};S={v for p in ps for v in p}
 assert not(S&H) and set(ps)=={p for p in I.combinations(sorted(S),2)if p in m}
 G={p for p,x in ps.items()if x>0}
 assert len(S)>2 and connected(S,G) and all(connected(S-{u},G)for u in S)
 assert len(G)!=len(S)*(len(S)-1)//2
 assert not(len(S)%2 and all(sum(u in p for p in G)==2 for u in S))
 return [m[p]if x>0 else -m[p] for p,x in ps.items()]
def list_proof(d,mode):
 EE,g,hu=d['E'],d['g'],d['hu'];C,m,H=base(EE,g,hu,43 if mode=='raw'else 42)
 if d['status']=='DIRECT':return C
 if mode=='raw':U=list(range(10));k=7;exception=None
 else:
  t=6 if d['hi'] else 6+g
  if t>=10:C.add([]);return C
  U=list(range(6))+[t];k=6;exception=t
 b={u:[C.new()for c in range(k)]for u in U}
 for u in U:
  C.le(b[u]+[-x for p,x in m.items()if u in p],7+int(u in H)-(u==exception))
  C.le(b[u],k-1)
 if mode=='raw':
  # All structural conditions invariant within high/low U/T classes: order missing degrees.
  for group in [list(range(hu)),list(range(hu,6)),list(range(6,6+g)),list(range(6+g,10))]:
   for u,v in zip(group,group[1:]):
    Lu=[x for p,x in m.items()if u in p];Lv=[x for p,x in m.items()if v in p]
    for d0 in range(1,len(Lu)+1):C.add([C.atleast(Lu,d0),-C.atleast(Lv,d0)])
  # Palette columns lex sorted by exact prefix equality.
  for c in range(k-1):
   eq=C.true
   for u in U:
    x,y=b[u][c],b[u][c+1];C.add([-eq,x,-y]);z=C.new()
    C.add([-z,eq]);C.add([-z,-x,y]);C.add([-z,x,-y])
    C.add([-eq,-x,-y,z]);C.add([-eq,x,y,z]);eq=z
  # Any nonempty-list obstruction contains a minimal induced obstruction S.
  # Each remaining vertex needs at least its list length in neighbours in S.
  # Summed boundary missing-edge constraints imply only the following sizes.
  selectors=[]
  for msk in range(1<<10):
   S=[u for u in U if msk>>u&1];nu=sum(u<6 for u in S);nt=len(S)-nu
   if len(S)<2 or not nu:continue
   bound=nu*(10-nu-2*nt)+6*nt
   if bound>14:continue
   z=C.new();selectors.append(z)
   for u in S:
    C.ge(b[u]+[-x for p,x in m.items()if u in p and all(v in S for v in p)],k,[-z])
  C.add(selectors)
  for c in d['gcuts']:C.add(gallai_clause(c,m,H))
 else:
  for c in range(k-1):C.add([b[exception][c],-b[exception][c+1]])
  for u in range(6):
   for c in range(k):C.add([m[u,exception]]+[-b[u][d]for d in range(k)if d!=c]+[-b[exception][d]for d in range(k)if d!=c])
 for p in d['parts']:
  assert len(p)==len(U) and set(p)==set(range(max(p)+1)) and max(p)<k
  G=[-m[u,v]for i,u in enumerate(U)for l,v in enumerate(U[i+1:],i+1)if p[i]==p[l]and(u,v)in m]
  x=[C.new()for j in range(max(p)+1)];y=[C.new()for c in range(k)]
  C.ge(x+y,k+1,G)
  for j,a in enumerate(x):
   for c,z in enumerate(y):C.add(G+[-a,-z]+[b[u][c]for i,u in enumerate(U)if p[i]==j])
 return C
def empty_proof(spec):
 EE,g,hu,mode=spec;C,m,H=base(EE,g,hu,45 if mode=='late'else 42 if mode=='double42'else 43)
 x=[]
 for u in range(10):
  threshold=(8 if mode=='double42'else 9) if u<6 else 6
  v=C.new();x.append(v)
  C.ge([a for p,a in m.items()if u in p],threshold-int(u in H),[-v])
 if mode=='U':C.ge(x[:6],1)
 elif mode=='multi':C.ge(x,2)
 elif mode=='late':C.ge(x,1)
 elif mode=='double42':C.ge(x[:6],1);C.ge(x[6:],1)
 else:assert False
 return C
def pair42_proof(spec):
 EE,g,hu,mode=spec;C,m,H=base(EE,g,hu,43 if mode=='late'else 42);x=[]
 for u in range(6):
  for t in range(6,10):
   v=C.new();x.append(v);C.add([-v,-m[u,t]])
   C.ge([a for p,a in m.items()if u in p],7-int(u in H),[-v])
   C.ge([a for p,a in m.items()if t in p],5-int(t in H),[-v])
   if mode=='invalid' and EE==88 and g==3 and t in H:
    C.ge([a for p,a in m.items()if u in p],8-int(u in H),[-v])
 C.ge(x,2 if mode=='multi'else 1)
 return C
def check(job):
 mode,row=job
 C=empty_proof(row)if mode=='empty'else pair42_proof(row)if mode=='pair42'else list_proof(row,mode)
 data=C.out();sha=hashlib.sha256(data.encode()).hexdigest()
 with tempfile.TemporaryDirectory()as t:
  f=t+'/x.cnf';p=t+'/x.drat';open(f,'w').write(data)
  r=subprocess.run(['/tmp/cadical-rel-1.7.4/build/cadical','-q',f,p],stdout=subprocess.PIPE)
  if r.returncode!=20:return mode,row,'FAIL',r.returncode,r.stdout.decode()
  r=subprocess.run(['/tmp/drat-trim-master/drat-trim',f,p],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  if b's VERIFIED'not in r.stdout or r.returncode not in (0,1):return mode,row,'DRAT_FAIL',r.returncode,r.stdout.decode()
 return mode,tuple(row)if mode in ('empty','pair42')else tuple(row.get(x)for x in ['E','g','hu','hi']),sha,len(C.C),C.n
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 mode=sys.argv[1]
 if mode=='pair42':jobs=[(mode,s)for s in I.product([87,88],range(1,5),range(7),['invalid','late','multi'])]
 elif mode=='empty':jobs=[(mode,s)for s in I.product([87,88],range(1,5),range(7),['U','multi','late','double42'])]
 else:
  D='/tmp/o23rawmerged'if mode=='raw'else'/tmp/o23j42sat'
  jobs=[]
  for f in sorted(glob.glob(D+'/*.json')):
   if os.path.getsize(f)==0:continue
   d=json.load(open(f))
   if d['status']in ['UNSAT','DIRECT']:jobs.append((mode,d))
 with ProcessPoolExecutor(max_workers=5)as p:
  for r in p.map(check,jobs):print(json.dumps(r),flush=True)
