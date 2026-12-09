"""Replay native cyclic clauses and a two-quiet conditional extension.
Python standard library for constructive graphs; NetworkX for exact
augmentation census on fixed 24/126 ownership.
"""
import base64,lzma,hashlib,itertools as I,json
from pathlib import Path

def e(u,v):
 assert u!=v
 return tuple(sorted((u,v)))
def E(p):return {e(*x) for x in p}
def K(V):return set(I.combinations(sorted(V),2))
def rot(n,F,R):
 assert len(R)==n
 darts={(v,u) for v,row in enumerate(R) for u in row}
 assert len(darts)==sum(map(len,R)) and {e(*d) for d in darts}==F
 assert all(0<=u<n and 0<=v<n and (v,u) in darts for u,v in darts)
 unseen=set(range(n))
 while unseen:
  V=[unseen.pop()]
  for v in V:
   for u in R[v]:
    if u in unseen:unseen.remove(u);V.append(u)
  D={(v,u) for v in V for u in R[v]};m=len(D)//2;f=int(not D)
  while D:
   u,v=start=min(D)
   while True:
    D.remove((u,v));u,v=v,R[v][(R[v].index(u)+1)%len(R[v])]
    if (u,v)==start:break
   f+=1
  assert len(V)-m+f==2

def pages(row):
 n=row['n'];P=[E(p) for p in row['pages']]
 assert len(P)==2 and all(len(p)==len(q) for p,q in zip(P,row['pages'])) and not P[0]&P[1]
 for p,R in zip(P,row['rotations']):rot(n,p,R)
 return P

def maskof(w,ports):return sum((w[a]==w[b])<<i for i,(a,b) in enumerate(ports))
def word(w,F,ports,mask,k=9):
 assert all(isinstance(c,int) and 0<=c<k for c in w)
 assert all(w[a]!=w[b] for a,b in F)
 assert maskof(w,ports)==mask

def ring_words(r,ports,maps):
 palette=[i%2 for i in range(r)]
 if r%2:palette[-1]=2
 for mask in range(1<<(2*r)):
  if not all(mask&((1<<i)|(1<<((i+1)%r))|(1<<(r+i))) for i in range(r)):continue
  w=[-1]*(8*r)
  for i,(u,v) in enumerate(ports[:r]):w[u]=2*palette[i];w[v]=w[u] if mask>>i&1 else w[u]+1
  for i,M in enumerate(maps):
   free=iter(sorted(set(range(9))-{w[v] for v in M[:4]}));a,b=M[4:6]
   w[a]=next(free);w[b]=w[a] if mask>>(r+i)&1 else next(free)
   for v in M[6:]:w[v]=next(free)
  yield mask,w

def verify(D):
 T=D['tile'];P=pages(T);ports=[tuple(p) for p in T['ports']]
 assert ports==[(0,1),(2,3),(4,5)] and P[0]|P[1]==K(range(10))-set(ports)
 for j,p in enumerate(P):
  assert len(p)==21 and all(1-j not in x for x in p)
  assert {(j,v) for v in range(2,10)}<=p
 R=[]
 for row in D['rings']:
  r=row['r'];n=row['n'];F=pages(row);U=F[0]|F[1]
  assert n==8*r and [len(p) for p in F]==[21*r]*2
  M=row['maps'];A=[tuple(p) for p in row['ports']]
  assert A==[(2*i,2*i+1) for i in range(2*r)]
  for i,m in enumerate(M):assert m==list(A[i]+A[(i+1)%r]+A[r+i])+list(range(4*r+4*i,4*r+4*i+4))
  for j,p in enumerate(P):assert F[j]=={e(m[u],m[v]) for m in M for u,v in p}
  W=dict(ring_words(r,A,M));assert len(W)=={3:45,4:161,5:573,6:2041}[r]
  for mask,w in W.items():word(w,U,A,mask)
  word(W[(1<<(2*r))-1],U,A,(1<<(2*r))-1,7)
  R.append((row,F,A,W));print('RING',r,n,len(U),len(W),'exact-seven',flush=True)
 assert [row['r'] for row,_,_,_ in R]==[3,4,5,6]
 row,F,A,W=R[0];b=D['signed'];B=pages(b);H=B[0]|B[1];M={int(k):v for k,v in b['map'].items()};v=b['split'];assert v in range(6,10)
 S=[P[0],{e(10 if x==v else x,10 if y==v else y) for x,y in P[1]}];Z=S[0]|S[1];L=ports+[(v,10)]
 assert len(Z)==42 and all(len(p)==21 for p in S)
 assert all(1-j not in p and (10 if j==0 else v) not in p for j in range(2) for p in S[j])
 ix,is_=b['shared'];assert set(M)==set(range(11)) and len(set(M.values()))==11
 assert set(M.values())&set(range(24))==set(A[ix]+A[is_]);assert set(M.values())|set(range(24))==set(range(31))
 assert e(M[0],M[1])==A[ix] and e(M[v],M[10])==A[is_]
 assert all(e(x,y) in F[0]|F[1] for x,y in I.product(A[ix],A[is_]))
 for j in range(2):assert B[j]==F[j]|{e(M[x],M[y]) for x,y in S[j]}
 assert len(H)==166 and [len(p) for p in B]==[83,83]
 C=[tuple(p) for p in b['ports']];assert C==A+[e(M[x],M[y]) for x,y in ports[1:]]
 assert len({x for p in C for x in p})==16 and all(p not in H for p in C)
 local={int(k):w for k,w in b['local_words'].items()};assert set(local)==set(range(16))-{8}
 for k,w in local.items():
  word(w,Z,L,k);assert len(w)==11
  assert all(w[x]!=w[y] for x,y in I.product(L[0],L[3]))
 W2={}
 for k,w in W.items():
  for t in range(4):
   l=(k>>ix&1)|(t<<1)|((k>>is_&1)<<3)
   if l not in local:continue
   u=local[l];rename={u[a]:w[d] for a,d in M.items() if d<24}
   assert len(set(rename.values()))==len(rename)
   free=iter(c for c in range(9) if c not in rename.values())
   for c in range(9):
    if c not in rename:rename[c]=next(free)
   z=w+[-1]*7
   for a,d in M.items():z[d]=rename[u[a]]
   assert z[:24]==w;word(z,H,C,k|(t<<6));W2[k|(t<<6)]=z
 assert len(W2)==166
 print('SIGNED 31/166; two opposite-isolate interfaces; 166 exact modes',flush=True)
 import networkx as nx
 U=F[0]|F[1];N=K(range(24))-U;choices=[]
 for p in F:
  def planar(z):
   G=nx.Graph();G.add_nodes_from(range(24));G.add_edges_from(p|set(z));return nx.check_planarity(G)[0]
  c=[x for x in sorted(N) if planar([x])];assert len(c)==18
  Q=[frozenset(z) for j in range(4) for z in I.combinations(c,j) if planar(z)]
  assert [sum(len(z)==j for z in Q) for j in range(4)]==[1,18,84,80];choices.append(Q)
 A={a|b for a,b in I.product(*choices) if not a&b};M=sorted((a for a in A if len(a)==6),key=lambda a:sorted(a));assert len(A)==23215 and len(M)==5062
 down={frozenset(c) for a in M for j in range(7) for c in I.combinations(sorted(a),j)};assert A==down
 Uextra=set.union(*(set(a) for a in M));index={x:0 for x in Uextra}
 for i,a in enumerate(M):
  for x in a:index[x]|=1<<i
 full=(1<<len(M))-1
 for K0,d in D['augmentation_words'].items():
  k=int(K0);assert set(map(int,d))==({63} if k==7 else set(W))
  for mask,words in d.items():
   covered=0
   for s in words:
    w=list(map(int,s));assert len(w)==24;word(w,U,R[0][2],int(mask),k)
    conflict=0
    for (u,v),bits in index.items():
     if w[u]==w[v]:conflict|=bits
    covered|=full^conflict
   assert covered==full
  print('AUGMENTATIONS',len(A),'maximal',len(M),'k',k,'modes',len(d),'words',sum(map(len,d.values())),flush=True)
 print('PASS: all certificates and fixed-ownership census')

if __name__=='__main__':
 raw=base64.b64decode(Path(__file__).with_name('certificate.xz.b64').read_text())
 assert hashlib.sha256(raw).hexdigest()=='cc675447da57e6796b7827e2bdfbdba589a7f7b4ce162fb530459d5f1957f27b'
 verify(json.loads(lzma.decompress(raw)))
