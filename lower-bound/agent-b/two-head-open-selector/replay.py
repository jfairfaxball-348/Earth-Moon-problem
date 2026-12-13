"""Pure rotation replay of the two-head selector and all compatible routed returns."""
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
 D=json.loads(Path(__file__).with_name('graph.json').read_text())
 n=D['n'];p=D['root'];y=D['shared'];A=D['names'];E=set(map(tuple,D['edges']))
 M=[{int(k):v for k,v in q.items()}for q in D['maps']]
 assert n==23 and len(E)==115 and set(M[0].values())&set(M[1].values())=={y}
 assert all(len(m)==12 and m[11]==r and m[5]==y for m,r in zip(M,p))
 assert D['bridge']==list(e(*p))
 P={f for f in I.combinations(range(12),2)if f[1]>=5 or (f[0]-f[1])%5 in(1,4)}
 X=P-{e(11,a)for a in (0,1,5,6)}
 assert E=={e(M[j][a],M[j][b])for j in (0,1)for a,b in X}|{e(*p)}
 def edge(q):
  j,a=q;return e(p[j],M[j][a])
 assert A==[[j,a]for j in (0,1)for a in [0,1,6]]
 ports={edge(q)for q in A}
 verify(n,E,D)
 for (j,a),w in zip(A,D['word9']):
  assert len(w)==n and set(w)==set(range(9))
  assert all(w[u]!=w[v]for u,v in E)
  assert {e(u,v)for u,v in ports if w[u]==w[v]}=={edge((j,a))}
 assert len(D['word9'])==6
 w=D['word10'];assert set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in E|ports)
 assert sorted(q['ports'][0]for q in D['individual'])==A
 for q in D['individual']:verify(n,E|{edge(x)for x in q['ports']},q)
 expected={frozenset([(j,a),(j,6)])for j in (0,1)for a in (0,1)}
 expected|={frozenset([(0,a),(1,b)])for a,b in I.product((0,1),repeat=2)}
 assert {frozenset(tuple(v)for v in q['ports'])for q in D['double']}==expected
 for q in D['double']:verify(n,E|{edge(x)for x in q['ports']},q)
 print('23/115: six unique branches, six single returns, eight double returns')
if __name__=='__main__':main()
