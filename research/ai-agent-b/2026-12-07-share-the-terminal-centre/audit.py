"""Replay the exact terminal overlaps and the checked data for their drawings."""
import importlib.util,json,sys
from pathlib import Path
from collections import Counter
proof=Path(__file__).resolve().parents[1]/'2026-12-07-fork-the-virtual-apex-frame'/'audit.py'
S=importlib.util.spec_from_file_location('source',proof);A=importlib.util.module_from_spec(S);S.loader.exec_module(A)
def verify(path):
 w=json.loads(Path(path).read_text());q=w['target'];parent=q['parent_target'];E=A.verify(parent);L=q['target_projection']
 P=list(range(parent['n']))
 for u,v in q['identified_pairs']:
  assert (u,v) not in E and u<v and P[u]==u and P[v]==v
  P[v]=u
 F=list(sorted(set(P)));Q=[F.index(v) for v in P];assert L==Q
 T={A.e(L[u],L[v])for u,v in E};assert T==set(map(tuple,q['edges']))
 assert L[13]==L[14] and parent['centres']==[13,14]
 A.color(q['colouring10'],10,q['n'],T)
 M=w['quotient_map'];H=[set(map(tuple,w[f'edges_part{j}']))for j in (1,2)]
 A.planarity(H,w['n']);A.color(w['colouring9'],9,w['n'],set.union(*H))
 assert len(M)==w['n'] and set(M)==set(range(q['n']))
 assert {A.e(M[u],M[v])for J in H for u,v in J}==T
 assert M[:14]==list(range(14))
 S=[set(map(tuple,W))for W in q['literal_seed']]
 assert all(S[j]<=H[j]for j in (0,1)) and len(set.union(*S))==65
 return q['n'],len(T),w['n'],list(map(len,H)),q['identified_pairs'],Counter(M)[q['centre']]
if __name__=='__main__':
 for p in sys.argv[1:]:print(p,*verify(p))
