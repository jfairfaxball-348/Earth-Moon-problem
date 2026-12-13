"""Exact colour and hereditary Euler replay for the mixed two-apex candidate."""
from itertools import combinations
from pathlib import Path
from collections import deque
import json
P=Path(__file__).resolve().parent
def e(a,b):return tuple(sorted((a,b)))
def K(X):return set(combinations(sorted(X),2))
def clique(E,V,k):
 if not k:return True
 for u in sorted(V):
  U={v for v in V if v>u and e(u,v)in E}
  if len(U)>=k-1 and clique(E,U,k-1):return True
 return False
def max_excess(n,E):
 # Maximum e(S)-4|S| for each possible forced member of S, as closure.
 S=n+len(E);T=S+1;J=4*n+len(E)+1;A=list(sorted(E))
 base=[(u,T,4)for u in range(n)]
 for i,(u,v)in enumerate(A):base += [(S,n+i,1),(n+i,u,J),(n+i,v,J)]
 def flow(forced):
  N=T+1;B=[[]for _ in range(N)]
  for u,v,c in base+[(S,forced,J)]:
   B[u].append([v,c,len(B[v])]);B[v].append([u,0,len(B[u])-1])
  val=0
  while True:
   l=[-1]*N;l[S]=0;Q=deque([S])
   while Q:
    u=Q.popleft()
    for v,c,_ in B[u]:
     if c and l[v]<0:l[v]=l[u]+1;Q.append(v)
   if l[T]<0:return val
   p=[0]*N
   def send(u,x):
    if u==T:return x
    while p[u]<len(B[u]):
     j=p[u];v,c,k=B[u][j]
     if c and l[v]==l[u]+1:
      z=send(v,min(x,c))
      if z:B[u][j][1]-=z;B[v][k][1]+=z;return z
     p[u]+=1
    return 0
   while True:
    z=send(S,J)
    if not z:break
    val+=z
 return max(len(E)-flow(a)for a in range(n))
def check(d):
 H=d['old'];n=H['n'];A={tuple(e)for e in H['edges']};W={tuple(e)for e in d['edges']};S=H['source'];U=K(range(8))-{(0,1),(2,3)}
 assert n==34 and len(A)==134 and len(W)==203 and d['n']==36
 for ((a,b),D)in zip(((0,1),(2,3)),S['wings']):
  assert D['kind']=='W13'and D['join']==[0,1,7]
  L=D['labels'];assert len(L)==13 and len(set(L))==13
  T=(K(range(7))|K({0,*range(7,13)}))-{(0,1),(0,7)}
  T.add((1,7));assert T=={tuple(e)for e in D['wing_edges']}
  U|={e(L[u],L[v])for u,v in T}|{e(a if i in D['mount_to_first']else b,L[i])for i in range(13)}
 assert U==A and W==A|{e(v,a)for a in (34,35)for v in range(34)}|{(34,35)}
 old=H['word8'];assert set(old)==set(range(8))and len(old)==n and all(old[a]!=old[b]for a,b in A)
 t=d['word10'];assert set(t)==set(range(10))and len(t)==36 and all(t[a]!=t[b]for a,b in W)
 assert not clique(A,set(range(n)),7)
 assert all(e(a,b)not in A for a,b in combinations((0,1,21,22),2))
 assert max_excess(n,A)==-2
 print('Exact ten, old clique≤6, alpha≥4, all hereditary Euler tests pass',d['n'],len(W))
if __name__=='__main__':check(json.loads((P/'target.json').read_text()))
