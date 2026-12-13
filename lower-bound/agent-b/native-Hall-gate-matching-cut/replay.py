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
d=json.loads(Path(__file__).with_name('graph.json').read_text());E,P=geom(d);n=d['n'];R=d['gate_roots'];a,c,b,z=R
assert n==27 and len(E)==142 and list(map(len,P))==[71,71]
G17=E&pairs(range(17))
assert all(G17&pairs(q)for q in I.combinations(range(17),3))
F=set(map(tuple,d['gate_edges']));V={u for f in F for u in f};assert len(V)==14 and V&set(range(17))==set(R)
assert E==G17|F and F&G17=={edge(a,c),edge(c,z),edge(z,b),edge(b,a)}
old=V-set(R);join_rank8(old,F)
assert all(edge(u,a)in F or edge(u,z)in F for u in old)
assert all(edge(u,c)in F or edge(u,b)in F for u in old)
# Given alternating two colours, each opposite pair jointly forbids a
# different colour on the ten-site rank-eight old graph; seven cannot suffice.
J={v:i for i,v in enumerate(sorted(V))};H={edge(J[u],J[v])for u,v in F}
W=[(0,1,1,2),(0,1,2,0),(0,1,2,3)]
for p in W:
 x=find(14,H,9,[(J[u],v)for u,v in zip(R,p)])
 assert x is not None and all(x[u]!=x[v]for u,v in H)
for p in patterns(4):
 if p in W:continue
 if any(p[R.index(u)]==p[R.index(v)]for u,v in F if {u,v}<=set(R)):continue
 assert p==(0,1,1,0) and find(14,H,9,[(J[u],v)for u,v in zip(R,p)])is None
# The exact old shape of every ordinary nine-word is eight nonedge pairs plus one singleton.
U=(1<<17)-1;S=[U^(1<<u)for u in range(17)]
for u,v in G17:S[u]^=1<<v;S[v]^=1<<u
def rec(mask,m):
 if mask==0:yield m;return
 k=mask&-mask;u=k.bit_length()-1;mask^=k
 h=S[u]&mask
 while h:
  x=h&-h;h^=x
  yield from rec(mask^x,m+(edge(u,x.bit_length()-1),))
total=gone=0
for g in range(17):
 for m in rec(U^(1<<g),()):
  total+=1;gone+=edge(a,z)in m and edge(c,b)in m
assert total==34896 and gone==1392 and total-gone==33504
assert total==d['old_modes'] and total-gone==d['possibly_surviving']
w=d['word9'];assert len(w)==n and set(w)<=set(range(9))and all(w[u]!=w[v]for u,v in E)
# Old order 17 alpha<=2 proves nine necessary. The domains intersect exactly.
print('27/142, true layers 71+71, exact nine; 1,392 of 34,896 full old matching modes excluded')
