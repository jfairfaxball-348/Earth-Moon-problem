"""Pure rotation replay of native multihead chains."""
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
import gzip,base64
def check(d):
 t=d['t'];n=d['n'];J=[{int(k):v for k,v in m.items()}for m in d['maps']]
 V=list(range(n));E=set(map(tuple,d['edges']))
 P={f for f in I.combinations(range(12),2)if f[1]>=5 or (f[0]-f[1])%5 in(1,4)}
 N=[0,1,5,6];O=P-{e(11,u)for u in N}
 assert n==11*t+1 and len(E)==58*t-1
 assert set.union(*(set(m.values())for m in J))==set(V)
 for i,j in I.combinations(range(t),2):
  assert set(J[i].values())&set(J[j].values())==({J[i][5]}if j==i+1 else set())
  if j==i+1:assert J[i][5]==J[j][6]
 for m in J:assert len(set(m.values()))==12
 bridge={e(J[i][11],J[i+1][11])for i in range(t-1)}
 assert E=={e(m[u],m[v])for m in J for u,v in O}|bridge
 verify(n,E,d)
 arms=[(j,a)for j in range(t)for a in N if (j==0 or a!=6)and (j==t-1 or a!=5)]
 assert d['arms']==[list(x)for x in arms] and len(arms)==2*t+2
 M={e(J[j][11],J[j][a])for j,a in arms}
 assert len(d['word9'])==len(arms)
 for (j,c),w in zip(arms,d['word9']):
  assert len(w)==n and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in E)
  assert {f for f in M if w[f[0]]==w[f[1]]}=={e(J[j][11],J[j][c])}
 w=d['word10'];assert len(w)==n and set(w)==set(range(10)) and all(w[a]!=w[b]for a,b in E|M)
 assert sorted(tuple(q['arm'])for q in d['individual'])==arms
 for q in d['individual']:
  j,a=q['arm'];verify(n,E|{e(J[j][11],J[j][a])},q)
 print(n,len(E),len(arms),'one-hot modes and individual 2-layer restorations')
def main():
 x=json.loads(Path(__file__).with_name('graph.json').read_text());assert x['format']=='gzip+base64'
 D=json.loads(gzip.decompress(base64.b64decode(x['payload'])))
 for d in D:check(d)
if __name__=='__main__':main()
