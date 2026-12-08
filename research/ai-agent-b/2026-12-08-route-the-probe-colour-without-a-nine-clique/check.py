"""Independent standard-library replay of labelled planar rotations and colour equalities."""
import itertools as it,json,sys
from pathlib import Path

def edge(u,v):return tuple(sorted((u,v)))
def edges(U):return {edge(*f)for f in U}
def K(V):return set(it.combinations(sorted(V),2))
def component(V,E,x):
 N={u:set()for u in V}
 for u,v in E:
  assert u in N and v in N
  N[u].add(v);N[v].add(u)
 S={x};Q=[x]
 while Q:
  for y in N[Q.pop()]-S:S.add(y);Q.append(y)
 return S

def rotation(n,E,R):
 assert len(R)==n
 D={(i,j)for i,W in enumerate(R)for j in W}
 assert len(D)==2*len(E) and edges(D)==E
 assert all(0<=i<n and 0<=j<n and i!=j and (j,i) in D for i,j in D)
 assert len(D)==sum(map(len,R))
 F=sum(not W for W in R)
 while D:
  u,v=start=min(D)
  while (u,v)in D:
   D.remove((u,v));C=R[v];u,v=v,C[(C.index(u)+1)%len(C)]
  assert (u,v)==start;F+=1
 U=set(range(n));c=0
 while U:
  U-=component(range(n),E,min(U));c+=1
 assert n-len(E)+F==2*c

def word(n,E,w,k=9):
 assert len(w)==n and all(w[u] in range(k)for u in range(n))
 assert all(w[u]!=w[v]for u,v in E)


def nine_clique(V,E):
 A={u:set()for u in V}
 for u,v in E:A[u].add(v);A[v].add(u)
 def r(P,Q):
  if len(P)==9:return P
  X=set(Q)
  for u in sorted(Q):
   if len(P)+len(X)<9:return
   X.remove(u);a=r(P+[u],X&A[u])
   if a:return a
 return r([],set(V))

def obligations(z):
 F=K(range(10))-{(0,2),(0,4),(1,3),(1,5)}
 G=[({f},)for f in sorted(F)]
 for a in z['rank_arms']:
  p=a['probe'];D=set(a['donor']);R=a['rank']
  if R['structure']=='nested thin Ore':
   X=R['head'];Y=R['mid'];Z=R['leaf']
   assert set(X+Y+Z)==D and (len(X),len(Y),len(Z))==(9,8,7)
   fixed=(K(X)-{edge(*X[:2])})|(K(Y)-{edge(*Y[:2])})|K(Z)
   for A0,B0 in [(Y+Z,X[:2]),(Z,Y[:2])]:
    for v in A0:G.append(tuple({edge(u,v)}for u in B0))
  else:
   fixed=edges(R['rank_edges']);assert len(D)==11 and fixed<=K(D)
   C={u for u in D if sum(u in f for f in fixed)==10};W=D-C
   assert len(C)==6 and len(W)==5 and all(sum(u in f for f in fixed&K(W))==2 for u in W)
   assert fixed==K(C)|edges(it.product(C,W))|(fixed&K(W))
  for f in sorted(fixed):G.append(({f},))
  t=(2,4)if p==0 else (3,5)
  for u in sorted(D):
   if edge(p,u)not in F:G.append(({edge(p,u)},edges(it.product(t,[u]))))
 return G

def replay(z):
 n=z['n'];E=edges(z['target']['edges']);N=edges(z['edges']);P=list(map(edges,[z['edges_part1'],z['edges_part2']]))
 assert N==P[0]|P[1] and not P[0]&P[1] and N<=E
 for W,R in zip(P,z['rotations'],strict=True):rotation(n,W,R)
 word(n,N,z['nine']);word(n,E,z['target']['ten'],10)
 assert nine_clique(range(n),E) is None
 assert all(any(Q<=E for Q in M)for M in obligations(z))
 expected=[m for m in obligations(z)if not any(W<=N for W in m)]
 assert expected==[tuple(edges(F)for F in m)for m in z['missing_atoms']]
 assert E==N|set.union(*(edges(W)for W in z['chosen_options']))
 print(f'Exact ten {n}/{len(E)}, including native {n}/{len(N)}; no K9; {len(E-N)} missing edges.')
if __name__=='__main__':
 old=Path('../2026-12-08-replace-the-chooser-arms-by-nested-thin-ore-bodies')
 for f,C in [('thin-hybrid-43-225.json',[1,20,28,30,31,32,33,34,35]),
             ('thin-hybrid-56-292.json',[0,10,18,20,21,22,23,24,25])]:
  j=json.loads((old/f).read_text());assert K(C)<=edges(j['target']['edges'])
  print(f'{f}: its original exact target contains K9 on {C}; the native prefix remains valid.')
 for f in sorted(Path('.').glob('real-route-*.json')):replay(json.loads(f.read_text()))
