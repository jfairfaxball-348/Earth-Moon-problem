import itertools as I,sys,time,json,collections
from pysat.solvers import Solver
from pysat.formula import CNF,IDPool
from pysat.card import CardEnc,EncType
N=15;V=IDPool();E={p:V.id(('e',p)) for p in I.combinations(range(N),2)}
P=[(3+2*i,4+2*i) for i in range(6)];T=(0,1,2)
def comps(n,k,p=()):
 if k==0:
  if n==0:yield p
  return
 for i in range(n+1):yield from comps(n-i,k-1,p+(i,))
def types():
 for c0 in comps(4,6):
  cnt=tuple(x+int(i in (0,1,3)) for i,x in enumerate(c0)) # private colors masks 1,2,4 each >=1
  F=[0]*3;c=0
  for t,num in enumerate(cnt,1):
   for j in range(num):
    for i in range(3):
     if t>>i&1:F[i]|=1<<c
    c+=1
  if max(x.bit_count() for x in F)>5:continue
  cand=[]
  for p in I.permutations(range(3)):
   C=[0]*6
   for t,num in enumerate(cnt,1):
    z=sum(1<<p[i] for i in range(3) if t>>i&1);C[z-1]=num
   cand.append(tuple(C))
  if cnt==min(cand):yield F
CASES=[('pair',None),('tri',None)]+[('empty',F) for F in types()]
def build(case,maxswap,csum=0):
 mode,F=CASES[case];C=CNF();forb=[[V.id(('f',i,c)) for c in range(7)] for i in range(N)]
 if F is not None:
  for i in range(3):
   for c in range(7):C.append([forb[i][c] if F[i]>>c&1 else -forb[i][c]])
 for c in range(7):
  C.extend(CardEnc.atleast([forb[i][c] for i in range(N)],1,vpool=V,encoding=EncType.seqcounter).clauses)
  C.extend(CardEnc.atmost([forb[i][c] for i in range(N)],2,vpool=V,encoding=EncType.seqcounter).clauses)
 L=[x for row in forb for x in row]
 if csum:C.extend(CardEnc.equals(L,csum,vpool=V,encoding=EncType.seqcounter).clauses)
 else:
  C.extend(CardEnc.atleast(L,13,vpool=V,encoding=EncType.seqcounter).clauses)
  C.extend(CardEnc.atmost(L,14,vpool=V,encoding=EncType.seqcounter).clauses)
 for i in range(N):
  C.extend(CardEnc.atmost(forb[i],5,vpool=V,encoding=EncType.seqcounter).clauses)
  L=[v for p,v in E.items() if i in p]+[-x for x in forb[i]]
  C.extend(CardEnc.atleast(L,13,vpool=V,encoding=EncType.seqcounter).clauses)
  C.extend(CardEnc.atmost(L,14,vpool=V,encoding=EncType.seqcounter).clauses)
 for U in I.combinations(range(N),7):C.append([E[p] for p in I.combinations(U,2)])
 for p in I.combinations(T,2):C.append([E[p]])
 def leq(X,Y):
  prev=None
  for a,b in zip(X,Y):
   C.append(([-prev] if prev else [])+[-a,b])
   z=V.id();cond=[-prev] if prev else []
   C.append(cond+[-a,-b,z]);C.append(cond+[a,b,z])
   prev=z
 keys={i:forb[i]+[E[(j,i)] for j in T] for i in range(3,N)}
 for a,b in P:leq(keys[a],keys[b])
 groups=[P] if mode=='empty' else ([P[:2],P[2:]] if mode=='pair' else [P[:1],P[1:]])
 for G in groups:
  for (a,b),(c,d) in zip(G,G[1:]):leq(keys[a]+keys[b],keys[c]+keys[d])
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
 for p in P:C.append([gv(p)])
 if mode=='empty':C.append([-gv(T)])
 elif mode=='pair':C.extend([[gv(T)],[tv(P[0],0)],[tv(P[1],0)]])
 elif mode=='tri':C.extend([[gv(T)],[tv(T,0)],[tv(P[0],0)]])
 def match(U):
  if not U:yield [];return
  a=U[0]
  for b in U[1:]:
   for R in match(tuple(x for x in U if x not in (a,b))):yield [(a,b)]+R
 def no_safe(G):
  C.append([-gv(g) for g in G]+[cv(a,b) for a,b in I.combinations(G,2)])
 for b in range(maxswap+1):
  for keep in I.combinations(P,b):
   U=T+sum(keep,());untouched=[p for p in P if p not in keep]
   for tri in I.combinations(U,3):
    for pairs in match(tuple(v for v in U if v not in tri)):
     no_safe([tri]+pairs+untouched)
 return C,forb
if __name__=='__main__':
 if sys.argv[1]=='list':print(len(CASES),CASES);sys.exit()
 case,maxswap=map(int,sys.argv[1:3]);t=time.monotonic();C,forb=build(case,maxswap);print('cnf',case,CASES[case],maxswap,C.nv,len(C.clauses),time.monotonic()-t,flush=True)
 if len(sys.argv)>3:C.to_file(sys.argv[3])
 with Solver(name='cadical195',bootstrap_with=C.clauses) as s:
  r=s.solve();print('result',r,time.monotonic()-t,flush=True)
  if r:
   M=set(s.get_model());print(json.dumps({'edges':[p for p,v in E.items() if v in M],'forb':[sum(1<<c for c in range(7) if forb[i][c] in M) for i in range(N)]}),flush=True)

