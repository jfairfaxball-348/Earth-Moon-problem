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
E,P=geom(d);O=set(range(17));H=E&pairs(O);assert len(H)==85 and len(E)==145
def autom(S,M):
 if not S:yield M;return
 a=min(S)
 for b in sorted(S-{a}):
  if edge(a,b)not in H:yield from autom(S-{a,b}, M+((a,b),))
# The prior native chart has exactly these extending old modes. That lemma
# is replayed in the main native old-frame palette cut checkpoint.
M=[p for u in O for p in autom(O-{u},())if (0,12)not in p]
assert len(M)==9008
K=set.union(*map(set,M));B={e:0 for e in K}
for i,q in enumerate(M):
 for e in q:B[e]|=1<<i
U=(1<<len(M))-1
Z=[]
for c in d['clique_blockers']:
 Q=set(c['clique']);L=set(map(tuple,c['required']))
 assert len(Q)==9 and pairs(Q)-E==L and len(L)==2
 Z.append(L)
def exact_cover(limit, blockers):
 seen=set();S=set()
 def go(U,A):
  if not U:S.add(A);return
  if len(A)==limit or A in seen:return
  seen.add(A)
  x=(U&-U).bit_length()-1
  for c in M[x]:
   Q=A|{c}
   if any(z<=Q for z in blockers):continue
   go(U&~B[c],Q)
 go(U,frozenset())
 return S,len(seen)
small,it=exact_cover(3,[]);assert not small
covers,it=exact_cover(4,[])
assert covers==set(frozenset(map(tuple,c))for c in d['minimum_covers'])
for C,Q in zip(d['minimum_covers'],d['cover_cliques']):assert len(Q)==10 and pairs(Q)<=E|set(map(tuple,C))
rest,it=exact_cover(5,Z);assert not rest
print('exact independent branch proof: minimum four old additions, two menus; each restores K10; none of the K9-free old-edge sets of size <=5 covers all 9008 modes; visited',it)
