"""Standalone replay of mixed rank-six donor boards, a name-phase target and its partial native frame."""
import json,itertools as I,sys

def e(a,b):return tuple(sorted((a,b)))
def K(V):return set(I.combinations(sorted(V),2))
def join(A,B):return {e(a,b)for a,b in I.product(A,B)}
def edges(d):
 E=set(map(tuple,d['edges']));n=d['n']
 assert len(E)==len(d['edges'])and all(0<=a<b<n for a,b in E)
 return E
def geom(d):
 E=edges(d);n=d['n'];P=[set(map(tuple,p))for p in d['pages']]
 assert len(P)==2 and P[0]|P[1]==E and not(P[0]&P[1])
 assert len(d['rot'])==2
 for F,R in zip(P,d['rot']):
  assert len(R)==n and all(len(a)==len(set(a))for a in R)
  A={(a,b)for v,w in F for a,b in [(v,w),(w,v)]}
  assert A=={(u,v)for u,row in enumerate(R)for v in row}
  V=set(range(n))
  while V:
   u=V.pop();W=[u]
   for v in W:
    for a in R[v]:
     if a in V:V.remove(a);W.append(a)
   Q={a for a in A if a[0]in W};m=len(Q)//2;f=0
   while Q:
    s=z=next(iter(Q));f+=1
    while z in Q:
     Q.remove(z);x,y=z;z=y,R[y][R[y].index(x)-1]
    assert z==s
   if m:assert len(W)-m+f==2
 return E,P
def proper(E,n,w,k):
 assert len(w)==n and set(w)==set(range(k))and all(w[a]!=w[b]for a,b in E)
def colourable(Z,E,k):
 A={u:{v for v in Z if v!=u and e(u,v)in E}for u in Z};W={}
 def walk(t):
  if len(W)==len(Z):return True
  F={u:{W[v]for v in A[u]if v in W}for u in Z if u not in W}
  u=max(F,key=lambda u:(len(F[u]),len(A[u]),-u))
  for c in range(min(t+1,k)):
   if c not in F[u]:
    W[u]=c
    if walk(max(c+1,t)):return True
    W.pop(u)
  return False
 return walk(0)

def facial_lengths(R):
 Q={(u,v)for u,A in enumerate(R)for v in A};F=[]
 S={0};L=[0]
 for u in L:
  for v in R[u]:
   if v not in S:S.add(v);L.append(v)
 assert len(S)==len(R)
 while Q:
  s=x=next(iter(Q));k=0
  while x in Q:
   Q.remove(x);u,v=x;x=v,R[v][R[v].index(u)-1];k+=1
  assert x==s
  if k!=3:F.append(k)
 return sorted(F)

def effects(d,a):
 E,_=geom(d);O,P=geom(a);n=a['n'];X=list(range(n,d['n']))
 assert n==23 and len(X)==5 and (len(O),len(E))==(118,153)
 assert O=={f for f in E if f[1]<n}
 proper(E,d['n'],d['word9'],9);w=d['old_word'];proper(O,n,w,9)
 assert not colourable(range(n),O,8)
 assert K(X)<=E
 S={1,6,10};T=[(3,13),(3,11),(3,11),(5,13),(21,13)]
 assert K(S)<=O
 for x,t in zip(X,T):
  N={u for u in range(n)if e(u,x)in E}
  assert N==S|set(t) and {w[u]for u in N}==set(range(5))
 J={3:3,5:3,21:3,11:11,13:11}
 Y={e(J.get(u,u),J.get(v,v))for u,v in E}
 assert all(u!=v for u,v in Y)
 assert K(sorted(S|{3,11}|set(X)))<=Y
 print('strict five-reader cut, whole graph exactly nine',n,len(O),len(E))
 print('literal equality contraction contains K10')

if __name__=='__main__':
 from pathlib import Path
 from math import comb
 A,D,M=json.loads(Path(__file__).with_name('graph.json').read_text())
 effects(D,A)
 n=A['n'];O=set(map(tuple,A['edges']))
 R=[[[v for v in L if v<n]for L in P[:n]]for P in D['rot']]
 pages=[sorted({e(u,v)for u,L in enumerate(P)for v in L})for P in R]
 geom(dict(n=n,edges=sorted(O),pages=pages,rot=R))
 F=[list(map(facial_lengths,R0))for R0 in (A['rot'],R)]
 assert F==[[[4,4,6],[4,4,4]],[[7],[4,4,4,4]]]
 costs=lambda q:[2*comb(q,2)-comb(r,2)+(4-q)*(2*q-r)for r in range(q)]
 assert costs(5)==[10,11,11,10,8] and costs(6)==[6,8,9,9,8,6]
 assert 6*n-12-len(O)==8
 assert 2*comb(4,2)<14 and comb(3,2)+9<14
 print('old mounts',F,'K5 costs',costs(5),'K6 costs',costs(6))
 geom(M);assert M['edges']==A['edges'];proper(set(map(tuple,M['edges'])),M['n'],M['word9'],9); H=list(map(facial_lengths,M['rot']));assert all(len(x)==2 for x in H);print('2+2 remount',H)
