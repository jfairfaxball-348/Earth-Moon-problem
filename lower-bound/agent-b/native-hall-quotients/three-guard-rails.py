from itertools import product,combinations,combinations_with_replacement
from pathlib import Path
import json,networkx as n
X=Path('B-docking');g=json.loads((X/'critical-eight-residual.json').read_text())
N=g['n'];P=[set(map(tuple,p))for p in g['pages']]
F=[]
for p in P:
 _,r=n.check_planarity(n.Graph(sorted(p)));s=set()
 F.append([set(r.traverse_face(u,v,s))for u in r for v in r[u]if (u,v)not in s])
V=(1<<N)-1
m=lambda S:sum(1<<u for u in S)
A=[(i,j,m(f|h))for(i,f),(j,h)in product(enumerate(F[0]),enumerate(F[1]))if len(f|h)>=10]
print(len(A),sorted({q.bit_count()for i,j,q in A}))
M=[];T=[]
for a,b,c in combinations_with_replacement(A,3):
 if any((p[2]|q[2])!=V for p,q in combinations((a,b,c),2)):continue
 M.append((a,b,c))
 if all(p[0]==q[0]or p[1]==q[1]for p,q in combinations((a,b,c),2)):T.append((a,b,c))
print('2-covers',len(M),'with guard triangle face compat',len(T),flush=True)
print(T[:10])

