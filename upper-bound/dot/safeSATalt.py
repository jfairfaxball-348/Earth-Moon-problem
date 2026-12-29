#!/usr/bin/env python3
# Standalone independent exact CNF generation and DRAT replay for unique K7 order22.
# No PySAT. No symmetry breaking on matching pairs/vertices, unlike primary.
import itertools as I,sys,subprocess,tempfile,hashlib,os,json
N=15;ALL=127;T=7;P=[(1<<(3+2*i))|(1<<(4+2*i)) for i in range(6)]
def vtx(U):return [i for i in range(N) if U>>i&1]
def types():
 # Generate private-colour incidence count types independently by iterating all three masks.
 S=set()
 for a in range(1,128):
  if a.bit_count()>5:continue
  for b in range(1,128):
   if b.bit_count()>5 or a|b==127:continue # pairwise common available
   for c in range(1,128):
    if c.bit_count()>5 or a|b|c!=127 or a&b&c or a|c==127 or b|c==127:continue
    cnt=[0]*6
    for j in range(7):
     t=((a>>j)&1)+2*((b>>j)&1)+4*((c>>j)&1);cnt[t-1]+=1
    options=[]
    for p in I.permutations(range(3)):
     z=[0]*6
     for t,num in enumerate(cnt,1):z[sum(1<<p[i] for i in range(3) if t>>i&1)-1]=num
     options.append(tuple(z))
    S.add(min(options))
 out=[]
 for cnt in sorted(S):
  F=[0]*3;c=0
  for t,num in enumerate(cnt,1):
   for _ in range(num):
    for i in range(3):
     if t>>i&1:F[i]|=1<<c
    c+=1
  out.append((cnt,F))
 return out
class CNF:
 def __init__(self):self.n=0;self.C=[]
 def var(self):self.n+=1;return self.n
 def clause(self,*L):self.C.append(L)
 def AND(self,L):
  z=self.var()
  for x in L:self.clause(-z,x)
  self.clause(z,*[-x for x in L]);return z
 def OR(self,L):
  z=self.var()
  for x in L:self.clause(-x,z)
  self.clause(-z,*L);return z
 def atmost(self,L,cap):
  if cap<0:self.clause();return
  if cap>=len(L):return
  prev={}
  for x in L:
   cur={}
   for j in range(1,min(cap+1,len(prev)+1)+1):
    v=self.var();cur[j]=v
    if j in prev:self.clause(-prev[j],v)
    if j==1:self.clause(-x,v)
    elif j-1 in prev:self.clause(-x,-prev[j-1],v)
   prev=cur
  self.clause(-prev[cap+1])
 def bound(self,L,lo,hi):self.atmost(L,hi);self.atmost([-x for x in L],len(L)-lo)
 def text(self):return f'p cnf {self.n} {len(self.C)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in self.C)
def produce(mode,F,maxswap=2,sym=False):
 C=CNF();E={p:C.var() for p in I.combinations(range(N),2)};B=[[C.var() for _ in range(7)] for _ in range(N)]
 if F is not None:
  for i in range(3):
   for j in range(7):C.clause(B[i][j] if F[i]>>j&1 else -B[i][j])
 for j in range(7):C.bound([B[i][j] for i in range(N)],1,2)
 C.bound([x for row in B for x in row],13,14)
 for i in range(N):
  C.atmost(B[i],5)
  C.bound([x for p,x in E.items() if i in p]+[-x for x in B[i]],13,14)
 for S in I.combinations(range(N),7):C.clause(*[E[p] for p in I.combinations(S,2)])
 for p in I.combinations(range(3),2):C.clause(E[p])
 # Optional exact same safe label ordering, encoded independently via equality prefix.
 if sym:
  def sortedbits(X,Y):
   eq=None
   for a,b in zip(X,Y):
    C.clause(*(([-eq] if eq else [])+[-a,b]))
    same=C.OR([C.AND([a,b]),C.AND([-a,-b])])
    eq=same if eq is None else C.AND([eq,same])
  key={i:B[i]+[E[(j,i)] for j in range(3)] for i in range(3,N)}
  for p in P:
   a,b=vtx(p);sortedbits(key[a],key[b])
  groups=[P] if mode=='empty' else ([P[:2],P[2:]] if mode=='pair' else [P[:1],P[1:]])
  for group in groups:
   for x,y in zip(group,group[1:]):sortedbits(sum((key[i] for i in vtx(x)),[]),sum((key[i] for i in vtx(y)),[]))
 good={};eligible={};tight={};collision={}
 def group(S):
  if S in good:return good[S]
  U=vtx(S);ed=[E[p] for p in I.combinations(U,2)]
  av=[C.AND(ed+[-B[i][j] for i in U]) for j in range(7)]
  eligible[S]=av;good[S]=C.OR(av)
  return good[S]
 def sole(S,j):
  group(S);key=S,j
  if key not in tight:tight[key]=C.AND([eligible[S][j]]+[-x for k,x in enumerate(eligible[S]) if k!=j])
  return tight[key]
 def coll(S,R):
  key=tuple(sorted((S,R)))
  if key not in collision:collision[key]=C.OR([C.AND([sole(S,j),sole(R,j)]) for j in range(7)])
  return collision[key]
 for p in P:C.clause(group(p))
 if mode=='empty':C.clause(-group(T))
 elif mode=='pair':C.clause(group(T));C.clause(sole(P[0],0));C.clause(sole(P[1],0))
 else:C.clause(sole(T,0));C.clause(sole(P[0],0))
 def pairs(U):
  if not U:yield ();return
  a=U&-U;R=U^a
  for b in vtx(R):
   w=a|(1<<b)
   for p in pairs(U^w):yield (w,)+p
 for k in range(maxswap+1):
  for keep in I.combinations(P,k):
   U=T|sum(keep);remain=tuple(p for p in P if p not in keep)
   for tri in I.combinations(vtx(U),3):
    S=sum(1<<x for x in tri)
    for pair in pairs(U^S):
     G=(S,)+pair+remain;assert len(G)==7
     C.clause(*([-group(p) for p in G]+[coll(a,b) for a,b in I.combinations(G,2)]))
 return C.text()
if __name__=='__main__':
 cases=[('pair',None),('tri',None)]+[('empty',F) for _,F in types()]
 if sys.argv[1]=='list':print(json.dumps(cases));sys.exit()
 lo,hi=map(int,sys.argv[1:3]);sym=bool(int(sys.argv[3])) if len(sys.argv)>3 else False
 for i,(mode,F) in enumerate(cases):
  if not lo<=i<hi:continue
  data=produce(mode,F,2,sym)
  with tempfile.TemporaryDirectory(prefix='unique22-') as d:
   f=d+'/a.cnf';p=d+'/a.drat';open(f,'w').write(data)
   ca=subprocess.run(['/tmp/cadical-rel-1.7.4/build/cadical','--no-binary',f,p],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
   if ca.returncode!=20:print(i,'NOT_UNSAT',ca.returncode,flush=True);continue
   dr=subprocess.run(['/tmp/drat-trim-master/drat-trim',f,p],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
   assert dr.returncode==0 and b's VERIFIED' in dr.stdout,(i,dr.stdout[-500:])
   print(i,'VERIFIED',hashlib.sha256(data.encode()).hexdigest(),hashlib.sha256(open(p,'rb').read()).hexdigest(),len(data),os.path.getsize(p),flush=True)

