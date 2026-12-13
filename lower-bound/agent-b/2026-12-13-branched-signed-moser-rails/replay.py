"""Verify actual branch rails and their exact contracted-slot language."""
import base64,gzip,json
from pathlib import Path
from itertools import combinations,product
from rotcheck import planar_rotation,e
D=json.loads(gzip.decompress(base64.b64decode((Path(__file__).parent/'tree.b64').read_bytes())))
def K(U):return {e(x,y)for x,y in combinations(U,2)}
def join(A,B):return {e(x,y)for x,y in product(A,B)}
def pages(d):
 P=[set(map(tuple,q))for q in d['pages']]
 assert len(P)==2 and not P[0]&P[1]
 for R,Q in zip(d['rot'],P):planar_rotation(d['n'],Q,R)
 return P
def word(w,n,F,L,x):
 assert len(w)==n and all(0<=k<9 for k in w) and all(w[u]!=w[v]for u,v in F)
 assert ''.join(str(int(w[u]==w[v]))for u,v in L)==x
M={(0,1),(0,2),(1,2),(1,3),(2,3),(0,4),(0,5),(4,5),(4,6),(5,6),(3,6)}
assert not any(all(w[u]!=w[v]for u,v in M)for w in product(range(3),repeat=7))
F0=K(range(6))|join(range(6),range(6,13))|{e(x+6,y+6)for x,y in M}
def image(F,f):return {e(f[x],f[y])for x,y in F}
Q=[]
for d in D['tiles']:
 n=d['n'];P=pages(d);E=set.union(*P);L=list(map(tuple,d['flags']));a,b=d['slot']
 assert set(d['words'])=={''.join(map(str,x))for x in product((0,1),repeat=3)}-{d['frozen']+'0'}
 for k,w in d['words'].items():word(w,n,E,L+[(a,b)],k)
 if d['frozen']=='00':
  assert n==13 and E|set(L+[(a,b)])==F0
 else:
  assert n==14 and d['frozen']=='11'
  f={k:k for k in range(n)}
  for x,y in L:f[y]=x
  E0=image(E,f);V=set(f.values());H={u for u in V if sum(u in g for g in E0)==len(V)-1}
  assert len(V)==12 and len(H)==5 and {a,b}.isdisjoint(H)
  X=H|{a,b};Y=V-X
  assert len(Y)==5 and E0&K(X)==K(X)-{e(a,b)} and join(X,Y)<=E0
  assert len(E0&K(Y))==5 and all(sum(u in g for g in E0&K(Y))==2 for u in Y)
 Q.append(P)
for c in D['charts']:
 n=c['n'];P=pages(c);F=set.union(*P);B=list(map(tuple,c['bridges']));T=list(map(tuple,c['tree']))
 m=len(T);assert len(c['boards'])==len(c['maps'])==m
 roots={u for e in T for u in e};assert len(roots)==m+1
 # Explicit tree check and global source disjointness.
 s={u:u for u in roots}
 for u,v in T:
  x,y=s[u],s[v];assert x!=y;s={u:x if z==y else z for u,z in s.items()}
 assert len(set(s.values()))==1
 R=[set(B),set()];L=[];old=set(roots)
 for i,(a,b),J in zip(c['boards'],T,c['maps']):
  d=D['tiles'][i];u,v=d['slot'];assert J[u]==a and J[v]==b
  assert len(set(J))==len(J)==d['n'] and set(J)&old=={a,b}
  old.update(J)
  for p in (0,1):R[p]|=image(Q[i][p^d['active_page']],J)
  L.extend(e(J[u],J[v])for u,v in d['flags'])
 assert R==P and sorted(old)==list(range(n)) and L==list(map(tuple,c['ports']))
 W=set()
 for b in product(('00','01','10','11'),repeat=m):
  J={u:u for u in roots}
  for i,(u,v),x in zip(c['boards'],T,b):
   if x==D['tiles'][i]['frozen']:
    a,z=J[u],J[v];J={u:a if y==z else y for u,y in J.items()}
  if all(J[u]!=J[v]for u,v in B):W.add(''.join(b))
 # If a bridge closes a path of forced equalities, it conflicts.
 # Otherwise the explicit full-word certificates check every state.
 assert W==set(c['words'])
 for x,w in c['words'].items():word(w,n,F,L,x)
 print(c['name'],n,len(F),[len(p)for p in P],len(W),'exact states')
assert len(D['charts'])==3
