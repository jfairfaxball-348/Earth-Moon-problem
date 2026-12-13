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
q=json.loads(Path(__file__).with_name('graph.json').read_text());d=q['plate'];H=q['bank'];F,PP=geom(H);E,P=geom(d)
assert H['n']==16 and len(F)==80 and d['n']==19 and len(E)==89
O=set(range(16));S=set(range(16,19));assert E&pairs(O)==F and not E&pairs(S)
assert all(F&pairs(t)for t in I.combinations(O,3))
assert not any(pairs(t)<=E for t in I.combinations(range(19),8))
u,=[v for v in O if sum(v in f for f in F)==15];B=O-{u}
p=d['flags'];assert set(s for t,s in p)<=B and {t for t,s in p}==S
for t,s in p:assert {v for v in O if edge(t,v)in E}=={v for v in O-{s}if edge(s,v)not in F}
def matching(A):
 if not A:yield ();return
 a=min(A)
 for b in A-{a}:
  if edge(a,b)not in F:
   for z in matching(A-{a,b}):yield ((a,b),)+z
proper(E,d['word9'],19,9)
for t,s in p:
 m=next(matching(B-{s}),None);assert m
 W={v:i for i,f in enumerate(((u,),(s,))+m)for v in f}
 for a,b in p:
  L=set(range(9))-{W[v]for v in O if edge(a,v)in E}
  assert len(L)>=2
  W[a]=W[b]if a==t else min(L-{W[b]})
 proper(E,[W[v]for v in range(19)],19,9)
W={u:d['word9'][u]for u in O}
for t,s in p:W[t]=min(set(range(9))-{W[s]}-{W[v]for v in O if edge(t,v)in E})
proper(E,[W[v]for v in range(19)],19,9)
print('19/89 actual layers',list(map(len,P)),'even rank-nine bank, K8-free, exact flags 000,001,010,100')
