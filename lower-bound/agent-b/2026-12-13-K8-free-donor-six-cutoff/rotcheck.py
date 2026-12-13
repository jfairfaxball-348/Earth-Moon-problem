"""Verify spherical rotation systems, component by component."""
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
