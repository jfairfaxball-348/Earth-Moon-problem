"""Replay the verified new drawing and its labelled contraction/reroute receipt."""
import sys,json
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parents[1]/'2026-12-07-reuse-one-bin-for-two-centres'
sys.path.insert(0,str(root))
from audit_asymmetric_apex import e,color,planarity
from shared_bin_check import check as baseline_check

def verify(fn):
 z=json.loads(Path(fn).read_text());q=z['target']
 E0=set(map(tuple,q['edges']));M=z['quotient_map'];n=z['n']
 P=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)]
 assert len(M)==n and set(M)==set(range(q['n']))
 E=set.union(*P);assert {e(M[u],M[v])for u,v in E}==E0
 planarity(P,n);color(z['colouring9'],9,n,E);color(q['colouring10'],10,q['n'],E0)
 L=z['previous_map'];Q=[set(map(tuple,W))for W in z['previous_pages']]
 planarity(Q,z['previous_n'])
 assert {e(L[u],L[v])for W in Q for u,v in W}==E0
 T=Counter(L)
 for block in z['folds']:
  assert len(block)==2 and L[block[0]]==L[block[1]]
  T[L[block[0]]]-=1
 if z['new_target_copy'] is not None:T[z['new_target_copy']]+=1
 assert +T==Counter(M)
 old=json.loads((root/'literal-two-shared-bin-60.json').read_text());baseline_check(old);assert old['target']==q
 return n,list(map(len,P)),q['n'],len(E0),z['previous_n']
if __name__=='__main__':
 print(*verify(sys.argv[1]))
