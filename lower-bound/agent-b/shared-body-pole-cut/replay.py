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
E,P=geom(d);n=d['n'];O=set(range(17));D=set(range(17,n))
assert n==27 and len(E)==142 and list(map(len,P))==[70,72]
F=E&pairs(O);c,s=join_rank8(D,E)
assert all(F&pairs(t)for t in I.combinations(O,3))
w=d['word9'];proper(E,w,n,9)
p,=d['real_poles']
assert all(edge(p,x)in E for x in D)
G=[tuple(sorted(q))for q in d['forced_ineq']]
assert G==[(0,12)]
Q=[]
for (a,b),(u,v) in d['proof_clauses']:
 A=(a,b);B=(u,v)
 assert len(set(A+B))==4 and pairs(A+B)&F=={edge(x,y)for x in A for y in B}
 Q.append((A,B))
for a,b in G+[x for q in Q for x in q]:
 assert (a,b)not in F and all(edge(a,x)in E or edge(b,x)in E for x in D)
for a,b in G:assert p not in (a,b) and (edge(p,a)in F or edge(p,b)in F)
# Rank-eight D uses all but at most one ordinary-nine colour. The pole
# and any equal full-cover pair must use that same missing colour.
# Verify exact list-extension counts directly, independently of the proof flags.
A=masks(n,E)
def match(S,M):
 if not S:yield M;return
 a=min(S)
 for b in sorted(S-{a}):
  if edge(a,b)not in F:yield from match(S-{a,b},M+((a,b),))
def ext(M):
 old_col={v:j for j,t in enumerate(M)for v in t}
 S=set(D)
 L={u:511 & ~sum(1<<j for j in {old_col[v]for v in O if edge(u,v)in E})for u in S}
 def go(L):
  if not L:return True
  v=min(L,key=lambda u:(L[u].bit_count(),-A[u].bit_count()))
  vals=L.pop(v)
  while vals:
   a=vals&-vals;vals^=a
   if go({u:(x&~a)if A[v]>>u&1 else x for u,x in L.items()}):return True
  return False
 return go(L)
N=R=X=0
for s in O:
 for m in match(O-{s},()):
  N+=1
  bad=any(q in m for q in G)or any(a in m and b in m for a,b in Q)
  R+=bad
  if not bad:
   assert ext(((s,),)+m);X+=1
assert (N,R,X)==(34896,4768,30128) and (N,R,X)==(d['old_modes'],d['certified_rejected'],d['projection_extends'])
print('27/142 actual 70+72; exact nine; one real pole, 4,768 old ordinary-nine partitions excluded (30,128 extend)')
