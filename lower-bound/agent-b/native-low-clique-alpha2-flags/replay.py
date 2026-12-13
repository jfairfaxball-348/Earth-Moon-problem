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
q=json.loads(Path(__file__).with_name('graph.json').read_text())
def matching(A,F):
 if not A:yield ();return
 a=min(A)
 for b in sorted(A-{a}):
  if edge(a,b)not in F:
   yield from (((a,b),)+z for z in matching(A-{a,b},F))
def cap(d):
 E,P=geom(d);n=d['n'];assert n==20 and len(E)==93
 O=set(d['old']);A=set(range(n))-O
 F=E&pairs(O);assert len(O)==17 and len(F)==82 and not E&pairs(A)
 assert all(F&pairs(c)for c in I.combinations(sorted(O),3))
 assert not any(pairs(c)<=F for c in I.combinations(sorted(O),8))
 assert max(sum(v in f for f in E)for v in A)<7
 R={a:[u for u in O if edge(a,u)in E]for a in A}
 for a,s in d['flags']:assert set(R[a])=={v for v in O-{s}if edge(s,v)not in F}
 proper(E,d['word9'],n,9)
 # The three flags imply the anchors are singleton in the same old mode.
 # Every old mode has exactly one singleton, and each proposed singleton
 # has a matching witness; a low-degree probe always has a non-matching alternative.
 for a,s in d['flags']:
  m=next(matching(O-{s},F),None);assert m is not None
  z={u:j for j,p in enumerate(((s,),)+m)for u in p}
  for b,h in d['flags']:
   allowed=set(range(9))-{z[v]for v in R[b]};assert len(allowed)>1
   z[b]=z[h]if a==b else min(allowed-{z[h]})
  proper(E,[z[u]for u in range(n)],n,9)
 z={u:d['word9'][u]for u in O}
 for b,h in d['flags']:
  allowed=set(range(9))-{z[v]for v in R[b]};assert len(allowed)>1
  z[b]=min(allowed-{z[h]})
 proper(E,[z[u]for u in range(n)],n,9)
 print('20/93 exact nine, actual layers',list(map(len,P)),'K8-free, exact states 000,100,010,001')
def even(d):
 E,P=geom(d);n=d['n'];O=set(range(n))
 assert n==16 and len(E)==79 and all(E&pairs(c)for c in I.combinations(range(n),3))
 assert not any(pairs(c)<=E for c in I.combinations(range(n),8))
 assert next(matching(O,E),None)is None
 proper(E,d['word9'],n,9)
 a=[u for u in O if all(edge(u,v)in E for v in O-{u})];assert len(a)==1
 L=O-set(a)
 assert all(next(matching(L-{u},E),None)is not None for u in L)
 print('16/79 exact nine, actual layers',list(map(len,P)),'K8-free, one universal and all other sites available as the second singleton')
for d in q['flags']:cap(d)
for d in q['even_banks']:even(d)
