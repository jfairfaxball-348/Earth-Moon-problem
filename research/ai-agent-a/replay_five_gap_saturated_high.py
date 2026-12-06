"""Pinned two-clique-mask atlas for saturated five-gap cores at J=9 or 10."""
from replay_saturated_two_gap import *
from pathlib import Path

def atlas48(j):
 assert j in (9,10)
 M={};T=Counter()
 def add(E,kind):
  assert len(E)==48 and all(sum(v in e for e in E)>=5 for v in C)
  code=canon(21,E|K);assert code is not None
  old=M.setdefault(code[0],(kind,sorted(E)))
  assert old[0]==kind
  T[kind]+=1
 if j==10:
  for U,V in ((A,B),(B,A)):
   B0=F|{ed(u,v)for u,v in product(U[:2],V)}
   for D0 in product(D,repeat=3):
    add(B0|{ed(u,v)for u,v in zip(U[2:],D0)},2)
 else:
  # No five-D mask: a two-D mask is necessary. All four D rows
  # attach to the same incomplete A row. The other retained A
  # vertex is a full row. Each of the three removed A vertices
  # must be supported by the remaining AB edges.
  for U,V in ((A,B),(B,A)):
   B0=F|{ed(U[0],v)for v in V}|{ed(U[1],v)for v in D[:4]}
   J=tuple(ed(u,v)for u,v in product(U[1:],V))
   for L in combinations(J,4):
    if all(any(u in e for e in L)for u in U[2:]) and sum(U[1]in e for e in L)<=1:
     add(B0|set(L),0)
  # With a five-D mask the sole retained D row contains all four
  # D bridges and the residual rectangular cross block is complete.
  for k in range(5):
   a,b=k,4-k
   U=F|{ed(D[0],v)for v in (*A[:a],*B[:b])}
   J=set(product(A[a:],B[b:]))
   for L in combinations(sorted(set(product(A,B))-J),9-len(J)):
    add(U|J|set(L),1)
 print('generated',j,len(M),dict(T),flush=True)
 return list(M.values())


from replay_four_gap_saturated import atlas_bodies
from concurrent.futures import ProcessPoolExecutor

def all_triangle_free(n):
 S=[()]
 for k in range(n):
  U={}
  for E0 in S:
   G=set(map(tuple,E0))
   for m in range(1<<k):
    N=tuple(bits(m))
    if not G.isdisjoint(combinations(N,2)):continue
    E=G|{(v,k)for v in N}
    z=canon(k+1,E);assert z is not None
    U.setdefault(z[0],z[0])
  S=list(U)
 return S
def outsider_gaps():
 P={}
 for E in all_triangle_free(8):
  if not E:continue
  a,b=E[0];R=(a,b,*[u for u in range(8)if u not in (a,b)])
  Q=tuple(sorted(ed(18+R.index(a),18+R.index(b))for a,b in E))
  assert Q[0]==(18,19)
  P.setdefault(len(E),[]).append(Q)
 return P

def work(q):
 GAPS,i,(t,E0)=q;E=set(map(tuple,E0));N=Counter();out=[]
 def ms(U):return sum(1<<u for u in U)
 c={k:[ms(Q)for Q in combinations(C,k)if set(combinations(Q,2))<=E]for k in range(1,8)}
 if c[7]:return i,t,{'CORE_K7':1},[]
 tris=[ms(Q)for Q in combinations(C,3)if E.isdisjoint(combinations(Q,2))]
 M={ms(U):U for U in combinations(C,5)if all(ms(U)&r for r in tris)}
 a,b=ms(A),ms(B)
 assert a in M and b in M
 opp={u:set()for u in M}
 for s in c[6]:
  W=tuple(v for v in C if not s>>v&1)
  for Q in combinations(W,5):
   u=ms(Q);v=65535^s^u
   if u in M and v in M:
    opp[u].add(v);opp[v].add(u)
 # At most two total edges below the 144 cap.
 limit=[]
 for k in (4,5,6):
  for s in c[k]:
   q=4*k-k*(k-1)//2-sum(((s>>u)^(s>>v))&1 for u,v in E)
   q-=(s&a).bit_count()+(s&b).bit_count()
   if q>0:limit.append((s,q))
 qf=[(s,9-k-int(s&a==s)-int(s&b==s))for k in range(1,7)for s in c[k]]
 qf=[(s,q)for s,q in qf if q<=6]
 for kind,gaps in enumerate(GAPS):
  involved={u for g in gaps for u in g}
  if t==0 and len(involved)!=5:continue
  V=tuple(u for u in X[2:]if u in involved)+tuple(u for u in X[2:]if u not in involved)
  head={18:a,19:b}
  P0=set(combinations(X,2))-set(gaps)|{R}|set(product(C,R))
  def rec(k,m0,lim,k9):
   if k==6:
    if any(q>0 for q in lim):
     N[kind,'EULER']+=1;return
    # No-D completions give K9 for these J ranges, but no such filter
    # is needed for enumerator correctness once the core atlas applies.
    H=E|P0|{(u,x)for x,s in head.items()for u in M[s]};assert len(H)==144
    L,w=linked(26,H)
    if L:
     assert verify(L,w[0]);N[kind,'LINK']+=1;return
    N[kind,'COLOUR']+=1
    out.append(dict(edges=sorted(H),scope=[i,kind]))
    return
   x=V[k];Z=set(M)
   for v,s in head.items():
    if ed(x,v)in gaps:Z.intersection_update(opp[s])
   W=sorted(Z)
   for s in W:
    if t==0 and x in involved and s not in (a,b):continue
    if x not in involved and s<m0:continue
    if any(q==1 and s&h==h for q,(h,_)in zip(k9,qf)):
     N[kind,'K9_PREFIX']+=1;continue
    L=tuple(q-(s&w).bit_count()for (w,_),q in zip(limit,lim))
    if any(q>min(w.bit_count(),5)*(5-k)for (w,_),q in zip(limit,L)):
     N[kind,'EULER_PREFIX']+=1;continue
    K=tuple(q-int(s&w==w)for (w,_),q in zip(qf,k9))
    head[x]=s;rec(k+1,s if x not in involved else 0,L,K);del head[x]
  rec(0,0,tuple(b for a,b in limit),tuple(b for a,b in qf))
 return i,t,{f'{k}:{s}':v for (k,s),v in N.items()},out

def both_nonclique():
 info={}
 for m in (30,31,32):
  Q=atlas_bodies(m)
  info[m]=[(10-sum(u in A and v in A for u,v in E),sum(max(0,5-sum(u in e for e in E))for u in A))for E in Q]
 nonempty=[]
 for a in info:
  for b in info:
   j=63-a-b
   if j<0:continue
   U=[x for x in info[a]if x[0]<=33-b and x[1]<=j]
   V=[x for x in info[b]if x[0]<=33-a and x[1]<=j]
   if U and V:
    assert (a,b,j)==(30,30,3) and set(U+V)=={(1,3)}
    nonempty.append((a,b))
 assert nonempty==[(30,30)]
 print('both nonclique: only (30,30), one missing pair on each side')
 print('three bridges cannot serve the six other vertices and link the two missing pairs')

def main():
 import sys
 k=sys.argv[1]
 if k=='both':both_nonclique();return
 j=int(k);Z=atlas48(j);G=outsider_gaps()[5];T=Counter();C0={}
 with ProcessPoolExecutor(3)as p:
  for _,_,c,out in p.map(work,((G,i,q)for i,q in enumerate(Z)),chunksize=2):
   T.update(c)
   for q in out:
    E=set(map(tuple,q['edges']));s,P=canon(26,E)
    if s not in C0:
     K,_=try9(E);assert K is not None
     C0[s]=(E,P,K)
    E1,Q,K=C0[s]
    R=dict(zip(Q,P));assert {ed(R[u],R[v])for u,v in E1}==E
    assert sorted(R[v]for L in K for v in L)==list(range(26))
    assert all(ed(R[u],R[v])not in E for L in K for u,v in combinations(L,2))
 observed=(len(Z),sum(v for k,v in T.items()if k.endswith(':LINK')),
           sum(v for k,v in T.items()if k.endswith(':COLOUR')),len(C0))
 assert observed=={9:(63,22123,8111,1485),10:(6,0,0,0)}[j],observed
 print('final',j,*observed)
if __name__=='__main__':main()
