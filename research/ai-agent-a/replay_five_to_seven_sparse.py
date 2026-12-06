"""AI Agent A: exact linked or nine-coloured replay, five, six or seven outsider gaps.

Scope: see the Earth-Moon search log, 16 common neighbours of two
adjacent roots, eight five-contact outsiders, independence number at
most three, minimum core degree at least five, 44, 45 or 46 core edges.
Run with Python 3.10+ and the sibling replay files.
No solver, third-party modules, files, or network needed.
"""
from replay_saturated_two_gap import *
from replay_three_gap_sparse import star_atlas, atlas44
from replay_four_gap_sparse import atlas45 as atlas4

def gaps(q):
 E0=sorted(set(combinations(range(8),2))-{(0,1)});Z={}
 triples=[set(combinations(U,2))for U in combinations(range(8),3)]
 for S in combinations(E0,q-1):
  F={(0,1),*S}
  if any(W<=F for W in triples):continue
  code,_=canon(8,F)
  Z.setdefault(code,tuple((a+18,b+18)for a,b in sorted(F)))
 return tuple(Z.values())

from replay_three_gap_saturated import parts

def atlas45(gapcount=5):
 Z={}
 def add(E,k):
  assert len(E)==45
  p=canon(21,E|K);assert p is not None
  Z.setdefault(p[0],(k,sorted(E)))
 for t,E in atlas4():add(set(map(tuple,E)),t)
 # J=7: unique full row with two further AB edges and three
 # D bridges serving any remaining uncovered core vertices.
 for U,V in ((A,B),(B,A)):
  F0=F|{ed(U[0],v)for v in V}
  for H in combinations(tuple(product(U[1:],V)),2):
   Q=F0|{ed(*e)for e in H}
   W=tuple(u for u in U[1:]if all(u not in e for e in H))
   if len(W)>3:continue
   for Z0 in parts(W):
    E0={(d,u)for d,L in zip(D,Z0)for u in L}
    for E1 in combinations([(d,u)for d,u in product(D,A+B)if (d,u)not in E0],3-len(W)):
     add(Q|E0|set(E1),7)
 # J=10: two full rows on one side leave three unserved vertices.
 # Complete row and column plus a single AB edge is the only seed.
 Q=F|{ed(A[0],v)for v in B}|{ed(v,B[0])for v in A}
 for e in product(A[1:],B[1:]):add(Q|{e},10)
 # With six gaps a single full row is possible at J=8; with
 # seven gaps this is possible at J=9 as well.
 for j in range(8,gapcount+3):
  I=10-j
  for U,V in ((A,B),(B,A)):
   F0=F|{ed(U[0],v)for v in V}
   for m in combinations_with_replacement(range(32),4):
    if sum(x.bit_count()for x in m)!=j-5:continue
    W=tuple(u for u,z in zip(U[1:],m)if not z)
    if len(W)>I:continue
    F1=F0|{ed(u,v)for u,z in zip(U[1:],m)for i,v in enumerate(V)if z>>i&1}
    for P in parts(W):
     G={(d,u)for d,L in zip(D,P)for u in L}
     for L in combinations([(d,u)for d,u in product(D,A+B)if (d,u)not in G],I-len(W)):
      add(F1|G|set(L),j)
 return list(Z.values())
from replay_four_gap_middle import atlas_middle, atlas_nonclique

def atlas46(gapcount=5):
 Z={}
 def add(E,t):
  assert len(E)==46 and all(sum(u in e for e in E)>=5 for u in C)
  p=canon(21,E|K);assert p is not None
  Z.setdefault(p[0],(t,sorted(E)))
 for j in (*range(8),9):
  for _,E in atlas_middle(j):add(set(map(tuple,E)),j)
 for m in (30,31):
  for _,E in atlas_nonclique(m):add(set(map(tuple,E)),m)
 # J=7: a full row and two more AB edges can now supply the
 # required three D contacts without a five-D contact.
 for U,V in ((A,B),(B,A)):
  F0=F|{ed(U[0],v)for v in V}
  for H in (((U[1],V[0]),(U[1],V[1])),((U[1],V[0]),(U[2],V[0])),((U[1],V[0]),(U[2],V[1]))):
   Q=F0|{ed(*e)for e in H}
   W=tuple(u for u in U[1:]if all(u not in e for e in H))
   for Z0 in parts(W):
    E0={(d,u)for d,L in zip(D,Z0)for u in L}
    for E1 in combinations([(d,u)for d,u in product(D,A+B)if (d,u)not in E0],4-len(W)):
     add(Q|E0|set(E1),7)
 # J=10: two complete opposite rows, or the retained 2-by-4
 # rectangle with exactly one bridge to each of three removed A.
 Q=F|{ed(A[0],v)for v in B}|{ed(v,B[0])for v in A}
 for e in product(A[1:],B[1:]):
  for u in A+B:add(Q|{e,(D[0],u)},10)
 for U,V in ((A,B),(B,A)):
  Q=F|{ed(u,v)for u,v in product(U[:2],V[:4])}|{ed(D[0],U[4])}
  for x,y in product(V,V):
   if V[4]in (x,y):add(Q|{ed(U[2],x),ed(U[3],y)},10)
 if gapcount>=6:
  # J11: the positive-D one-contact masks either leave a
  # 3x3 rectangle, a 2x4 rectangle, or a complete row/column.
  Q=F|{ed(A[0],v)for v in B}|{ed(u,B[0])for u in A}
  for L in combinations(product(A[1:],B[1:]),2):add(Q|set(L),11)
  add(F|set(product(A[:3],B[:3]))|set(zip(A[3:],B[3:])),11)
  for U,V in ((A,B),(B,A)):
   Q=F|{ed(u,v)for u,v in product(U[:2],V[:4])}
   for L in combinations_with_replacement(V,3):
    if V[4] in L:add(Q|{ed(u,v)for u,v in zip(U[2:],L)},11)
  for j in range(8,gapcount+3):
   I=11-j
   for U,V in ((A,B),(B,A)):
    F0=F|{ed(U[0],v)for v in V}
    seen=set()
    for R0 in combinations_with_replacement(range(32),4):
     if sum(z.bit_count()for z in R0)!=j-5:continue
     W=tuple(u for u,z in zip(U[1:],R0)if not z)
     if len(W)>I:continue
     F1=F0|{ed(u,v)for u,m in zip(U[1:],R0)for i,v in enumerate(V)if m>>i&1}
     q=canon(21,F1|K);assert q is not None
     if q[0] in seen:continue
     seen.add(q[0])
     for P in parts(W):
      G={(d,u)for d,J in zip(D,P)for u in J}
      for T in combinations([(d,u)for d,u in product(D,A+B)if (d,u)not in G],I-len(W)):
       add(F1|G|set(T),j)
 if gapcount==7:
  # No D contact: the only extra case has J6 and a complete
  # 2x3 retained block. The five D bridges serve the omitted
  # vertices, one each.
  for U,V in ((A,B),(B,A)):
   F0=F|{ed(u,v)for u,v in product(U[:2],V[:3])}
   for Q in folds(3,2,6,(0,0)):
    E=F0.copy();i=2;j=3
    for d,(a,b)in zip(D,Q):
     E|={ed(d,u)for u in (*U[i:i+a],*V[j:j+b])};i+=a;j+=b
    assert i==j==5;add(E,6)
 return list(Z.values())

def work(q):
 gaps0,ec,i,(t,E0)=q;E=set(map(tuple,E0));N=Counter();out=[]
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
   q=4*k-k*(k-1)//2-(43+len(gaps0[0])-ec)-sum(((s>>u)^(s>>v))&1 for u,v in E)
   q-=(s&a).bit_count()+(s&b).bit_count()
   if q>0:limit.append((s,q))
 qf=[(s,9-k-int(s&a==s)-int(s&b==s))for k in range(1,7)for s in c[k]]
 qf=[(s,q)for s,q in qf if q<=6]
 for kind,gaps in enumerate(gaps0):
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
    H=E|P0|{(u,x)for x,s in head.items()for u in M[s]};assert len(H)==101-len(gaps0[0])+ec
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
 p.add_argument("--edges",type=int,choices=(44,45,46),default=45)
 p.add_argument("--jobs",type=int,default=3)
 p.add_argument("--gaps",type=int,choices=(5,6,7),default=5)
 a=p.parse_args()
 assert a.gaps!=7 or a.edges<=45
 expected={(5,44):(46,433,133,54),(6,44):(46,253,92,43),(7,44):(46,90,27,18),
           (5,45):(2275,44173,4829,739),(6,45):(2345,45465,4193,720),
           (7,45):(2395,36814,2285,444),(5,46):(5981,323167,26595,5522),
           (6,46):(6557,349131,23032,5453)}
 GAPS=gaps(a.gaps)
 ec=a.edges;Z={44:atlas44,45:lambda:atlas45(a.gaps),46:lambda:atlas46(a.gaps)}[ec]();print("gap patterns",len(GAPS),"atlas",len(Z),flush=True)
 U={};T=Counter()
 with ProcessPoolExecutor(a.jobs)as p:
  for _,_,c,out in p.map(work,((GAPS,ec,i,x)for i,x in enumerate(Z)),chunksize=1):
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
 assert (len(Z),links,col,len(U))==expected[a.gaps,ec]
 print(ec,len(Z),links,col,len(U))

 print(dict(T))

if __name__=='__main__':
 main()
