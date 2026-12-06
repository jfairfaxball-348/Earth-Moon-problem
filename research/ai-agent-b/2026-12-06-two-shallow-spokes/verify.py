"""Regenerate the two-shallow-spoke C5 class and check every exclusion."""
import collections,functools,gzip,itertools as I,json
from pathlib import Path

def edge(u,v):return tuple(sorted((u,v)))
def cl(Q):return set(I.combinations(sorted(Q),2))

@functools.lru_cache(maxsize=None)
def allowed(b,w):
 A={}
 for d in (1,2):
  for p in I.product(range(1,8),repeat=d):
   s=(b,*p,w)
   if max(x+y for x,y in zip(s,s[1:]))>8:continue
   l,u=max(0,b+w-9),min(b,w)
   H=(max(l,b+w+p[0]-9),u) if d==1 else (l,min(u,9-sum(p)))
   assert H[0]<=H[1]
   if H!=(l,u):A[p]=H
 return A

def fits(h,W,P,H,J):
 a,b=J;k=9-h
 L=[(0,0)]*5;L[a],L[b]=H;D=set(range(5))
 # Inner and outer rim demands must each meet the weighted C5 criterion.
 for x,y in I.product(range(H[0][0],H[0][1]+1),range(H[1][0],H[1][1]+1)):
  p=[0]*5;p[a]=x;p[b]=y
  q=[w-u for w,u in zip(W,p)]
  if sum(p)>2*h or sum(q)>2*k:continue
  if any(p[i]+p[(i+1)%5]>h or q[i]+q[(i+1)%5]>k for i in D):continue
  return True
 return False

def literal(h,W,P):
 B=[h,*W];Q={edge(i,1+i%5) for i in range(1,6)};arms={}
 for i,p in enumerate(P,1):
  R=[0]
  for u in p:R.append(len(B));B.append(u)
  R.append(i);E={edge(x,y) for x,y in zip(R,R[1:])};Q|=E;arms[i]=R
 V=[range(j,j+w) for j,w in zip(I.accumulate([0]+B[:-1]),B)]
 E=set().union(*(cl(J) for J in V),{edge(x,y) for i,j in Q for x,y in I.product(V[i],V[j])})
 return B,Q,arms,E

def geom(h,W,P):
 B,Q,arms,E=literal(h,W,P);n=sum(B)
 if len(E)>6*n-12:return None
 for i in range(1,6):
  for d in range(1,5):
   R=[1+(i-1+j)%5 for j in range(d+1)]
   C=arms[i][:-1]+R+list(reversed(arms[R[-1]][1:-1]))
   if len(C)<4:continue
   A={edge(u,v) for u,v in zip(C,C[1:]+C[:1])}
   assert A<=Q and len(C)==len(A)==len(set(C))
   if sum(B[u]*B[v] for u,v in A)>4*sum(B[u] for u in C)-8:return None
 return n,E

def regenerate():
 U={}
 for a,b in ((0,1),(0,2)):
  D=set(range(5))-{a,b}
  for h in range(1,7):
   for W in I.product(range(1,8),repeat=5):
    R=list(zip(W,W[1:]+W[:1]))
    if any(x+y>8 for x,y in R):continue
    if any(h+W[i]>8 for i in D):continue
    if any(h+W[i]+W[(i+1)%5]>8 for i in D if (i+1)%5 in D):continue
    if sum(x*y for x,y in R)>4*sum(W)-8:continue
    A,B=allowed(h,W[a]),allowed(h,W[b])
    profiles={(p,q):fits(h,W,None,(p,q),(a,b)) for p,q in I.product(set(A.values()),set(B.values()))}
    for (p,H),(q,K) in I.product(A.items(),B.items()):
     if profiles[H,K]:continue
     P=[()]*5;P[a]=p;P[b]=q;P=tuple(P)
     geom0=geom(h,W,P)
     if geom0 is not None:U[h,W,P]=geom0
 return U

def verify():
 p=Path(__file__).with_name('deck.json.gz')
 with gzip.open(p,'rt') as f:R=json.load(f)
 expected=regenerate();assert len(expected)==581==len(R)
 previous={};counts=collections.Counter()
 for r in R:
  h,W,P=r['key'];W=tuple(W);P=tuple(map(tuple,P));n,E=expected.pop((h,W,P));state=r['state']
  pal=r['palette'];assert state in ('K9-linking','isomorphic','triangle-free-excess')
  assert len(pal)==n and set(pal)==set(range(10)) and all(pal[x]!=pal[y] for x,y in E)
  if state=='K9-linking':
   k=r['certificate'];a=k['a'];Y=set(k['Y']);C={int(x):set(z) for x,z in k['merged_cliques'].items()}
   assert a not in Y and len(Y)==8 and cl(Y)<=E
   assert C and set(C)=={x for x in Y if edge(a,x) not in E}
   for x,Z in C.items():
    assert len(Z)==8 and not Z&(Y|{a}) and cl(Z)<=E
    assert all(edge(a,v) in E or edge(x,v) in E for v in Z)
  elif state=='triangle-free-excess':
   F=set(map(tuple,r['certificate']['edges']));V={x for e in F for x in e}
   assert F<=E and len(F)>4*len(V)-8 and not any(cl(T)<=F for T in I.combinations(V,3))
  else:
   M={int(j):i for j,i in r['mapping'].items()};n0,F=previous[r['representative']]
   assert n0==n and set(M)==set(M.values())==set(range(n))
   assert {edge(M[x],M[y]) for x,y in E}==F
  previous[r['name']]=(n,E);counts[state]+=1
 assert not expected and counts=={'K9-linking':297,'isomorphic':279,'triangle-free-excess':5}
 print('581 literal graphs, no unresolved:',dict(counts))
if __name__=='__main__':verify()
