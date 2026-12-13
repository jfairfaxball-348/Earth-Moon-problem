"""Pure rotation replay of a nonliteral palette capacity cap."""
from pathlib import Path
import itertools as I,json
def e(a,b):return tuple(sorted((a,b)))
def sphere(n,E,R):
 M=[set()for _ in range(n)]
 for a,b in E:M[a].add(b);M[b].add(a)
 assert len(R)==n and all(len(r)==len(set(r))and set(r)==M[u]for u,r in enumerate(R))
 U=set(range(n));D={(x,y)for a,b in E for x,y in [(a,b),(b,a)]}
 while U:
  u=min(U);W={u};Y=[u]
  for a in Y:
   for b in M[a]-W:W.add(b);Y.append(b)
  U-=W
  if len(W)==1:continue
  X={d for d in D if d[0] in W};m=len(X)//2;f=0
  while X:
   s=min(X);d=s;f+=1
   while d in X:
    X.remove(d);a,b=d;d=(b,R[b][(R[b].index(a)+1)%len(R[b])])
   assert d==s
  assert len(W)-m+f==2
def verify(n,expected,d):
 L=[set(map(tuple,p))for p in d['pages']]
 assert len(L)==2 and not L[0]&L[1] and L[0]|L[1]==expected
 for Q,R in zip(L,d['rot']):sphere(n,Q,R)
def join(A,B):return {e(a,b)for a in A for b in B}
def pairs(A):return set(I.combinations(sorted(A),2))
def main():
 for d in json.loads(Path(__file__).with_name('graph.json').read_text()):
  n=d['n'];E=set(map(tuple,d['edges']));verify(n,E,d)
  B=d['bank'];Z=d['z'];X=d['z_clique'];R=d['z_rim'];P=d['probes'];A,C=d['groups']
  assert len(B)==3 and len(X)==2 and len(R)==5 and len(P)==2
  assert len(set(B+X+R+P+A+C))==n and set(Z)==set(X+R)
  E0=pairs(B)|pairs(X)|{e(R[i],R[(i+1)%5])for i in range(5)}|join(X,R)|join(B,Z)|join(P,Z)|pairs(P)
  E0|=pairs(A)|pairs(C)|join(B,A)|join(B,C)
  assert E0==E
  assert not any(pairs(a)<=E for a in I.combinations(range(n),8))
  flags=[(p,a)for p,Q in zip(P,[A,C])for a in Q]
  for a,w in zip([None,*flags],[d['word8'],*d['word9']]):
   assert len(w)==n and all(w[u]!=w[v]for u,v in E)
   assert {x for x in flags if w[x[0]]==w[x[1]]}==({a}if a else set())
  print(n,len(E),'exact rank eight; ordinary-nine flags all-zero or one-hot',len(flags))
if __name__=='__main__':main()
