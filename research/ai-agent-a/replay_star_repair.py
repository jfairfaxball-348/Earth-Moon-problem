"""Independent labelled parent, subgraph and one-edge repair replay."""
from replay_saturated_two_gap import linked,verify
from pathlib import Path
from itertools import combinations
from collections import Counter
import json

def model(q):
 n=q['n'];E=q['edges'];K=q['clique'];assert len(K)==9
 def v(u,c):return 9*u+c+1
 F=[]
 for u in range(n):
  F.append(tuple(v(u,c)for c in range(9)))
  F.extend((-v(u,a),-v(u,b))for a,b in combinations(range(9),2))
 for u,b in E:F.extend((-v(u,c),-v(b,c))for c in range(9))
 for j,u in enumerate(K):F.append((v(u,j),))
 z=9*n+1
 return z,[(-z,i)for i in range(1,z)]+[(-z,)]+F


def propagation(F):
 W=set()
 while True:
  unit={r[0]for r in F if len(r)==1}
  if any(not L for L in F)or any(-x in unit|W for x in unit):return True
  if not unit-W:return False
  W|=unit
  F=[tuple(x for x in L if -x not in unit)for L in F if not any(x in unit for x in L)]

def main():
 q=json.loads(Path(__file__).with_name('star_parent_labels.json').read_text())
 E=set(map(tuple,q['edges']));K=set(combinations(q['clique'],2));V=tuple(range(26))
 assert len(E)==144 and len(K)==36 and K<=E
 n,F=model(q);assert propagation(F)
 def valid(P,T):
  return sorted(u for L in P for u in L)==list(V) and all(tuple(sorted(e))not in T for L in P for e in combinations(L,2))
 assert len(q['colour10'])==10 and valid(q['colour10'],E)
 ledger={tuple(e):P for e,P in q['clique_deletion_colours']};assert set(ledger)==K
 C=Counter()
 for e,P in ledger.items():
  B=E-{e};assert len(P)==9 and valid(P,B)
  I={tuple(sorted(e))for L in P for e in combinations(L,2)}
  for a in set(combinations(V,2))-E:
   if a not in I:C['nine']+=1;continue
   L,w=linked(26,B|{a});assert L and verify(L,w[0])
   C[w[0]]+=1
 assert dict(C)=={'nine':5616,'link':900},dict(C)
 print('exactly ten colours; every subgraph and every single-edge repair blocked')
 print(dict(C))
if __name__=='__main__':main()
