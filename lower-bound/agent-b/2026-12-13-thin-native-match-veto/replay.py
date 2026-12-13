"""Pure rotation and palette checks for a genuinely sparse remote-match veto."""
import json
from itertools import combinations
from pathlib import Path
from rotcheck import planar_rotation,e
P=Path(__file__).parent
def K(X):return {e(u,v)for u,v in combinations(X,2)}
def proper(n,E,w):
 assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
def replay(d):
 n=d['n'];Q=[set(map(tuple,q))for q in d['pages']];E=Q[0]|Q[1]
 assert len(Q)==2 and not Q[0]&Q[1]
 for q,r in zip(Q,d['rot']):planar_rotation(n,q,r)
 M={int(a):b for a,b in d['core_map'].items()}
 G={3,4,5,6,7,13};R={8,9,10,11,12}
 cycle={(8,9),(9,10),(10,11),(11,12),(8,12)}
 assert set(M)==G|R|{14}
 D0=K(G)|cycle|{e(u,v)for u in G for v in R}
 # A homomorphic image of this literal old K6-join-C5 has rank at least nine.
 assert {e(M[u],M[v])for u,v in D0}<=E
 flags=[tuple(p)for p in d['flags']];h=tuple(d['held']);assert h in E
 assert len(set(sum((list(p)for p in flags),[])))==2*len(flags)
 assert len(set(h)&set(sum((list(p)for p in flags),[])))==0
 A=d['before'];proper(n,E-{h},A);assert A[h[0]]==A[h[1]]
 assert all(A[u]==A[v]for u,v in flags)
 assert len(d['after'])==len(flags)
 for i,w in enumerate(d['after']):
  proper(n,E,w)
  assert all((w[u]==w[v])==(j!=i)for j,(u,v)in enumerate(flags))
 J={int(a):b for a,b in d['source_map'].items()};P0={}
 for u,c in zip(d['active_source'],d['lift_map']):
  v=J[u]
  assert v not in P0 or P0[v]==c
  P0[v]=c
 assert set(P0)==set(range(n)) and all(P0[u]==P0[v]for u,v in flags)
 assert len(set(d['rank_clique10']))==10
 assert K(d['rank_clique10'])<={e(P0[u],P0[v])for u,v in E}
 # An old colouring satisfying every flag descends to a colour word
 # on the specified K10: the lift mapping merges exactly those flags.
 for a,b in combinations(range(n),2):assert (P0[a]==P0[b])==(e(a,b)in flags)
 print(f'{n}/{len(E)} exact-nine native; every {len(flags)-1} remote matches can coexist but all {len(flags)} cannot.')
if __name__=='__main__':
 C=json.loads((P/'charts.json').read_text())
 for d in C:replay(d)
