"""Independent standard-library replay: planar rotations and exact colour language."""
from itertools import product
from pathlib import Path
import json
P=Path(__file__).resolve().parent
def e(u,v):return tuple(sorted((u,v)))
def planar_rotation(n,Q,R):
 assert len(R)==n and all(len(x)==len(set(x))for x in R)
 assert {e(u,v)for u,A in enumerate(R)for v in A}==Q
 for u,v in Q:assert v in R[u] and u in R[v]
 todo=set(range(n))
 while todo:
  s=min(todo);T={s};L=[s]
  while L:
   v=L.pop()
   for w in set(R[v])-T:T.add(w);L.append(w)
  todo-=T
  W={(u,v)for u in T for v in R[u]};m=len(W)//2;f=0
  if not W:assert len(T)==1;continue
  while W:
   start=min(W);u,v=start;f+=1
   while (u,v)in W:
    W.remove((u,v));u,v=v,R[v][(R[v].index(u)-1)%len(R[v])]
   assert (u,v)==start
  assert len(T)-m+f==2
def quotient(n,E,pins):
 a=list(range(n))
 def find(u):
  while a[u]!=u:u=a[u]
  return u
 for (u,v),bit in pins:
  if bit:a[find(u)]=find(v)
 B={find(u)for u in range(n)};J={u:i for i,u in enumerate(sorted(B))}
 F=set()
 for u,v in E|{p for p,b in pins if not b}:
  u,v=find(u),find(v)
  if u==v:return None
  F.add(e(J[u],J[v]))
 return len(B),F
def coloured(n,E,k):
 A=[set()for _ in range(n)]
 for u,v in E:A[u].add(v);A[v].add(u)
 avail=[0]*n;un=set(range(n))
 def search(j):
  if not un:return True
  b=max(un,key=lambda u:(avail[u].bit_count(),len(A[u]&un),len(A[u]),-u))
  colours=((1<<min(k,j+1))-1)&~avail[b]
  if not colours:return False
  un.remove(b)
  while colours:
   r=colours&-colours;colours-=r;T=[]
   for v in A[b]&un:
    if not avail[v]&r:avail[v]|=r;T.append(v)
   if search(max(j,r.bit_length())):return True
   for v in T:avail[v]^=r
  un.add(b);return False
 return search(0)
def verify(d):
 n=d['n'];Q=[{tuple(f)for f in q}for q in d['pages']];E=set.union(*Q);assert not Q[0]&Q[1]
 for q,r in zip(Q,d['rot']):planar_rotation(n,q,r)
 I,J=map(tuple,(d['inlet'],d['outlet']));assert len(set(I+J))==4
 assert all(any(all(u not in e for e in q)for u in I)for q in Q)
 if d.get('third_mount'):
  p=d['third_mount'][0];assert p in J
  for h,q in enumerate(Q):
   a=next(u for u in I if any(u in f for f in q))
   planar_rotation(n,q|{e(a,p)},d['port_rot'][h])
 w8=d['ordinary_word8'];assert len(w8)==n and set(w8)==set(range(8)) and all(w8[u]!=w8[v]for u,v in E)
 modes=d['modes'];assert set(modes)=={'00','01','10'}
 for flag,w in modes.items():
  assert len(w)==n and all(0<=u<9 for u in w)
  assert all(w[u]!=w[v]for u,v in E)
  assert ''.join(str(int(w[u]==w[v]))for u,v in (I,J))==flag
 # The actual K5-join-pentagon body needs eight distinct hues.
 U=set(range(4,9));V=set(range(9,14))
 C={e(i,j)for i in U for j in V}|{e(i,j)for i in U for j in U if i<j}|{e(i,9+(i-9+1)%5)for i in V}
 assert C<=E and all(any(e(u,t)in E for t in J)for u in U|V)
 assert all(any(e(u,t)in E for t in I)for u in U|V|set(J))
 Z=quotient(n,E,((I,1),(J,1)))
 assert Z is None or not coloured(*Z,9)
 print('Native quiet inlet NAND',n,len(E),'allowed modes',','.join(sorted(modes)))
def verify_fork(d):
 n=d['n'];Q=[{tuple(f)for f in q}for q in d['pages']];E=set.union(*Q);assert not Q[0]&Q[1]
 for q,r in zip(Q,d['rot']):planar_rotation(n,q,r)
 I=tuple(d['inlet']);V=tuple(tuple(x)for x in d['gaps'])
 U=set(range(n))-set(I);assert len(U)==9
 assert all(any(all(u not in e for e in q)for u in I)for q in Q)
 assert all(sum(e(u,t)in E for t in I)==1 for u in U)
 assert len(set().union(*V))==4
 assert {e(u,v)for u in U for v in U if u<v}-set(V)=={e for e in E if set(e)<=U}
 modes=[]
 for w in d['single_flag_words']:
  assert len(w)==n and max(w)<9 and w[I[0]]==w[I[1]] and all(w[u]!=w[v]for u,v in E)
  modes.append(tuple(int(w[u]==w[v])for u,v in V))
 assert set(modes)=={(1,0),(0,1)}
 print('Native quiet OR fork',n,len(E),'two explicit single-output words',V)
if __name__=='__main__':
 for d in json.loads((P/'charts.json').read_text()):verify(d)
 for d in json.loads((P/'forks.json').read_text()):verify_fork(d)
