"""AI Agent A: four outsider gaps, exactly 46 edges in the core.

Same scope as replay_four_gap_sparse.py, but the full graph has 143
edges. No outside tools are required; use Python 3.10+ and siblings.
"""
from replay_saturated_two_gap import *
from replay_three_gap_saturated import atlas_nonclique
from replay_four_gap_sparse import GAPS

def atlas_middle(j):
 Z={};N=Counter();raw=set();J0=set(product(A,B))
 I=11-j
 def add(G,t):
  assert len(G)==46 and all(sum(u in e for e in G)>=5 for u in C)
  M=tuple(sorted(G-F))
  if M in raw:return
  raw.add(M)
  p=canon(21,G|K);assert p is not None
  Z.setdefault(p[0],(t,sorted(G)));N[t]+=1
 def finish(Dfix,AB,Fbd,special,ordinary,t):
  d0=I-len(Dfix);a0=j-len(AB)
  if min(d0,a0)<0:return
  ex=set(product(special+ordinary,A+B))-Fbd-Dfix
  opts={u:tuple(v for v in special if (v,u)in ex)for u in A+B}
  seen_ab=set()
  for W in combinations(sorted(J0-AB),a0):
   G=F|Dfix|AB|set(W)
   missing=[u for u in A+B if not any(u in e for e in Dfix|AB|set(W))]
   if len(missing)>d0:continue
   if t!=4 and a0:
    key=canon(21,G|K);assert key is not None
    if key[0] in seen_ab:continue
    seen_ab.add(key[0])
   for S in product(*[(*opts[u],None)for u in missing]):
    X0={(v,u)for v,u in zip(S,missing)if v is not None}
    V=tuple(u for v,u in zip(S,missing)if v is None)
    for Q in parts(V):
     if len(Q)>len(ordinary):continue
     X1={(v,u)for v,L in zip(ordinary,Q)for u in L}
     if not X1<=ex:continue
     T1=X0|X1
     done=set()
     def close(L,left):
      cs=tuple(tuple(u for u in A+B if (d,u)in L)for d in special)
      c0=tuple(sorted(tuple(u for u in A+B if (d,u)in L)for d in ordinary))
      if (cs,c0)in done:return
      done.add((cs,c0))
      if not left:
       add(G|L,t)
       return
      seen_rows=set()
      for d in ordinary+special:
       if d in ordinary:
        q=tuple(u for u in A+B if (d,u)in L)
        if q in seen_rows:continue
        seen_rows.add(q)
       for u in A+B:
        e=(d,u)
        if e in ex and e not in L:close(L|{e},left-1)
     close(T1,d0-len(T1))
 # Five-D type: retained D vertex joins the pinned prefixes, then
 # all remaining cross edges between its nonneighbours are forced.
 for p,q in product(range(6),repeat=2):
  if p+q>I:continue
  Dfix={(D[0],u)for u in (*A[:p],*B[:q])}
  AB=set(product(A[p:],B[q:]))
  if len(AB)>j:continue
  finish(Dfix,AB,set(product(D[:1],A+B)),(),D[1:],5)
 if 3<=j<=6:
  # One-D type with no complete AB row: a has a 5-neighbour D star.
  for a in (A[0],B[0]):
   finish({(d,a)for d in D[1:]},set(),{(D[0],a)},D[:1],D[1:],1)
 if j in (5,6):
  # With a complete AB row, the four uncovered vertices of the
  # same side account for four of the six D bridges.
  for U,V in ((A,B),(B,A)):
   finish(set(),{ed(U[0],v)for v in V},set(),(),D,10)
 if j<=3:
  # Four-D type: retained A4,B5,D2. Two distinguished D rows must
  # cover every retained independent triple via their required
  # A–B rectangles. Sort the second row inside first-row cells.
  for U,V in ((A,B),(B,A)):
   W=U[:4];all0=(*W,*V);forbid=set(product(D[:2],all0))
   for p,q in product(range(5),range(6)):
    a0=W[:p];b0=V[:q];a1=W[p:];b1=V[q:]
    if len(a1)*len(b1)>j:continue
    cells=(a0,b0,a1,b1)
    for hh in product(*(range(len(S)+1)for S in cells)):
     chosen={v for S,h in zip(cells,hh)for v in S[:h]}
     AB={ed(a,b)for a,b in product(a1,b1)}|{ed(a,b)for a,b in product(W,V)if a not in chosen and b not in chosen}
     Dfix=set(product(D[:1],(*a0,*b0)))|set(product(D[1:2],chosen))
     if len(AB)>j or len(Dfix)>I:continue
     finish(Dfix,AB,forbid,D[:2],D[2:],4)
 if j==9:
  # At least six D contacts, all one-D. Either use two rows
  # (one in each direction) or the new retained shape 2,4,5.
  Q=F|{ed(A[0],v)for v in B}|{ed(v,B[0])for v in A}
  for L in combinations(product(D,A+B),2):add(Q|set(L),90)
  for U,V in ((A,B),(B,A)):
   Q=F|{ed(u,v)for u,v in product(U[:2],V[:4])}|{ed(U[2],V[4])}
   for d in D[:2]:add(Q|{ed(D[0],U[3]),ed(d,U[4])},91)
 print('J',j,'raw',dict(N),'atlas',len(Z),flush=True)
 return list(Z.values())


def work(q):
 i,(t,E0)=q;E=set(map(tuple,E0));N=Counter();out=[]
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
   q=4*k-k*(k-1)//2-1-sum(((s>>u)^(s>>v))&1 for u,v in E)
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
    H=E|P0|{(u,x)for x,s in head.items()for u in M[s]};assert len(H)==143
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
 p.add_argument("case",type=int,choices=(*range(8),9,30,31))
 p.add_argument("--jobs",type=int,default=3)
 t=p.parse_args();j=t.case
 Z=atlas_nonclique(j)if j>=30 else atlas_middle(j)
 U={};T=Counter()
 with ProcessPoolExecutor(t.jobs)as f:
  for _,_,cnt,out in f.map(work,enumerate(Z),chunksize=3):
   T.update(cnt)
   for q in out:
    E=set(map(tuple,q['edges']));code,perm=canon(26,E)
    if code not in U:
     C0,_=try9(E);assert C0 is not None,('Colour certificate missing',q)
     U[code]=(E,perm,C0)
    E1,P,C0=U[code];m=dict(zip(P,perm))
    assert {ed(m[u],m[v])for u,v in E1}==E
    assert sorted(m[u]for L in C0 for u in L)==list(range(26))
    assert all(ed(m[u],m[v])not in E for L in C0 for u,v in combinations(L,2))
 links=sum(v for k,v in T.items()if k.endswith(':LINK'))
 col=sum(v for k,v in T.items()if k.endswith(':COLOUR'))
 observed=(len(Z),links,col,len(U))
 expected={0:(200,77914,12096,1392),1:(260,39605,3760,826),
           2:(340,27828,624,336),3:(360,24352,528,311),
           4:(356,23128,1652,877),5:(603,76900,12326,2410),
           6:(566,22363,3982,870),7:(6,3246,966,203),
           9:(24,0,0,0),30:(1338,0,0,0),31:(1286,36,0,0)}
 assert observed==expected[j],(j,observed)
 print(j,*observed)
 print(dict(T))
if __name__=='__main__':
 main()
