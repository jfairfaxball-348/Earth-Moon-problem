"""Four explicit subdivision checks for the known K7 outer-thickness barrier."""
import itertools as I,json
from pathlib import Path
from rotation_replay import edge
def K(S):return set(I.combinations(sorted(S),2))
E=K(range(7));C={edge(u,(u+1)%7)for u in range(7)}
def nc(P):
 return not any(a<c<b<d or c<a<d<b for (a,b),(c,d) in I.combinations(P,2))
def canon(P):
 return min(tuple(sorted(edge((s*a+k)%7,(s*b+k)%7)for a,b in P))for k,s in I.product(range(7),(1,-1)))
F=[P for P in I.combinations(sorted(E-C),4)if nc(P)]
assert len(F)==42
R=json.loads(Path(__file__).with_name('k7-outer-cuts.json').read_text())
assert len(R)==4
assert {tuple(map(tuple,r['diagonals']))for r in R}=={canon(P)for P in F}
for r in R:
 P=set(map(tuple,r['diagonals']));W=set(map(tuple,r['subdivision']))
 assert W<=E-C-P|{(u,7)for u in range(7)}
 Q={u:{v for v in range(8)if u!=v and edge(u,v)in W}for u in range(8)}
 Q={u:N for u,N in Q.items()if N}
 while any(len(N)==2 for N in Q.values()):
  u=next(u for u,N in Q.items()if len(N)==2);a,b=Q.pop(u)
  assert a!=b and a not in Q[b]
  Q[a].remove(u);Q[b].remove(u);Q[a].add(b);Q[b].add(a)
 S=set(Q)
 assert (len(S)==5 and all(N==S-{u}for u,N in Q.items())) or (len(S)==6 and all(len(N)==3 and all(Q[v]==S-N for v in N)for N in Q.values()))
print('42 cyclic triangulations in four dihedral classes; every complement is non-outerplanar')
