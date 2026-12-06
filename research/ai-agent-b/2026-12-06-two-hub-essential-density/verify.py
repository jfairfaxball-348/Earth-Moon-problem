"""Every edge of the protected density obstruction is essential to non-nine-colourability."""
import gzip,itertools as I,json
from pathlib import Path

def edge(a,b):return min(a,b),max(a,b)
def check():
 with gzip.open(Path(__file__).with_name('evidence.json.gz'),'rt') as f:R=json.load(f)
 A=[]
 for r in R:
  q=r['graph'];n=q['n'];E=set(map(tuple,q['edges']));F=set(map(tuple,r['protected_obstruction']))
  U={u for e in F for u in e};assert F<=E and len(F)>4*len(U)-8
  assert not any(set(I.combinations(T,2))<=F for T in I.combinations(sorted(U),3))
  P=[tuple(range(i,i+w)) for i,w in zip(I.accumulate([0]+q['banks'][:-1]),q['banks'])]
  B={u:i for i,t in enumerate(P) for u in t};assert set(B)==set(range(n))
  X={tuple(s['bankpair']):(tuple(s['edge']),s['palette']) for s in r['palettes']}
  for x,y in sorted(F):
   i,j=B[x],B[y];(u,v),z=X[i,j];assert B[u]==i and B[v]==j
   assert (u,v) in E and len(z)==n and all(0<=c<9 for c in z)
   assert all(z[a]!=z[b] for a,b in E-{(u,v)})
   M=list(range(n))
   if i==j:
    for v0,w0 in zip([u,v,*sorted(set(P[i])-{u,v})],[x,y,*sorted(set(P[i])-{x,y})]):
     M[v0]=w0
   else:
    for v0,w0 in ((u,x),(v,y)):M[v0],M[w0]=M[w0],M[v0]
   assert set(M)==set(range(n)) and {edge(M[a],M[b]) for a,b in E}==E
   C=[None]*n
   for a,b in enumerate(M):C[b]=z[a]
   assert all(C[a]!=C[b] for a,b in E-{(x,y)})
  A.append((n,len(U),len(F),4*len(U)-8))
 assert sorted(A)==[(31,28,107,104),(33,27,101,100),(42,31,117,116)]
 print(sorted(A),sum(z[2] for z in A),'literal essential contacts')
if __name__=='__main__':check()
