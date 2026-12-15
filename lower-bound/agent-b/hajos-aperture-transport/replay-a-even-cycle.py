from pathlib import Path
from itertools import product
import json,sys,networkx as nx
H=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
A=json.loads((Path(sys.argv[2]) if len(sys.argv)>2 else H.parent/'audit1450'/'graft-59.json').read_text())
D,T=[json.loads((H/f'a{m}.json').read_text()) for m in (325,326)]
def p(d):
 P=[set(map(tuple,r)) for r in d['pages']];E=P[0]|P[1]
 assert E==set(map(tuple,d['edges'])) and not P[0]&P[1]
 assert len(E)==len(d['edges']) and all(d['word9'][i]!=d['word9'][j] for i,j in E)
 for q,R in zip(P,d['rot']):
  assert nx.check_planarity(nx.Graph(q))[0]
  em=nx.PlanarEmbedding();em.set_data(dict(enumerate(R)));em.check_structure()
  assert {tuple(sorted(e)) for e in em.edges}==q
 return P,E
P,E=p(A);Q,F=p(D);R,G=p(T)
assert all(p0<=p1<=p2 for p0,p1,p2 in zip(P,Q,R)) and G-F=={(18,61)}
assert {e for e in G if e[0]>=59}=={(59,60),(60,61),(61,62),(59,62)}
def lift(w,E):
 assert len(w)==59 and all(w[i]!=w[j] for i,j in P[0]|P[1])
 L=[sorted(set(range(9))-{w[i] for i,j in E if i<59 and j==u}) for u in range(59,63)]
 Z=[w+list(x) for x in product(*L) if all(x[i-59]!=x[j-59] for i,j in E if i>=59)]
 return L,Z
w,z=D['blocked_parent'],T['blocked_parent']
assert lift(w,F)==([[1],[0,1],[0,2],[1,2]],[])
assert lift(z,F)[1] and lift(z,G)==([[7],[0,7],[0],[0,7]],[])
for e in F:
 if e[0]>=59:assert lift(w,F-{e})[1]
for e in {(1,59),(18,61)}:assert lift(z,G-{e})[1]
print('Both A drawings and singleton/list contrasts exact, every claimed single-edge lift checked.')
