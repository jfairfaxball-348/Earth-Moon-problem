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
for d in json.loads(Path(__file__).with_name('graph.json').read_text()):
 E,P=geom(d)
 n=d['n'];R=set(d['reservoir']);p=d['apex'];C=sorted(d['cycle']);K=sorted(d['clique']);Q=set(K)|{p};U=set(C)|Q
 assert n==14 and len(E)==66 and set(range(n))-{u for f in E for u in f}=={12}
 assert len(R)==7 and len(R&U)==5 and R-U=={11,13} and not pairs(R)<=E
 assert E&pairs(R)!=(pairs(R))
 assert pairs(U)-pairs(C)<=E and len(Q)==6 and len(C)==5
 H=E&pairs(C);assert all(sum(v in f for f in H)==2 for v in C)
 S1=set();count=0;fixed=set(range(n))-{12}
 for q in patterns(5):
  if max(q)!=2:continue
  W=dict(zip(sorted(Q),range(6)))|dict(zip(C,[6+i for i in q]))
  if any(W[u]==W[v]for u,v in H):continue
  S1.update(u for u in W if sum(x==W[u]for x in W.values())==1)
  L=[sorted(set(range(9))-{W[u]for u in W if edge(u,p)in E})for p in (11,13)]
  assert all(L)
  for a,b in I.product(*L):
   Z=W|{11:a,13:b}
   if (11,13)in E and a==b:continue
   M={Z[u]for u in R};assert len(M)==7
   fixed={u for u in fixed if Z[u]not in M}
   count+=1
 assert 9*count==d["words"] and S1==U and not fixed
 # Active vertex 12 is only nominal, so an Euler check must discard it.
 assert len(E)==6*13-12
 for u,v in ((11,7),(13,5)):
  assert edge(u,v)not in E
  Nu={x for x in range(n)if edge(u,x)in E}
  Nv={x for x in range(n)if edge(v,x)in E}
  assert Nu<=Nv
  Z=R-{u}|{v};F={f for f in E if u not in f}
  assert pairs(Z)<=F
 print('active 13/66, exact seven hues',sorted(R),'active canonical words',count,'both default deletions revert to a literal K7')
