"""AI Agent A: exact linked or nine-coloured replay, three outsider gaps.

Scope: see the Earth-Moon search log, 16 common neighbours of two
adjacent roots, eight five-contact outsiders, independence number at
most three, minimum core degree at least five, 44 or 45 core edges.
Run with Python 3.10+ and the sibling replay_saturated_two_gap.py.
No solver, third-party modules, files, or network needed.
"""
from replay_saturated_two_gap import *

@lru_cache(None)
def part(n,k,lo=1):
 if not n:return ((),)
 if k==0:return ()
 return tuple((a,*Z)for a in range(lo,n+1)for Z in part(n-a,k-1,a))
def choices(n,cells):
 if not cells:return [()]if n==0 else []
 B,*C=cells;R=[]
 for m in range(n+1):
  for s in part(m,len(B)):
   L=tuple(u for u,k in zip(B,s)for v in range(k))
   R.extend(L+Q for Q in choices(n-m,C))
 return R
def star_atlas():
 E0={}
 for A0,B1 in ((A,B),(B,A)):
  for t in range(1,5):
   z=A0[0];J=A0[1:t+1];Z=A0[t+1:]
   F0=F-{ed(z,u)for u in J}
   D0=range(1,4) if t==1 else [5]
   for h in D0:
    H=D[:h];H0=D[h:]
    bridges={ed(z,v)for v in H}|{ed(u,v)for u in J for v in H0}
    base=F0|bridges;assert len(base)==40
    cells=[(z,),tuple(J),tuple(Z),tuple(H),tuple(H0)]
    for w in choices(5,cells):
     E=base|{ed(u,v)for u,v in zip(B1,w)};assert len(E)==45
     z0,p=canon(21,E|K);assert z0 is not None
     if any(sum(u in e for e in E)<5 for u in C):continue
     E0.setdefault(z0,(t,sorted(E)))
 return list(E0.values())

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
 for _,E in star_atlas():add(set(map(tuple,E)),-1)
 print('by class',dict(Counter(t for t,E in Z.values())),flush=True)
 return list(Z.values())
GAPS=(
 ((18,19),(18,20),(18,21)),
 ((18,19),(19,20),(20,21)),
 ((18,19),(18,20),(21,22)),
 ((18,19),(20,21),(22,23)),
)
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
   q=4*k-k*(k-1)//2-(46-ec)-sum(((s>>u)^(s>>v))&1 for u,v in E)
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
    H=E|P0|{(u,x)for x,s in head.items()for u in M[s]};assert len(H)==98+ec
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

def atlas44():
 J={}
 def add(E,t):
  assert len(E)==44
  z=canon(21,E|K);assert z is not None
  J.setdefault(z[0],(t,sorted(E)))
 for U,V in ((A,B),(B,A)):
  for k in range(5):
   add(F|{ed(0,u) for u in (*U[1:],*V[:k])}|{ed(U[0],u)for u in V[k:]},1)
  for L in combinations_with_replacement((*D,*V),4):
   add(F|{ed(U[0],u)for u in V}|{ed(u,v)for u,v in zip(U[1:],L)},2)
 return list(J.values())

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("--edges",type=int,choices=(44,45),default=45)
 p.add_argument("--jobs",type=int,default=3)
 a=p.parse_args()
 ec=a.edges;Z={44:atlas44,45:atlas45}[ec]()
 expect={44:(46,2039,323,65),45:(2128,43071,6683,666)}
 assert len(Z)==expect[ec][0]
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

if __name__=='__main__':
 main()
