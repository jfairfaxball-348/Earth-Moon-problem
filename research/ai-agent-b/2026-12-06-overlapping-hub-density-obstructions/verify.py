"""Independent literal and four-region palette check for the four minimized templates."""
import functools,gzip,itertools as I,json
from pathlib import Path
def edge(u,v):return min(u,v),max(u,v)
def path(h,w,P,k):
 if P is None:return set(range(max(0,h+w-k),min(h,w)+1))
 Q={h};a=h
 for b in [*P,w]:
  Q={y for y in range(max(0,h+b-k),min(h,b)+1) if any(y<=h-x and b-y<=k-h-a+x for x in Q)}
  a=b
 return Q
def feasible(h,g,W,P,S,k):
 J=[(path(h,w,p,k),path(g,w,z,k)) for w,(p,z) in zip(W,P)]
 n=len(W)
 for t in path(h,g,S,k):
  c=(t,h-t,g-t,k-h-g+t)
  R=[tuple(x for x in I.product(*(range(b+1) for b in c)) if sum(x)==w and x[0]+x[1] in A and x[0]+x[2] in B) for w,(A,B) in zip(W,J)]
  if not all(R):continue
  lim=tuple(z*(n//2) for z in c) if n%2 else None
  def ok(u,v):return all(x+y<=z for x,y,z in zip(u,v,c))
  for f in R[0]:
   @functools.lru_cache(None)
   def search(i,u,s):
    if lim is not None and any(x>y for x,y in zip(s,lim)):return False
    if i==n:return ok(u,f)
    return any(ok(u,v) and search(i+1,v,tuple(x+y for x,y in zip(s,v)) if lim is not None else ()) for v in R[i])
   if search(1,f,f if lim is not None else ()):return True
 return False
def literal(q):
 h,g=q['hubs'];W=q['rim'];P=q['spokes'];S=q['shaft'];n=len(W)
 V=[h,g,*W];Q={edge(i+2,2+(i+1)%n) for i in range(n)}
 def route(a,b,J):
  if J is None:return
  for v in J:
   Q.add(edge(a,len(V)));a=len(V);V.append(v)
  Q.add(edge(a,b))
 route(0,1,S)
 for i,(a,b) in enumerate(P,2):route(0,i,a);route(1,i,b)
 A=[tuple(range(x,x+y)) for x,y in zip(I.accumulate([0]+V[:-1]),V)]
 E=set().union(*(set(I.combinations(U,2)) for U in A),{edge(u,v) for i,j in Q for u,v in I.product(A[i],A[j])})
 assert q['banks']==V and set(map(tuple,q['quotient']))==Q and set(map(tuple,q['edges']))==E
 return E
def run():
 with gzip.open(Path(__file__).with_name('evidence.json.gz'),'rt') as f:D=json.load(f)
 R=[]
 for row in D:
  q=row['graph'];E=literal(q);n=q['n'];h,g=q['hubs'];W=q['rim'];P=q['spokes'];S=q['shaft'];C=q['proper10']
  assert len(C)==n and set(C)==set(range(10)) and all(C[u]!=C[v] for u,v in E)
  assert not feasible(h,g,W,P,S,9)
  assert feasible(h,0,W,[(p,None) for p,_ in P],None,9)
  assert feasible(g,0,W,[(p,None) for _,p in P],None,9)
  F=set(map(tuple,row['obstruction']['edges']));U={u for e in F for u in e}
  assert F<=E and len(F)>4*len(U)-8
  assert not any(set(I.combinations(t,2))<=F for t in I.combinations(sorted(U),3))
  B=[i for i,w in enumerate(q['banks']) for _ in range(w)];p=list(range(n));forest=True
  def root(x):
   while p[x]!=x:x=p[x]
   return x
  for u,v in F:
   if B[u]!=B[v]:continue
   a,b=root(u),root(v)
   if a==b:forest=False
   else:p[a]=b
  R.append((n,len(E),len(U),len(F),4*len(U)-8,forest))
 assert sorted(R)==[(28,150,20,73,72,True),(31,157,28,105,104,True),(37,205,37,141,140,True),(42,220,35,134,132,False)]
 print(sorted(R))
if __name__=='__main__':run()
