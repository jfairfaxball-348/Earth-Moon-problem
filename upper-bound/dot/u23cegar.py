import itertools as I,sys,time,json
from pysat.solvers import Solver
from pysat.formula import CNF,IDPool
from pysat.card import CardEnc,EncType
N=16;V=IDPool();E={p:V.id(('e',p)) for p in I.combinations(range(N),2)}
P=[(4+2*i,5+2*i) for i in range(6)];T=(0,1,2);single=3
def build(maxswap):
 C=CNF();forb=[[V.id(('f',i,c)) for c in range(7)] for i in range(N)]
 for c in range(7):
  L=[forb[i][c] for i in range(N)]
  C.extend(CardEnc.atleast(L,1,vpool=V,encoding=EncType.seqcounter).clauses)
  C.extend(CardEnc.atmost(L,2,vpool=V,encoding=EncType.seqcounter).clauses)
 L=[x for row in forb for x in row]
 C.extend(CardEnc.atleast(L,13,vpool=V,encoding=EncType.seqcounter).clauses)
 C.extend(CardEnc.atmost(L,14,vpool=V,encoding=EncType.seqcounter).clauses)
 low=[V.id(('low',i)) for i in range(N)]
 C.extend(CardEnc.atleast(low,7,vpool=V,encoding=EncType.seqcounter).clauses)
 C.extend(CardEnc.atmost(low,10,vpool=V,encoding=EncType.seqcounter).clauses)
 for i in range(N):
  C.extend(CardEnc.atmost(forb[i],5,vpool=V,encoding=EncType.seqcounter).clauses)
  L=[v for p,v in E.items() if i in p]+[-x for x in forb[i]]
  C.extend(CardEnc.equals(L+[-low[i]],15,vpool=V,encoding=EncType.seqcounter).clauses)
 for U in I.combinations(range(N),7):C.append([E[p] for p in I.combinations(U,2)])
 # No K7 overlapping fixed C.
 for k in range(2,7):
  for U in I.combinations(range(N),k):
   core=[E[p] for p in I.combinations(U,2)]
   for J in I.combinations(range(7),7-k):C.append(core+[-forb[u][j] for u in U for j in J])
 # Low vertices form Gallai forest: forbid induced diamond or C4 in F[S].
 for U in I.combinations(range(N),4):
  edges=list(I.combinations(U,2));base=[-low[u] for u in U]
  for e in edges:C.append(base+[-E[p] if p==e else E[p] for p in edges])
  for e,f in I.combinations(edges,2):
   if set(e)&set(f):continue
   C.append(base+[-E[p] if p in (e,f) else E[p] for p in edges])
 def leq(X,Y):
  prev=None
  for a,b in zip(X,Y):
   C.append(([-prev] if prev else [])+[-a,b])
   z=V.id();cond=[-prev] if prev else []
   C.append(cond+[-a,-b,z]);C.append(cond+[a,b,z])
   prev=z
 # fixed common colour0 in T, safe by palette permutation.
 for i in T:C.append([-forb[i][0]])
 for a,b in zip(T,T[1:]):leq(forb[a],forb[b])
 keys={i:forb[i]+[E[(j,i)] for j in range(4)] for i in range(4,N)}
 for a,b in P:leq(keys[a],keys[b])
 for (a,b),(c,d) in zip(P,P[1:]):leq(keys[a]+keys[b],keys[c]+keys[d])
 good={};avs={};tight={};coll={}
 def gv(U):
  U=tuple(sorted(U))
  if U in good:return good[U]
  av=[]
  for c in range(7):
   z=V.id();av.append(z)
   for u in U:C.append([-z,-forb[u][c]])
   C.append([z]+[forb[u][c] for u in U])
  avs[U]=av;e=[E[p] for p in I.combinations(U,2)]
  g=V.id();good[U]=g
  for x in e:C.append([-g,x])
  C.append([-g]+av)
  for x in av:C.append([-x]+[-y for y in e]+[g])
  return g
 def tv(U,c):
  U=tuple(sorted(U));gv(U)
  if (U,c) in tight:return tight[U,c]
  av=avs[U];z=V.id();tight[U,c]=z
  L=[av[c]]+[-av[i] for i in range(7) if i!=c]
  for x in L:C.append([-z,x])
  C.append([z]+[-x for x in L])
  return z
 def cv(U,W):
  U,W=sorted((tuple(sorted(U)),tuple(sorted(W))))
  if (U,W) in coll:return coll[U,W]
  Z=[]
  for c in range(7):
   a,b=tv(U,c),tv(W,c);z=V.id();Z.append(z)
   C.append([-z,a]);C.append([-z,b]);C.append([z,-a,-b])
  z=V.id();coll[U,W]=z
  for x in Z:C.append([-x,z])
  C.append([-z]+Z);return z
 C.append([gv(T)])
 for p in P:C.append([gv(p)])
 def parts(U,k):
  if not U:
   if k==0:yield []
   return
  if k<1 or len(U)<k:return
  a=U[0]
  for n in range(1,min(5,len(U)-k+1)+1):
   for R in I.combinations(U[1:],n-1):
    S=(a,)+R
    for P0 in parts(tuple(v for v in U if v not in S),k-1):yield [S]+P0
 def no_safe(G):
  C.append([-gv(g) for g in G]+[cv(a,b) for a,b in I.combinations(G,2)])
 for b in range(maxswap+1):
  for keep in I.combinations(P,b):
   U=T+(single,)+sum(keep,());untouched=[p for p in P if p not in keep]
   for groups in parts(U,b+1):
    no_safe(groups+untouched)
 return C,forb,no_safe
def findparts(EE,F,limit=50):
 A=[sum(1<<j for j in range(N) if j!=i and tuple(sorted((i,j))) not in EE) for i in range(N)]
 C=[-1]*N;seen=set();out=[]
 def rec(U):
  if not U:
   p=tuple(sorted(tuple(i for i in range(N) if C[i]==c) for c in range(7) if c in C))
   if p not in seen:seen.add(p);out.append(p)
   return len(out)>=limit
  v=-1;K=8
  for i in range(N):
   if U>>i&1:
    L=127^F[i]
    for j,x in enumerate(C):
     if x>=0 and A[i]>>j&1:L&=~(1<<x)
    if not L:return False
    if L.bit_count()<K:v=i;K=L.bit_count();B=L
  while B:
   b=B&-B;B-=b;C[v]=b.bit_length()-1
   if rec(U^(1<<v)):return True
  C[v]=-1;return False
 rec((1<<N)-1)
 return out
if __name__=='__main__':
 t=time.monotonic();C,forb,cut=build(2);print('cnf',C.nv,len(C.clauses),time.monotonic()-t,flush=True)
 seen=set()
 with Solver(name='cadical195',bootstrap_with=C.clauses) as s:
  for it in range(10000):
   if not s.solve():print('UNSAT',it,len(seen),time.monotonic()-t,flush=True);break
   M=set(s.get_model());EE={p for p,v in E.items() if v in M};F=[sum(1<<c for c in range(7) if forb[i][c] in M) for i in range(N)]
   parts=findparts(EE,F,50)
   if not parts:
    print('NOT7',it,time.monotonic()-t,json.dumps({'edges':sorted(EE),'forb':F}),flush=True);break
   old=len(C.clauses);added=0
   for p in parts:
    if p not in seen:seen.add(p);cut(p);added+=1
   assert added>0
   s.append_formula(C.clauses[old:])
   if it%10==0:print('iter',it,'partitions',len(seen),'clauses',len(C.clauses),'time',time.monotonic()-t,flush=True)
  else:print('LIMIT',len(seen),flush=True)
