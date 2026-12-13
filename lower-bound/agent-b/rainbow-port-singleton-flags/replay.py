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
n=d['n'];assert n==14 and len(E)==72 and list(map(len,P))==[36,36]
D=set(d['oldbody']);C,S=map(set,join_rank8(D,E));v=d['apex'];X=set(d['triangle'])
assert set(range(n))==D|{v}|X and not (E&pairs(X))
assert all(edge(v,u)in E for u in D)
p=d['flag_pairs'];assert p==[[11,4],[12,2],[13,1]]
assert all(a in X and b in S and edge(a,b)not in E for a,b in p)
for a,b in p:
 for z in S-{b}:
  # No different rim site can share b's hue without being seen.
  assert edge(b,z)in E or edge(a,z)in E
t,u=d['default_pair'];assert (t,u)==(13,v)
assert {x for x in D|{v} if edge(t,x)not in E}=={1,v}
proper(E,d['word9'],n,9)
R=sorted(S);K=sorted(C);cert={};num=0
for q in patterns(5):
 if max(q)!=2:continue
 w0=dict(zip(R,[z+6 for z in q]));w0.update(zip(K,range(5)));w0[v]=5
 if any(w0[a]==w0[b]for a,b in E if a in w0 and b in w0):continue
 s,=[R[i]for i in range(5)if q.count(q[i])==1]
 T=sorted(X)
 L=[set(range(9))-{w0[x]for x in w0 if edge(x,u)in E}for u in T]
 for z in I.product(*map(sorted,L)):
  num+=1;w0.update(zip(T,z));w=[w0[x]for x in range(n)]
  proper(E,w,n,9)
  f=''.join(str(int(w[a]==w[b]))for a,b in p)
  assert all(bit=='0'or p[i][1]==s for i,bit in enumerate(f))
  assert (w[13]==w[5])==(f[2]=='0')
  cert.setdefault(f,w.copy())
 for x in T:del w0[x]
assert set(cert)==set(d['flag_states']) and num==50
print('14/72, real 36+36; 50 canonical nine-words; exact named modes',sorted(cert),'and flag 3 complement is 13=5')
for k in sorted(cert):print(k,cert[k])
