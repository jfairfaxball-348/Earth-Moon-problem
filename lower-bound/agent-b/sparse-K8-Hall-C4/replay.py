"""Independent sparse K8 Hall C4 replay."""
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

from pathlib import Path
d=json.loads(Path(__file__).with_name('graph.json').read_text())
E,P=geom(d);n=d['n'];R=d['roots']
assert n==12 and len(E)==48 and list(map(len,P))==[23,25]
D=set(range(8));Q=[set(map(tuple,q))for q in d['old_pages']]
assert not Q[0]&Q[1] and Q[0]|Q[1]==pairs(D)
L=d['support'];B=d['root_attachment']
assert sorted(v for row in L for pair in row for v in pair)==list(range(8))
for h in range(2):
 assert len(L[h])==len(B[h])==2
 assert all(tuple(a)in Q[h]for a in L[h])
 assert P[h]==Q[h]|{e for a,b in zip(L[h],B[h])for e in pairs(a+b)}
assert {e for e in E if set(e)<=set(R)}=={edge(R[i],R[(i+1)%4])for i in range(4)}
for a,b in ((R[0],R[2]),(R[1],R[3])):
 assert all(edge(a,u)in E or edge(b,u)in E for u in D)
# The two opposite matches would exclude two distinct hues from K8.
allowed={(0,1,0,2),(0,1,2,1),(0,1,2,3)}
for p in patterns(4):
 if any(p[R.index(a)]==p[R.index(b)]for a,b in E if {a,b}<=set(R)):continue
 w=find(n,E,9,tuple(zip(R,p)))
 assert (w is not None)==(p in allowed),(p,w)
assert {tuple(w)for w,c in d['words']}==allowed
for p,w in d['words']:
 assert [w[u]for u in R]==p and len(w)==n and set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in E)
if d['word8']:proper(E,d['word8'],n,8)
print('12/48, actual pages 23+25; at least three boundary colours, and both single matches allowed in ordinary nine')
