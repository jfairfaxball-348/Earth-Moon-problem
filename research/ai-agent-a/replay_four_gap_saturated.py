"""AI Agent A: four outsider gaps, exactly 47 edges in the core.

Two adjacent roots see a common 16-vertex core and no outsiders.
The other eight vertices each meet five core vertices. Assume core
minimum degree five, independence number at most three and no K9.
This covers all nine triangle-free outsider gap graphs with four
missing edges. See the agent search log for the core atlas proof.
For cases 0–9 use the number of A–B bridges between pinned clique
masks. Cases 30–32 are the 11-vertex noncontact body edge count
when one pinned mask is nonclique. Python 3.10+, no outside solver.
"""
from replay_saturated_two_gap import *
from replay_four_gap_sparse import GAPS
from replay_three_gap_saturated import parts


TYPES=((1,5,5),(2,4,5),(2,5,4),(3,3,5),(3,5,3),(4,5,2),(5,5,1))
D10=(*A,*B)

def atlas_clique(j,target=None):
 I=12-j;R0={};N=Counter();W10=(1<<10)-1
 # Index the AB columns in descending bit significance so that
 # numeric row order is lex order of matrix rows.
 M5=[(s,s.bit_count())for s in range(32)]
 M10=[(s.bit_count(),s)for s in range(1<<10)];M10.sort()
 @lru_cache(None)
 def rows(a,n,b,last):
  if not n:return ((),)if a==0 else ()
  C0=[]
  for s,k in M5:
   if s<last or k>a or a-k>5*(n-1):continue
   for L in rows(a-k,n-1,b,s):C0.append((s,*L))
  return tuple(C0)
 def add(G,t):
  assert len(G)==47 and all(sum(u in e for e in G)>=5 for u in C)
  N[t]+=1;s=canon(21,G|K);assert s is not None
  R0.setdefault(s[0],(t,sorted(G)))
 for t,(a,b,d)in enumerate(TYPES if target is None else (TYPES[target],)):
  if target is not None:t=target
  @lru_cache(maxsize=2048)
  def options(keys):
   def covers(s):return all(s&t for t in keys)
   if not any(covers(s)for n,s in M10 if n<=I//d):return ()
   return tuple((n,s)for n,s in M10 if n<=I and covers(s))
  def calc(P0,Q):
   for h in range(j+1):
    for XA in rows(h,a,b,0):
     for XB in rows(j-h,5-a,b,0):
      X=(*XA,*XB)
      Y=tuple(sum(((row>>(4-k))&1)<<(4-i)for i,row in enumerate(X))for k in range(5))
      # Lexicographic minimization of the full matrix under maps
      # inside each of the four types gives both these orders.
      if tuple(sorted(Y[:b]))!=Y[:b] or tuple(sorted(Y[b:]))!=Y[b:]:continue
      AB={ed(P0[i],Q[k])for i,rr in enumerate(X)for k in range(5)if rr>>(4-k)&1}
      assert len(AB)==j
      A2B=[(1<<i)|(1<<(5+k)) for i in range(a)for k in range(b)if not X[i]>>(4-k)&1]
      v=sum(1<<i for i,u in enumerate((*P0,*Q))if not any(u in e for e in AB))
      if v.bit_count()>I:continue
      D0=options(tuple(A2B))
      if not D0:continue
      # Unordered D columns within the retained and removed blocks.
      # Simultaneously sort the D columns belonging to AB twins.
      # Inside each D type the row cardinality ordering is invariant
      # under swapping twin columns, so choose a lexical minimum D
      # matrix among all such row/column permutations.
      ties=[]
      for Z,off in ((X[:a],0),(X[a:],a),(Y[:b],5),(Y[b:],5+b)):
       for i in range(len(Z)-1):
        if Z[i]==Z[i+1]:ties.append((off+i+1,off+i))
      @lru_cache(maxsize=1024)
      def flags(s):
       f=hit=0
       for i,(a0,b0) in enumerate(ties):
        x=s>>a0&1;y=s>>b0&1
        if x>y:f|=1<<i
        if x!=y:hit|=1<<i
       return f,hit
      H=[]
      def rec(k,pos,need,miss,all0,pending):
       if not need and (miss or (k==6 and all0)):return
       if need<miss.bit_count():return
       if k==6:
        if need or miss or all0:return
        E=F|AB|{ed(x,u)for x,mask in zip(D,H)for i,u in enumerate((*P0,*Q))if mask>>i&1}
        add(E,t);return
       tab=D0 if k<d else M10
       if pos>=len(tab):return
       if k<d and need<(d-k)*tab[pos][0]:return
       for z in range(pos,len(tab)):
        h,s=tab[z]
        if h>need:break
        if k<d and h*(d-k)>need:break
        if k>=d and h*(6-k)>need:break
        if need-h<(miss&~s).bit_count():continue
        if k<d-1 and need-h<(d-k-1)*h:break
        f,hit=flags(s)
        if f&pending:continue
        H.append(s)
        rec(k+1,0 if k+1==d else z,need-h,miss&~s,all0&s,pending&~hit)
        H.pop()
      rec(0,0,I,v,W10,(1<<len(ties))-1)
  calc(A,B)
  if a!=b:calc(B,A)
  print('type',j,t,'raw',N[t],'all classes',len(R0),flush=True)
 return list(R0.values())

def atlas_high(j):
 Z={};N=Counter();raw=set();J0=set(product(A,B))
 I=12-j
 def add(G,t):
  assert len(G)==47 and all(sum(u in e for e in G)>=5 for u in C)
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
 if j==8:
  # Two-D contact: every retained D touches the same retained A
  # vertex, and the other retained A owns the full B row.
  for U,V in ((A,B),(B,A)):
   Q=F|{ed(D[t],U[0])for t in range(4)}|{ed(U[1],v)for v in V}
   for Z0 in combinations_with_replacement(V,3):
    add(Q|{ed(u,v)for u,v in zip(U[2:],Z0)},80)
 # One-D contact leaving a 2-by-4 A/B block. Since there are only
 # 3 or 4 D bridges and five retained D vertices, it is complete.
 for U,V in ((A,B),(B,A)):
  AB={ed(u,v)for u,v in product(U[:2],V[:4])}
  finish(set(),AB,set(),(),D,84)
 if j==9:
  # Without the 2-by-4 retained case there have to be both an
  # A row and a B column to support the six required contacts.
  AB={ed(A[0],v)for v in B}|{ed(v,B[0])for v in A}
  finish(set(),AB,set(),(),D,90)
 print('J',j,'raw',dict(N),'atlas',len(Z),flush=True)
 return list(Z.values())


def atlas_bodies(m):
 A0=tuple(range(6,11));U=tuple(range(11));full=set(combinations(U,2))
 W=list(combinations(range(5),2));J={};P={}
 for x in range(1,1<<len(W)):
  H={e for k,e in enumerate(W)if x>>k&1}
  if any(set(combinations(T,2))<=H for T in combinations(range(5),3)):continue
  a=canon(5,H);assert a is not None
  J.setdefault(a[0],a[0])
 def ms(L):return sum(1<<u for u in L)
 for Q in J.values():
  H=set(Q);H0={(a+6,b+6)for a,b in H}
  masks=sorted([(M.bit_count(),M)for M in range(1,32)if all(not(M>>a&1 and M>>b&1)for a,b in H)]+[(0,0)])
  TL=[]
  def rec(k,i,need,union):
   if k==0:
    if need or union!=31:return
    E=full-H0-{(d+0,u+6)for d,(_,M)in enumerate(TL)for u in bits(M)}
    assert len(E)==m
    Adj=[0]*len(U)
    for u,v in E:Adj[u]|=1<<v;Adj[v]|=1<<u
    if next(isets(Adj,7),None) is not None:return
    # Keep the pinned D/A recognition, not just the untyped body.
    code=canon(16,E|{(u,11)for u in D}|{(u,12)for u in A0}|{(11,13),(12,14),(12,15)})[0]
    P.setdefault(code,sorted(E));return
   if need<k*masks[i][0] or need>k*masks[-1][0]:return
   for j in range(i,len(masks)):
    s,M=masks[j]
    if k*s>need:break
    TL.append((s,M));rec(k-1,j,need-s,union|M);TL.pop()
  rec(6,0,55-m-len(H),0)
 return list(P.values())
def atlas_nonclique(m):
 P=atlas_bodies(m);J={};T=Counter()
 print('bodies',m,len(P),flush=True)
 for F0 in P:
  E0=set(F0);B0=tuple(range(11,16));A0=tuple(range(6,11));V0=tuple(range(11))
  need=[u for u in V0 for _ in range(max(0,5-sum(u in e for e in E0)))]
  n=37-m
  if len(need)>n:continue
  for X in combinations_with_replacement(V0,n-len(need)):
   M=Counter([*need,*X])
   groups=[]
   if n==5:groups=[()]
   elif n==6:groups=[(b,)for b in combinations(sorted(M),2)]
   else:
    groups=[(b,)for b in combinations(sorted(M),3)]
    D0=list(combinations(sorted(M),2))
    guards=[]
    for x,y in combinations_with_replacement(D0,2):
     if Counter((*x,*y))<=M:guards.append((x,y))
    groups+=guards
   for group in groups:
    L=M.copy();F1=set()
    for i,G in enumerate(group):
     for u in G:
      L[u]-=1;F1.add((u,B0[i]))
    F1.update(zip(L.elements(),B0[len(group):]))
    F=E0|F1|set(combinations(B0,2))
    assert len(F)==47 and all(sum(u in e for e in F)>=5 for u in C)
    for orient in (0,1):
     f=F if orient==0 else {ed(u if u<6 else u+5 if u<11 else u-5,v if v<6 else v+5 if v<11 else v-5)for u,v in F}
     key=canon(21,f|K)
     assert key is not None
     J.setdefault(key[0],(m,sorted(f)))
   T['destination_multisets']+=1
 print('atlas',m,len(J),dict(T),flush=True)
 return list(J.values())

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
   q=4*k-k*(k-1)//2-sum(((s>>u)^(s>>v))&1 for u,v in E)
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
 p.add_argument("case",type=int,choices=(*range(10),30,31,32))
 p.add_argument("--jobs",type=int,default=3)
 t=p.parse_args();j=t.case
 Z=atlas_nonclique(j)if j>=30 else atlas_high(j)if j>=8 else atlas_clique(j)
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
    assert {ed(m[x],m[y])for x,y in E1}==E
    assert sorted(m[u]for L in C0 for u in L)==list(range(26))
    assert all(ed(m[x],m[y])not in E for L in C0 for x,y in combinations(L,2))
 links=sum(v for k,v in T.items()if k.endswith(':LINK'))
 col=sum(v for k,v in T.items()if k.endswith(':COLOUR'))
 observed=(len(Z),links,col,len(U))
 counts={0:(1087,356564,52464,7302),1:(1812,294220,28556,6323),
         2:(2682,271679,13188,3646),3:(3026,213892,3660,2051),
         4:(3088,191262,9126,4842),5:(4094,401787,55368,13315),
         6:(4156,171639,26842,6900),7:(4472,68175,11952,2819),
         8:(32,9216,3579,739),9:(132,0,0,0),30:(14900,11108,0,0),
         31:(22168,20840,0,0),32:(14202,42622,1539,228)}
 assert observed==counts[j],(j,observed)
 print(j,*observed)
 print(dict(T))
if __name__=='__main__':
 main()
