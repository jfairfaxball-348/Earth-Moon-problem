"""Pure rotation replay of the root-isolated five- and six-way selectors."""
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
def main():
 L=json.loads(Path(__file__).with_name('graph.json').read_text())
 assert sorted(len(d['names'])for d in L)==[5,6]
 for d in L:
  n=d['n'];p=d['root'];A=d['names'];V=range(n)
  assert n==12 and p==11
  parent={f for f in I.combinations(V,2)if f[1]>=5 or (f[0]-f[1])%5 in (1,4)}
  E=set(map(tuple,d['edges']));assert len(E)==61-len(A) and E==parent-{e(p,a)for a in A}
  verify(n,E,d)
  assert not any(p in f for f in d['pages'][d['quiet_sheet']])
  assert len(d['word9'])==len(A)
  for a,w in zip(A,d['word9']):
   assert len(w)==12 and set(w)==set(range(9))and w[p]==w[a]
   assert all(w[u]!=w[v]for u,v in E)
  q=d['restoration'];verify(n,E|{e(p,a)for a in q['names']},q)
  assert len(q['names'])==len(A)-2
  for N in I.combinations(A,len(A)-1):
   F=E|{e(p,a)for a in N}
   assert len(F)==60 and any(sum(b in f for f in F)==11 for b in V)
  print(n,len(E),'root isolated; names',A,'; demonstrated',len(q['names']),'return split')
if __name__=='__main__':main()
