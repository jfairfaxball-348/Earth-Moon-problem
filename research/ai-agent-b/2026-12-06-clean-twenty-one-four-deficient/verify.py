"""Four unit-deficient lists: independent standard-library exhaustion."""
import argparse,collections,functools,itertools as I,json,math
from pathlib import Path

N=4;COLOURS=7;MASK=127;PAIRS=tuple(I.combinations(range(N),2));PERMS=tuple(I.permutations(range(N)))
def edge(a,b):return (min(a,b),max(a,b))
def options(i):return tuple(sum(1<<x for x in A) for A in I.combinations(range(7),i))
OPT=[options(i) for i in range(8)]
def bits(x):
 while x:
  u=x&-x;x^=u;yield u.bit_length()-1

def reps(gallai=False):
 R=[]
 for k in range(64):
  D=frozenset(e for j,e in enumerate(PAIRS) if k>>j&1)
  W=[frozenset(edge(p[a],p[b]) for a,b in D) for p in PERMS]
  if tuple(sorted(D))!=min(tuple(sorted(X)) for X in W):continue
  if gallai and len(D)<6 and any(all(edge(p[j],p[(j+1)%4]) in D for j in range(4)) for p in PERMS):continue
  R.append((D,[p for p,X in zip(PERMS,W) if X==D]))
 return tuple(sorted(R,key=lambda x:(-len(x[0]),sorted(x[0]))))

def palette_profiles():
 P=collections.defaultdict(list)
 for cols in I.combinations_with_replacement(range(16),7):
  L=tuple(sum(1<<c for c,v in enumerate(cols) if v>>i&1) for i in range(N))
  P[tuple(v.bit_count() for v in L)].append(L)
 return P

def make(E):
 N0=[set() for _ in range(4)]
 for x,y in E:N0[x].add(y);N0[y].add(x)
 U=set(range(4));P=[]
 while U:
  a=min(U);C={a};Z=[a];U.remove(a)
  while Z:
   j=Z.pop()
   for x in N0[j]&U:U.remove(x);C.add(x);Z.append(x)
  P.append(tuple(sorted(C)))
 @functools.lru_cache(maxsize=200000)
 def test(L):
  W=[i for i,v in enumerate(L) if v>=0]
  if not W:return True
  x=min(W,key=lambda j:L[j].bit_count());A=L[x]
  while A:
   w=A&-A;A^=w;Q=list(L);Q[x]=-1
   for j in N0[x]:
    if Q[j]>=0:Q[j]&=~w
   if test(tuple(Q)):return True
  return False
 return N0,P,test

def connected(P,E,D):
 r=[set() for _ in range(8)]
 for x,y in I.chain(P,((x+4,y+4) for x,y in D),((i,4+j) for j,M in enumerate(E) for i in bits(M))):
  r[x].add(y);r[y].add(x)
 z={0};q=[0]
 while q:
  for v in r[q.pop()]-z:z.add(v);q.append(v)
 return len(z)==8

def any_nonextending(good,s):
 # Choose lists on three vertices. The fourth can avoid extension
 # precisely when enough colours avoid every compatible good tuple.
 O=sorted(range(4),key=lambda i:len(OPT[s[i]]))
 A,B,C,D=O;R=[[[] for _ in range(7)] for _ in range(7)]
 for z in good:R[z[A]][z[B]].append((z[C],1<<z[D]))
 need=8-s[D]
 for LA,LB in I.product(OPT[s[A]],OPT[s[B]]):
  U=[0]*7
  for a in bits(LA):
   for b in bits(LB):
    for c,d in R[a][b]:U[c]|=d
  for LC in OPT[s[C]]:
   w=0
   for c in bits(LC):
    w|=U[c]
    if w.bit_count()>=need:break
   else:return True
 return False

def check(P,W,B,stats):
 pn,parts,test=make(P)
 for D,autom in W:
  cross=21-len(P)-len(D)
  if not 0<=cross<=16:continue
  degD=tuple(sum(i in uv for uv in D) for i in range(4))
  A=tuple(z for z in I.product(range(7),repeat=4) if all(z[u]!=z[v] for u,v in D))
  Aset=set(A)
  for E in I.product(range(16),repeat=4):
   if sum(a.bit_count() for a in E)!=cross or any(E>tuple(E[j] for j in p) for p in autom):continue
   s=[degD[j]+a.bit_count()-1 for j,a in enumerate(E)]
   if min(s)<1 or not connected(P,E,D):continue
   stats['connected_attachments']+=1
   Q=[tuple(j for j,x in enumerate(E) if x>>i&1) for i in range(4)]
   size=tuple(len(pn[i])+len(Q[i]) for i in range(4))
   guaranteed=max(math.prod(max(0,s[x]-sum(edge(x,y) in D for y in p[:i])) for i,x in enumerate(p)) for p in PERMS)
   for L in B[size]:
    if not test(L):continue
    stats['old_list_vectors']+=1
    if len(P)==6 and (L[0]&L[1]&L[2]&L[3]).bit_count()<3:continue
    J=[]
    for C in parts:
     Z=[MASK]*4
     for i in C:
      for j in Q[i]:Z[j]&=L[i]
     J.append((C,Z))
    if sum(math.prod(z.bit_count() for z in V) for _,V in J)<guaranteed:continue
    bad=set()
    for C,Z in J:
     for z in I.product(*(bits(w) for w in Z)):
      if z not in Aset or z in bad:continue
      R=[-1]*4;valid=True
      for i in C:
       used={z[j] for j in Q[i]}
       if len(used)!=len(Q[i]):valid=False;break
       R[i]=L[i]&~sum(1<<u for u in used)
       assert R[i].bit_count()==len(pn[i])
      if valid and not test(tuple(R)):bad.add(z)
    if len(bad)<guaranteed:continue
    stats['exact_list_obstruction_checks']+=1
    assert not any_nonextending((z for z in A if z not in bad),s), (P,D,E,L,s)
 return True

def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);p.add_argument('--start',type=int,default=0);p.add_argument('--count',type=int,default=9);a=p.parse_args()
 W=reps();P=reps(True);assert len(W)==11 and len(P)==9
 B=palette_profiles();Z=[]
 for j,(Q,_) in enumerate(P):
  if j not in range(a.start,a.start+a.count):continue
  S=collections.Counter();assert check(Q,W,B,S)
  q=dict(representative=j,edges=sorted(Q),counts=dict(S));Z.append(q)
  a.out.write_text(json.dumps(Z,indent=2)+'\n');print(q,flush=True)
if __name__=='__main__':main()
