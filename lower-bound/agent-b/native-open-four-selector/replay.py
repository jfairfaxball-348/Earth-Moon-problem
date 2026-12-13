"""Pure rotation replay of the four distinct safe restorations."""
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
 d=json.loads(Path(__file__).with_name('graph.json').read_text())
 n=d['n'];p=d['root'];A=d['names'];V=range(n)
 assert n==12 and p==11 and A==[0,1,5,6]
 parent={f for f in I.combinations(V,2)if f[1]>=5 or (f[0]-f[1])%5 in (1,4)}
 E=set(map(tuple,d['edges']));assert E==parent-{e(p,a)for a in A}
 verify(n,E,d)
 assert all(f in E for f in I.combinations(A,2))
 for a,w in zip(A,d['word9']):
  assert len(w)==12 and set(w)==set(range(9))and w[p]==w[a]
  assert all(w[u]!=w[v]for u,v in E)
 assert sorted(x['name']for x in d['restored'])==A
 for x in d['restored']:verify(n,E|{e(p,x['name'])},x)
 # The four actual drawings above prove no comparison is protected.
 # Every pair of additions instead gives a 59-edge graph whose
 # complement contains the same old 5-cycle, absent from Paper 124's list.
 for a,b in I.combinations(A,2):
  F=E|{e(p,a),e(p,b)}
  assert len(F)==59 and all(e(u,(u+2)%5)not in F for u in range(5))
 print('12/57, exactly one of four named colours, four individually drawn restorations')
if __name__=='__main__':main()
