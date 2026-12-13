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
d=json.loads(Path(__file__).with_name('graph.json').read_text());E,P=geom(d)
n=d['n'];assert n==27 and len(E)==145 and [len(p)for p in P]==[71,74]
O=set(d['old']);D=set(d['rank8']);assert O==set(range(17)) and D==set(range(17,27))
B=set(map(tuple,d['old_edges_added']));assert B=={(0,5),(5,10),(10,15)} and B<=E
F=(E-B)&pairs(O);assert all(F&pairs(t)for t in I.combinations(O,3))
C,S=join_rank8(D,E);pole,=d['root_pole'];assert pole==15 and all(edge(pole,x)in E for x in D)
assert edge(pole,0)in F or edge(pole,12)in F
assert all(edge(0,x)in E or edge(12,x)in E for x in D)
assert (0,12)not in F
proper(E,d['word9'],n,9)
A=masks(n,E)
def match(S,M):
 if not S:yield M;return
 a=min(S)
 for b in sorted(S-{a}):
  if edge(a,b)not in F:yield from match(S-{a,b},M+((a,b),))
def ext(M):
 old_col={v:j for j,t in enumerate(M)for v in t}
 L={u:511 & ~sum(1<<j for j in {old_col[v]for v in O if edge(u,v)in E})for u in D}
 def go(L):
  if not L:return True
  v=min(L,key=lambda u:(L[u].bit_count(),-A[u].bit_count()))
  vals=L.pop(v)
  while vals:
   a=vals&-vals;vals^=a
   if go({u:(x&~a)if A[v]>>u&1 else x for u,x in L.items()}):return True
  return False
 return go(L)
N=prior=new=old_new=0
bins=[0,0,0]
for s in O:
 for m in match(O-{s},()):
  N+=1
  added=set(m)&B
  old_new+=not added
  # Any original mode containing (0,12) has the pole colour conflict.
  if (0,12)in m:continue
  assert ext(((s,),)+m)
  prior+=1
  for i,f in enumerate(sorted(B)):bins[i]+=f in added
  # Opposite edges of the three-edge path may co-occur.
  new+=not added
assert (N,prior,new)==(34896,30128,9008)
assert prior==d['old_projection_before'] and new==d['potentially_surviving']
print('27/145 true layers 71+74, exact nine; previous 30,128 extend, now exactly 9,008; per-edge cuts',bins,'new old modes',old_new)
