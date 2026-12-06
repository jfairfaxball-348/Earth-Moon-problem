"""AI Agent A: exact linked or nine-coloured replay, four outsider gaps.

Scope: see the Earth-Moon search log, 16 common neighbours of two
adjacent roots, eight five-contact outsiders, independence number at
most three, minimum core degree at least five, 44 or 45 core edges.
Run with Python 3.10+ and the two sibling replay files.
No solver, third-party modules, files, or network needed.
"""
from replay_saturated_two_gap import *
from replay_three_gap_sparse import star_atlas, atlas44

def atlas45():
 Z={}
 def add(E,k):
  assert len(E)==45
  z=canon(21,E|K);assert z is not None
  Z.setdefault(z[0],(k,sorted(E)))
 for _,E in atlas_low():add(set(map(tuple,E)),0)
 for j in (2,3,4):
  for _,E in atlas234(j):add(set(map(tuple,E)),j)
 for _,E in atlas5():add(set(map(tuple,E)),5)
 for _,E in atlas6():add(set(map(tuple,E)),6)
 # J=5 can now have D contact only via the one-D types.
 # Its unique cross row is complete; the four remaining A/B
 # vertices need one D bridge each and the fifth D bridge is free.
 for U,V in ((A,B),(B,A)):
  for Z0 in folds(4,0,6,(0,0)):
   c=1;E=F|{ed(U[0],v)for v in V}
   for d,(h,_) in zip(D,Z0):
    E.update((d,u) for u in U[c:c+h]);c+=h
   assert c==5
   for e in product(D,A+B):
    if e not in E:add(E|{e},5)
 # J=6 without a five-D mask: one full row, one additional
 # AB bridge from another vertex, and three mandatory D bridges.
 for U,V in ((A,B),(B,A)):
  S=F|{ed(U[0],v)for v in V}|{ed(U[1],V[0])}
  for col in folds(3,0,6,(0,0)):
   Q=S.copy();a=2
   for d,(h,_) in zip(D,col):
    Q.update((d,v)for v in U[a:a+h]);a+=h
   assert a==5
   for e in product(D,A+B):
    if e not in Q:add(Q|{e},6)
 # J=9: at least six one-D contacts. Each four-set has capacity
 # three outside owners, so both an AB row and a column are complete.
 Q=F|{ed(A[0],v)for v in B}|{ed(v,B[0])for v in A}
 for e in product(D,A+B):add(Q|{e},9)
 for _,E in star_atlas():add(set(map(tuple,E)),-1)
 print('by class',dict(Counter(t for t,E in Z.values())),flush=True)
 return list(Z.values())
def gap4():
 allE=set(combinations(range(8),2));out={}
 for S in combinations(sorted(allE-{(0,1)}),3):
  F=set(S)|{(0,1)}
  if any(set(combinations(R0,2))<=F for R0 in combinations(range(8),3)):continue
  q=canon(8,F);assert q is not None
  out.setdefault(q[0],tuple(ed(a+18,b+18)for a,b in sorted(F)))
 return tuple(out.values())
GAPS=gap4()
def work(q):
 ec,i,(t,E0)=q;E=set(map(tuple,E0));N=Counter();out=[]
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
   q=4*k-k*(k-1)//2-(47-ec)-sum(((s>>u)^(s>>v))&1 for u,v in E)
   q-=(s&a).bit_count()+(s&b).bit_count()
   if q>0:limit.append((s,q))
 qf=[(s,9-k-int(s&a==s)-int(s&b==s))for k in range(1,7)for s in c[k]]
 qf=[(s,q)for s,q in qf if q<=6]
 for kind,gaps in enumerate(GAPS):
  involved={u for g in gaps for u in g}
  V=tuple(u for u in X[2:]if u in involved)+tuple(u for u in X[2:]if u not in involved)
  head={18:a,19:b}
  P0=set(combinations(X,2))-set(gaps)|{R}|set(product(C,R))
  def rec(k,m0,lim,k9):
   if k==6:
    if any(q>0 for q in lim):
     N[kind,'EULER']+=1;return
    # No-D completions give K9 for these J ranges, but no such filter
    # is needed for enumerator correctness once the core atlas applies.
    H=E|P0|{(u,x)for x,s in head.items()for u in M[s]};assert len(H)==97+ec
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

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("--edges",type=int,choices=(44,45),default=45)
 p.add_argument("--jobs",type=int,default=3)
 a=p.parse_args()
 ec=a.edges;Z={44:atlas44,45:atlas45}[ec]();print("four-gap patterns",len(GAPS),"atlas",len(Z),flush=True)
 expect={44:(46,1132,370,74),45:(2196,46116,6556,837)}
 U={};T=Counter()
 with ProcessPoolExecutor(a.jobs)as p:
  for _,_,c,out in p.map(work,((ec,i,x)for i,x in enumerate(Z)),chunksize=1):
   T.update(c)
   for q in out:
    E=set(map(tuple,q['edges']));z,perm=canon(26,E)
    if z not in U:
     C0,_=try9(E);assert C0 is not None
     U[z]=(E,perm,C0)
    E1,P,C0=U[z]
    m=dict(zip(P,perm));assert {ed(m[u],m[v])for u,v in E1}==E
    assert sorted(m[u]for L in C0 for u in L)==list(range(26))
    assert all(ed(m[u],m[v])not in E for L in C0 for u,v in combinations(L,2))
 links=sum(v for k,v in T.items()if k.endswith(':LINK'))
 col=sum(v for k,v in T.items()if k.endswith(':COLOUR'))
 print(ec,len(Z),links,col,len(U))
 assert (len(Z),links,col,len(U))==expect[ec]
 print(dict(T))

if __name__=='__main__':
 main()
