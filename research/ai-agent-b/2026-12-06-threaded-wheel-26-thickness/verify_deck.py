"""Standard-library replay of the literal short-arm C5 graph census."""
import collections,gzip,itertools as I,json
from pathlib import Path

def edge(x,y):return tuple(sorted((x,y)))
def clique(V):return set(I.combinations(sorted(V),2))

def rebuild():
 S=collections.Counter();G=[]
 for h in range(1,7):
  for W in I.product(range(1,8),repeat=5):
   a,b,c,d,e=W
   if (b,c,d,e)>(e,d,c,b):continue
   cyc=tuple(zip(W,W[1:]+W[:1]))
   if max(x+y for x,y in cyc)>8 or h+max(b+c,c+d,d+e)>8:continue
   if sum(x*y for x,y in cyc)>4*sum(W)-8:continue
   need=max(0,a+b+h-9,a+e+h-9,sum(W)-2*(9-h))
   for u in range(1,9-h):
    for v in range(1,min(8-u,8-a)+1):
     if min(h,a,9-u-v)>=need:continue
     S['non9_patterns']+=1
     Z=(h,*W,u,v)
     Q={(i,1+i%5) for i in range(1,6)}|{(0,6),(6,7),(7,1)}|{(0,i) for i in range(2,6)}
     Q={edge(*x) for x in Q}
     N=sum(Z);P=[tuple(range(i,i+s)) for i,s in zip(I.accumulate((0,)+Z[:-1]),Z)]
     E=set.union(*(clique(row) for row in P))|{edge(x,y) for i,j in Q for x,y in I.product(P[i],P[j])}
     if len(E)>6*N-12:S['Euler']+=1;continue
     def cuts():
      for i in range(1,6):
       for s in range(1,5):
        H=tuple(1+(i-1+t)%5 for t in range(s+1))
        C=(0,6,7) if H[0]==1 else (0,)
        C+=H+((7,6) if H[-1]==1 else ())
        if len(C)<4:continue
        L={edge(x,y) for x,y in zip(C,C[1:]+C[:1])}
        assert L<=Q and len(L)==len(C)==len(set(C))
        if sum(Z[x]*Z[y] for x,y in L)>4*sum(Z[x] for x in C)-8:return True
      return False
     if cuts():S['cycle_density']+=1;continue
     G.append((N,E));S['exact10_abstract']+=1
 return S,G

def link(E,k):
 a=k['a'];Y=set(k['Y']);D={int(u):set(V) for u,V in k['merged_cliques'].items()}
 assert len(Y)==8 and a not in Y and clique(Y)<=E
 assert set(D)=={x for x in Y if edge(a,x) not in E} and D
 for x,V in D.items():
  assert len(V)==8 and not V&(Y|{a}) and clique(V)<=E
  assert all(edge(x,z) in E or edge(a,z) in E for z in V)

def check():
 d=Path(__file__).resolve().parent
 W=json.loads((d/'graph.json').read_text());WE=set(map(tuple,W['edges']))
 with gzip.open(d/'deck.json.gz','rt') as f:R=json.load(f)
 S,G=rebuild();assert S==R['source_counts'] and len(G)==61
 C=collections.Counter()
 for j,((n,E),r) in enumerate(zip(G,R['rows'],strict=True)):
  assert r['name']==f'abstract-{j:03}.json' and r['n']==n and r['m']==len(E)
  U=R['palettes'][r['name']]
  assert len(U)==n and set(U)==set(range(10)) and all(U[x]!=U[y] for x,y in E)
  state=r['state'];C[state]+=1
  if state=='K9-linking':link(E,r['certificate'])
  elif state=='triangle-free-excess':
   F=set(map(tuple,r['certificate']['edges']));V={v for e in F for v in e}
   assert F<=E and len(F)>4*len(V)-8 and not any(clique(t)<=F for t in I.combinations(V,3))
  else:
   assert state=='order26-native-closed'
   M={int(x):v for x,v in r['mapping'].items()}
   assert set(M)==set(range(n)) and set(M.values())==set(range(n))
   assert {edge(M[x],M[y]) for x,y in E}==WE
 assert C==R['counts']==dict([('K9-linking',59),('triangle-free-excess',1),('order26-native-closed',1)])
 print(dict(S));print(dict(C));print('Order-26 isomorphism checked; run replay_drat.py separately.')
if __name__=='__main__':check()
