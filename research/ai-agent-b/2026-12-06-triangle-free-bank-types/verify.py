"""Check three literal bank-type certificates without a SAT solver."""
import gzip,itertools as I,json
from pathlib import Path

def edge(a,b):return (min(a,b),max(a,b))
def main():
 with gzip.open(Path(__file__).with_name('examples.json.gz'),'rt') as f:R=json.load(f)
 counts=[]
 for p in R:
  q=p['graph'];r=p['obstruction'];W=q['banks'];Q=set(map(tuple,q['quotient']));N=q['n']
  E=set(map(tuple,q['edges']));F=set(map(tuple,r['edges']));U=set(r['vertices'])
  V=[tuple(range(i,i+w)) for i,w in zip(I.accumulate([0]+W[:-1]),W)]
  E0=set().union(*(set(I.combinations(x,2)) for x in V),{edge(x,y) for i,j in Q for x,y in I.product(V[i],V[j])})
  assert E0==E and sum(W)==N and F<=E and {x for e in F for x in e}==U
  assert not any(set(I.combinations(T,2))<=F for T in I.combinations(sorted(U),3))
  assert len(F)-4*len(U)+8==r['margin']>0
  # Independently verify that the decoded split has only complete type joins.
  B=[]
  for b,(i,j),w in zip(V,r['types'],W,strict=True):
   assert min(i,j)>=0 and i+j in (0,w)
   B.extend((b[:i],b[i:i+j]))
   assert {edge(x,y) for x,y in I.product(b[:i],b[i:i+j])}<=F
  assert set().union(*map(set,B))==U and all(not set(I.combinations(P,2))&F for P in B)
  for x,y in I.combinations(B,2):
   J={edge(i,j) for i,j in I.product(x,y)}
   assert not (J&F) or J<=F
  P={tuple(z['bankpair']):z for z in p['palettes']}
  oldbank={v:i for i,U0 in enumerate(V) for v in U0}
  for x,y in F:
   i,j=oldbank[x],oldbank[y];r0=P[i,j];a,b=r0['edge'];col=r0['palette']
   assert oldbank[a]==i and oldbank[b]==j and len(col)==N and all(0<=c<9 for c in col)
   assert all(col[u]!=col[v] for u,v in E-{(a,b)})
   M=list(range(N))
   if i==j:
    for u,v in zip([a,b,*sorted(set(V[i])-{a,b})],[x,y,*sorted(set(V[i])-{x,y})]):M[u]=v
   else:
    for u,v in ((a,x),(b,y)):M[u],M[v]=M[v],M[u]
   assert {edge(M[u],M[v]) for u,v in E}==E
   assert edge(M[a],M[b])==(x,y)
   Z=[None]*N
   for u,v in enumerate(M):Z[v]=col[u]
   assert all(Z[u]!=Z[v] for u,v in E-{(x,y)})
  counts.append((N,len(U),len(F),r['margin']))
 assert sorted(counts)==[(31,20,77,5),(33,20,77,5),(42,37,153,13)]
 print(sorted(counts))
if __name__=='__main__':main()
