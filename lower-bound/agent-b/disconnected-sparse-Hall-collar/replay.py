"""Native 17-body Hall-gate matching cut (stdlib replay)."""
import itertools as I, json, gzip, base64, sys
def edge(a,b):return (a,b) if a<b else (b,a)
def pairs(A):return set(I.combinations(sorted(A),2))
def proper(E,w,n,k):
 assert len(w)==n and set(w)==set(range(k))
 assert all(w[a]!=w[b] for a,b in E)
def geom(d):
 n=d['n'];E=set(map(tuple,d['edges']));P=[set(map(tuple,p))for p in d['pages']]
 assert len(P)==2 and P[0]|P[1]==E and not P[0]&P[1]
 assert len(E)==len(d['edges']) and all(0<=a<b<n for a,b in E)
 for T,R in zip(P,d['rot']):
  assert len(R)==n and all(len(x)==len(set(x))for x in R)
  D={(u,v)for u,U in enumerate(R) for v in U};assert D=={p for a,b in T for p in ((a,b),(b,a))}
  S=set(range(n))
  while S:
   a=min(S);S.remove(a);V=[a]
   for u in V:
    for v in R[u]:
     if v in S:S.remove(v);V.append(v)
   P0={(u,v)for u,v in D if u in V};m=len(P0)//2;f=0
   if not P0:continue
   while P0:
    s=x=min(P0);f+=1
    while x in P0:
     P0.remove(x);u,v=x;x=(v,R[v][(R[v].index(u)-1)%len(R[v])])
    assert x==s
   assert len(V)-m+f==2
 return E,P
def masks(n,E):
 B=[0]*n
 for a,b in E:B[a]|=1<<b;B[b]|=1<<a
 return B
def find(n,E,k,fixed=()):
 A=masks(n,E);L=[(1<<k)-1]*n;W=[-1]*n;U=(1<<n)-1;S=0
 for u,c in fixed:
  assert L[u]>>c&1
  W[u]=c;S|=1<<c;U^=1<<u
  x=A[u]&U
  while x:
   g=x&-x;x^=g;L[g.bit_length()-1]&=~(1<<c)
 def go(U,S):
  if not U:return W.copy()
  B=[u for u in range(n) if U>>u&1]
  u=min(B,key=lambda a:(L[a].bit_count(),-(U&A[a]).bit_count(),a))
  extra=((1<<k)-1)^S;C=L[u]&(S|(extra&-extra));U^=1<<u
  for c in range(k):
   t=1<<c
   if not C&t:continue
   X=[];V=A[u]&U
   while V:
    x=V&-V;V^=x;v=x.bit_length()-1
    if L[v]&t:L[v]^=t;X.append(v)
   W[u]=c;z=go(U,S|t)
   if z is not None:return z
   for v in X:L[v]^=t
  W[u]=-1
  return None
 return go(U,S)
def patterns(k):
 if k==0:yield ()
 else:
  for W in patterns(k-1):
   for i in range(2+max(W,default=-1)):yield W+(i,)
def join_rank8(D,E):
 C=[u for u in D if sum(u in e for e in E if set(e)<=D)==9]
 S=D-set(C);assert len(C)==len(S)==5 and pairs(D)-pairs(S)<=E
 M=masks(max(D)+1,{p for p in E if p[0] in S and p[1] in S})
 assert all(M[u].bit_count()==2 for u in S)
 # Every simple 2-regular graph of order five is C5.
 return C,S


from pathlib import Path
d=json.loads(Path(__file__).with_name('graph.json').read_text())
F,P=geom(d)
assert len(F)==48 and [len(q)for q in P]==[23,25]
assert F&pairs(range(8))==pairs(range(8))
proper(F,d['word8'],12,8)
old=set(range(8));R=set(range(8,12));A=d['roots']
assert len(set(A))==4 and set(A)==R
assert F&pairs(R)=={edge(A[i],A[(i+1)%4])for i in range(4)}
supp=set()
for h in range(2):
 for s,x in zip(d['support'][h],d['root_attachment'][h]):
  s0=set(s);x0=set(x)
  assert s0<=old and x0<=R and len(s0)==len(x0)==2
  assert not supp&s0;supp|=s0
  assert pairs(s0|x0)<=P[h]
assert supp==old
for a,b in ((A[0],A[2]),(A[1],A[3])):
 assert all(edge(a,i)in F or edge(b,i)in F for i in old)
def comp(V,Q):
 S=set(V);A=[]
 while S:
  u=min(S);S.remove(u);C=[u]
  for x in C:
   for y in sorted(S):
    if edge(x,y)in Q:S.remove(y);C.append(y)
  A.append(set(C))
 return A
assert sorted(map(len,comp(range(12),P[0])))==[4,8]
assert sorted(map(len,comp(range(12),P[1])))==[12]
for z in ((0,1,0,2),(0,1,2,1),(0,1,2,3)):
 assert find(12,F,9,zip(A,z))
assert not find(12,F,9,zip(A,(0,1,0,1)))
print('12/48 exactly eight; two opposite strip edges lie in distinct components on one layer; exact three ordinary-nine boundary patterns')
