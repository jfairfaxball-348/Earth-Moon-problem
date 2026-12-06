"""Exact pinned-core lifting and geometry replay for eight low 1415 shapes.

The capacities count A/D columns. Each column hits every independent
triple in H; every H nonedge is covered by all columns of A or all
columns of D. Canonical relabellings preserve the pinned masks. The
eight cases use orientations 7 and 8; reversing the marked outsiders
and exchanging the two roots gives 75 and 76.

A size-four separator is impossible in a saturated union of two
planar triangulations: each page requires a cycle inside the separator.
Otherwise its induced separator is a forest, its complement on the
sphere is connected, and the triangular faces touching opposite
components could not be separated. In four vertices two such cycles
cannot be edge-disjoint (two triangles share an edge; a longer cycle
uses too much edge capacity). The other nonbiplanarity supports are
checked by the sibling linking and RUP verifiers.
"""
from pathlib import Path
from itertools import combinations,permutations,product
from functools import lru_cache
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import sys,json,hashlib,gzip,zipfile
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent))
sys.path.insert(0,str(root.parent/'e55-1415-residual'))
from replay_saturated_two_gap import canon,linked,verify,bits,hash0
from replay_1415_capacity import R6
from replay_1415_residual import C,A,D,H,K,R,X,ed,confirm


def atlas(slot,i):
 m,E0=R6[i];body=30 if slot in (7,75)else 31
 B=set(combinations(A,2))|set(combinations(D,2))|set(E0)
 if body==31:B.add((0,11))
 assert len(B)==body+m
 V=tuple(range(6));F={(u-12,v-12)for u,v in E0};deg=[sum(u in e for e in F)for u in V]
 pairs=tuple(e for e in combinations(V,2)if e not in F);PM=tuple(sum(1<<u for u in e)for e in pairs)
 triples=[sum(1<<u for u in W)for W in combinations(V,3)if F.isdisjoint(combinations(W,2))]
 failed=[sum(1<<i for i,p in enumerate(PM)if p&s==p)for s in range(64)]
 Aut=[p for p in permutations(V)if {ed(p[u],p[v])for u,v in F}==F]
 Z={};counts=[0,0,0];AA=[None]*6;BB=[None]*6
 T=sorted(V,key=lambda u:(deg[u],u));D0=[5-d for d in deg];slack=55-body-m-sum(D0)
 if slack<0:return []
 @lru_cache(maxsize=256)
 def column_patterns(r,req):
  P=tuple(s for s in range(64)if not failed[s]&req and not any(s&g==g for g in triples))
  @lru_cache(None)
  def go(k,rem,start):
   if not k:return ((),)if not any(rem)else ()
   if any(v>k or v<0 for v in rem):return ()
   must=sum(1<<i for i,v in enumerate(rem)if v==k);ban=sum(1<<i for i,v in enumerate(rem)if not v)
   Q=[]
   for j in range(start,len(P)):
    q=P[j]
    if q&must!=must or q&ban:continue
    q0=tuple(v-(q>>i&1)for i,v in enumerate(rem))
    Q.extend((q,*w)for w in go(k-1,q0,0 if body==31 and k==6 else j))
   return tuple(Q)
  return go(6,r,0)
 def build():
  W=tuple((AA[u],BB[u]-AA[u])for u in V)
  if any(tuple(W[p[u]]for u in V)<W for p in Aut):return
  RA=tuple(6-z[0]for z in W);RD=tuple(6-z[1]for z in W)
  f=sum(1<<i for i,(u,v) in enumerate(pairs)if W[u][1]+W[v][1]<6)
  g=sum(1<<i for i,(u,v) in enumerate(pairs)if W[u][0]+W[v][0]<6)
  nA=tuple(A);nD=D if body==30 else (11,*D[:5])
  for U in column_patterns(RA,f):
   p0=g
   for q in U:p0|=failed[q]
   EF=B|{(a,h)for a,q in zip(nA,U)for v,h in enumerate(H)if not q>>v&1}
   for Q in column_patterns(RD,p0):
    E=EF|{(a,h)for a,q in zip(nD,Q)for v,h in enumerate(H)if not q>>v&1}
    assert len(E)==55 and all(sum(v in e for e in E)>=5 for v in C)
    z=canon(23,E|K);assert z is not None
    Z.setdefault(z[0],(0,sorted(E)));counts[2]+=1
 def split(k):
  if k==6:
   counts[1]+=1;build();return
  u=T[k];b=BB[u]
  for x in range(max(0,b-5),min(5,b)+1):
   if any(AA[v]is not None and AA[v]+x<6 and BB[v]-AA[v]+b-x<6 for v in V if ed(u,v)not in F and v!=u):continue
   AA[u]=x
   if all(any(AA[v]is None for v in V if g>>v&1)
       or min(sum(AA[v]for v in V if g>>v&1),sum(BB[v]-AA[v]for v in V if g>>v&1))>=6 for g in triples):
    split(k+1)
   AA[u]=None
 def degrees(k,rem):
  if k==6:
   if not rem:counts[0]+=1;split(0)
   return
  u=T[k]
  lo=max([0]+[6-D0[u]-BB[v]for v in V if BB[v]is not None and v!=u and ed(u,v)not in F])
  for x in range(lo,min(rem,10-D0[u])+1):
   BB[u]=D0[u]+x;degrees(k+1,rem-x);BB[u]=None
 degrees(0,slack)
 print('atlas',slot,i,m,len(Z),counts,flush=True)
 return list(Z.values())



def cut(n,E):
    A=[0]*n;full=(1<<n)-1
    for u,v in E:A[u]|=1<<v;A[v]|=1<<u
    for S in combinations(range(n),4):
        T=full^sum(1<<s for s in S)
        Q=T&-T;U=0
        while Q:
            z=Q&-Q;Q^=z;U|=z
            Q|=A[z.bit_length()-1]&T&~U
        if U!=T:return [S,[u for u in range(n)if U>>u&1],[u for u in range(n)if (T^U)>>u&1]]

def audit(S,L,R,E):
    assert set(S)|set(L)|set(R)==set(range(26)) and len(set(S))+len(set(L))+len(set(R))==26
    assert len(S)==4 and L and R
    assert all(tuple(sorted((u,v))) not in E for u in L for v in R)



P=[sum(1<<u for u in U)for U in combinations(C,6)]
P1=[sum(1<<i for i,m in enumerate(P)if m>>u&1)for u in C]
U0=(1<<len(P))-1
F0=set(product(C,R))|{R,(18,20),(19,21)}|(set(combinations(X,2))-{(20,21)})|set(product(H,[20]))|set(product(A,[21]))
miA=sum(1<<u for u in A);miH=sum(1<<u for u in H)

def work(arg):
 i,(t,E0)=arg;E=set(map(tuple,E0));N=Counter();out=[]
 def ms(W):return sum(1<<u for u in W)
 adj=[sum(1<<v for v in C if v!=u and ed(u,v)in E)for u in C]
 def clq(s,W):
  if not s:yield 0;return
  while W.bit_count()>=s:
   b=W&-W;W^=b;k=b.bit_length()-1
   for z in clq(s-1,W&adj[k]):yield b|z
 Z0=(1<<18)-1
 if next(clq(7,Z0),None)is not None:return i,t,{'CORE_K7':1},[]
 T=U0
 for a,b,c in combinations(C,3):
  if adj[a]&((1<<b)|(1<<c))or adj[b]>>c&1:continue
  M=(1<<a)|(1<<b)|(1<<c)
  if not (M&miA and M&miH):return i,t,{'PIN_ALPHA4':1},[]
  W=Z0&~(M|adj[a]|adj[b]|adj[c])
  if W:return i,t,{'CORE_ALPHA4':1},[]
  T&=P1[a]|P1[b]|P1[c]
 L=E|F0
 J,w=linked(26,L)
 if J:
  assert verify(J,w[0]);return i,t,{'BASE_LINK':1},[]
 K=[];D0=[]
 for k in (4,5,6):
  for s in clq(k,Z0):
   v=int(s&miA==s)+int(s&miH==s)
   t0=9-k-v
   if t0<=4:K.append((s,t0))
   if k<5:continue
   e=sum(((s>>u)^(s>>v))&1 for u,v in E)
   need=4*k-(k*(k-1)//2)-e-(s&miA).bit_count()-(s&miH).bit_count()
   if need>0:D0.append((s,need))
 M=[P[v]for v in bits(T)]
 if not M:return i,t,{'NO_MASK':1},[]
 Z=[(m,tuple((m&s).bit_count()for s,_ in D0),tuple(j for j,(s,_)in enumerate(K)if m&s==s))for m in M]
 top=[None]*len(Z);v=[0]*len(D0)
 for l in range(len(Z)-1,-1,-1):
  v=[max(a,b)for a,b in zip(v,Z[l][1])];top[l]=tuple(v)
 def rec(n,k,need,counts,Q):
  if any(d>0 and (not n or n*top[k][i]<d)for i,d in enumerate(need)):
   N['PREFIX_EULER']+=1;return
  if n==0:
   H0=L|{(u,x)for x,s in zip(X[2:],Q)for u in bits(s)}
   assert len(H0)==144
   J,w=linked(26,H0)
   if J:
    assert verify(J,w[0]);N['LINK']+=1;return
   J=cut(26,H0)
   if J:
    audit(*J,H0);N['CUT4']+=1;return
   N['OPEN']+=1
   out.append(dict(n=26,edges=sorted(H0),scope=i))
   return
  for l in range(k,len(Z)):
   m,p,ix=Z[l]
   if any(counts[j]==1 for j in ix):
    N['PREFIX_K9']+=1;continue
   cc=list(counts)
   for j in ix:cc[j]-=1
   rec(n-1,l,tuple(x-y for x,y in zip(need,p)),cc,(*Q,m))
 rec(4,0,tuple(n for _,n in D0),tuple(n for _,n in K),())
 return i,t,dict(N),out




def main():
 P=json.loads((root/'residual_graphs.json').read_text())
 expected={(7,114):(4,0,0,0),(7,116):(2,0,0,0),(7,44):(4,14,1,1),
   (7,5):(2,7,1,0),(7,7):(79,217,0,0),
   (8,44):(2,7,0,1),(8,6):(10,46,0,0),(8,7):(28,142,0,0)}
 with ProcessPoolExecutor(3)as p:
  for (slot,i),record in expected.items():
   Q=atlas(slot,i);D0=Counter();out=[]
   for _,_,d,W in p.map(work,enumerate(Q),chunksize=1):
    D0.update(d);out.extend(tuple(map(tuple,q['edges']))for q in W)
   assert (len(Q),D0['LINK'],D0['CUT4'],len(out))==record
   assert sorted(out)==sorted(tuple(map(tuple,q['edges']))for q in P if q['slot']==slot and q['shape']==i)
   print(slot,i,record,flush=True)
 with zipfile.ZipFile(root/'geometry_rup.zip')as z:
  for q in P:
   s=gzip.decompress(z.read(q['hash']+'.rup.gz'))
   assert hashlib.sha256(s).hexdigest()==q['proof_sha256']
   print(q['hash'],confirm(q,s),'checked RUP steps',flush=True)
 print('all eight low shapes excluded')
if __name__=='__main__':main()
