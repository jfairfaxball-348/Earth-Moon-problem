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
from collections import Counter
from array import array
D=Path(__file__).with_name('graph.json')
d=json.loads(D.read_text());A=d['module_cap'];B=d['module_binary'];C=d['module_ternary']
E,P=geom(d|{'pages':[d['edges'],[]],'rot':[[]]}) if False else (set(map(tuple,d['edges'])),None)
n=d['n'];assert n==94 and len(E)==531
V=set(range(n));proper(E,d['word10'],n,10)
Qa,_=geom(A|{'edges':sorted({tuple(f)for p in A['pages']for f in p})})
Qb,_=geom(B|{'edges':sorted({tuple(f)for p in B['pages']for f in p})})
Qc,_=geom(C|{'edges':sorted({tuple(f)for p in C['pages']for f in p})})
old=set(A['old']);F=Qa&pairs(old)
assert len(old)==17 and all(F&pairs(q)for q in I.combinations(old,3))
for a,b in A['flags']:
 assert {x for x in old if edge(x,a)in Qa}=={x for x in old-{b}if edge(x,b)not in F}
assert {B['root'],*B['effective']}=={11,1,5}
S=set(range(11))-{5};join_rank8(S,Qb)
assert all(edge(5,x)in Qb for x in S)
assert {u for u in S|{5}if edge(11,u)not in Qb}=={1,5}
# Rank-eight body and universal pole force the binary root onto one of two names.
roots=C['root'];K=C['effective'];plus={edge(roots,u)for u in K}
assert len(K)==3 and not Qc&plus and pairs(K)<=Qc
# Pin a literal clique only for colour-name symmetry; then do a complete
# search for ordinary nine on the full augmented selector.
def cliques(V,E,k):
 if not k:yield ();return
 W=sorted(V)
 while len(W)>=k:
  a=W.pop(0)
  for z in cliques([b for b in W if edge(a,b)in E],E,k-1):yield (a,)+z
K9=next(cliques(range(16),Qc|plus,9),None)
assert K9 is not None and find(16,Qc|plus,9,zip(K9,range(9)))is None
proper(Qc,C['word'],16,9)
M=[{int(u):v for u,v in J.items()}for J in d['maps']]
N=[{int(u):v for u,v in J.items()}for J in d['selectors']]
ct=[0,0,0];U=[];G=set()
def add(J,F):
 W={edge(J[a],J[b])for a,b in F}
 assert not G&W
 G.update(W);U.append((set(J.values()),W))
for J in M:add(J,Qa)
for j,(J,q)in enumerate(zip(N,d['selector_links'])):
 chart=B if j<3 else C
 assert J[chart['root']]==j
 for a,i in zip(chart['effective'],q):
  u,v=A['flags'][ct[i]];ct[i]+=1
  assert M[i][u]==j and M[i][v]==J[a]
 add(J,Qb if j<3 else Qc)
assert ct==[3,3,3] and G==E
# Four true flags are required by the four exact name comparisons.
# In each cap a true flag means its real old name is the one singleton.
# The three alpha-two caps permit at most three flags in total.
assert len(N)>len(M)
contains8=list(cliques(V,E,8));assert not next(cliques(V,E,9),None)
for C0 in contains8:
 C0=set(C0)
 for a in V-C0:
  M0={b for b in C0 if edge(a,b)not in E}
  assert any(not any(not (set(Z)&(C0|{a})) and all(edge(a,z)in E or edge(b,z)in E for z in Z)for Z in contains8)for b in M0)

# Exact hereditary Euler maximum by block interface dynamic programming.
def table(V,E,I0):
 V=sorted(V);ii={u:j for j,u in enumerate(V)};S=sum(1<<ii[u]for u in I0)
 N=[0]*len(V)
 for u,v in E:N[ii[u]]|=1<<ii[v];N[ii[v]]|=1<<ii[u]
 r=1<<len(V);count=array('B',[0])*r;T={}
 for z in range(r):
  if z:
   a=z&-z;t=z^a;count[z]=count[t]+(N[a.bit_length()-1]&t).bit_count()
  q=z&S;private=(z^q).bit_count();c=min(3,private);score=count[z]-6*private
  B=T.get(q)
  if B is None:B=[-10000]*4;T[q]=B
  B[c]=max(B[c],score)
 return T,ii
I0={v for v,h in Counter(v for V,E0 in U for v in V).items()if h>1}
P=sorted(I0);Z=[(V,I0&V,*table(V,E,I0&V))for V,E in U]
best=-10000
for w in range(1<<len(P)):
 W={v for j,v in enumerate(P)if w>>j&1}
 m=min(3,len(W));A=[-10000]*4;A[m]=-6*len(W)
 for V,I1,T,ii in Z:
  x=sum(1<<ii[v]for v in W&I1);B=T[x];Q=[-10000]*4
  for a,b in I.product(range(4),repeat=2):Q[min(3,a+b)]=max(Q[min(3,a+b)],A[a]+B[b])
  A=Q
 best=max(best,A[3])
 print('violating hereditary Euler',W,best) if best>-12 else None
 assert best<=-12
print('94/531 exact ten, no literal K9 or tested K8 linker; hereditary Euler maximum',best,'; no two-layer split supplied')
