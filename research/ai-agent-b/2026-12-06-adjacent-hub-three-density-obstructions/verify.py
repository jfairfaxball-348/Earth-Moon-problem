"""Reconstruct three graphs, check their exact palettes and literal density cuts."""
import functools,gzip,itertools as I,json
from pathlib import Path

def edge(a,b):return min(a,b),max(a,b)
def cl(V):return set(I.combinations(V,2))
def path(a,w,P,k):
 if P is None:return set(range(max(0,a+w-k),min(a,w)+1))
 R={a};u=a
 for v in [*P,w]:
  R={y for y in range(max(0,a+v-k),min(a,v)+1)
       if any(y<=a-x and v-y<=k-a-u+x for x in R)}
  u=v
 return R

def feasible(h,g,W,P,k):
 c=(h,g,k-h-g);L=[]
 for w,(a,b) in zip(W,P):
  X=path(h,w,a,k);Y=path(g,w,b,k)
  V=[(x,y,w-x-y) for x in X for y in Y if 0<=w-x-y<=c[2]]
  if not V:return False
  L.append(V)
 n=len(W);lim=tuple(z*(n//2) for z in c) if n%2 else None
 def compatible(a,b):return all(x+y<=z for x,y,z in zip(a,b,c))
 for s in L[0]:
  @functools.lru_cache(maxsize=None)
  def search(i,p,t):
   if lim is not None and any(a>b for a,b in zip(t,lim)):return False
   if i==n:return compatible(p,s)
   return any(compatible(p,v) and search(i+1,v,tuple(a+b for a,b in zip(t,v)) if lim is not None else ()) for v in L[i])
  if search(1,s,s if lim is not None else ()):return True
 return False

def literal(q):
 h,g=q['hubs'];W=q['rim'];P=q['spokes'];n=len(W)
 B=[h,g,*W];Q={(0,1)}|{edge(i+2,(i+1)%n+2) for i in range(n)}
 for i,(x,y) in enumerate(P,2):
  for j,t in enumerate((x,y)):
   if t is None:continue
   a=j
   for v in t:
    Q.add(edge(a,len(B)));a=len(B);B.append(v)
   Q.add(edge(a,i))
 assert q['banks']==B and set(map(tuple,q['quotient']))==Q
 V=[range(s,s+w) for s,w in zip(I.accumulate([0]+B[:-1]),B)]
 E=set.union(*(cl(r) for r in V))|{edge(x,y) for i,j in Q for x,y in I.product(V[i],V[j])}
 assert E==set(map(tuple,q['edges']))
 return E

def main():
 with gzip.open(Path(__file__).with_name('evidence.json.gz'),'rt') as f:R=json.load(f)
 A=[]
 for d in R:
  q=d['graph'];E=literal(q);n=q['n'];h,g=q['hubs'];W=q['rim'];P=q['spokes'];C=q['proper10']
  assert len(C)==n and set(C)==set(range(10)) and all(C[a]!=C[b] for a,b in E)
  assert not feasible(h,g,W,P,9)
  assert feasible(h,0,W,[(p,None) for p,_ in P],9)
  assert feasible(g,0,W,[(p,None) for _,p in P],9)
  O=d['triangle_free'];F=set(map(tuple,O['edges']));U={v for e in F for v in e}
  assert F<=E and U==set(O['vertices']) and len(F)>4*len(U)-8
  assert not any(cl(z)<=F for z in I.combinations(sorted(U),3))
  B=[i for i,w in enumerate(q['banks']) for _ in range(w)]
  par=list(range(n))
  def find(i):
   while par[i]!=i:i=par[i]
   return i
  for v,w in sorted(F):
   if B[v]!=B[w]:continue
   x,y=find(v),find(w)
   assert x!=y # forest inside each bank
   par[x]=y
  A.append((n,len(E),len(U),len(F),4*len(U)-8))
 assert sorted(A)==[(31,160,28,105,104),(33,160,27,101,100),(42,217,31,117,116)]
 print(sorted(A))
if __name__=='__main__':main()
