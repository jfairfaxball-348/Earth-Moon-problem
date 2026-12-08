"""Independently replay native spacer geometry and the relaxed frame cover argument."""
import itertools as it,json,sys
from functools import lru_cache
from pathlib import Path
import networkx as nx
def e(u,v):return min(u,v),max(u,v)
def edges(L):return {e(*f)for f in L}
def clique(V):return edges(it.combinations(sorted(V),2))
def joined(X,Y):return edges(it.product(X,Y))
def graph(V,E):
 G=nx.Graph();G.add_nodes_from(V);G.add_edges_from(E);return G
def sample_ore_cone():
 H=Path(__file__).resolve().parents[1]/'2026-12-07-draw-the-six-ore-donor/literal-14-65.json'
 if not H.exists():
  H=Path('repo-checkpoint-draft/research/ai-agent-b/2026-12-07-draw-the-six-ore-donor/literal-14-65.json')
 a=json.loads(H.read_text());R=set(a['shared_anchors']);I=set(range(9))-R;J=set(range(9,14))
 U=set(a['left_arm']);V=set(a['right_arm']);assert I=={0,1,5,6,7,8} and U|V==J and U.isdisjoint(V) and U and V
 F=(clique(I)-{(0,1)})|clique(J)|joined([0],U)|joined([1],V)
 E=F|clique(R)|joined(R,I|J)
 assert E==edges(a['edges_part1'])|edges(a['edges_part2'])
 return graph(range(14),E)
def check(a):
 n=a['n'];E=edges(a['target']);P=[edges(a['edges_part1']),edges(a['edges_part2'])];H=P[0]|P[1]
 assert not P[0]&P[1] and H==edges(a['edges']) and E-H==edges(a['missing'])
 for j,L in enumerate(P):
  Q=nx.PlanarEmbedding();Q.set_data({u:a['rotations'][j][u]for u in range(n)});Q.check_structure();assert edges(Q.edges())==L
 R=sorted(a['frame_vertices']);D=list(map(set,a['donor_vertices']));p=a['true_apex'];F=set(R)
 assert len(F)==19 and p in F and not D[0]&D[1] and not (D[0]|D[1])&F
 assert F|D[0]|D[1]==set(range(n))
 ore=sample_ore_cone();cyc=clique(range(6))|joined(range(6),range(6,11))|{e(6+i,6+(i+1)%5)for i in range(5)}
 classical=graph(range(11),cyc);ds=[]
 for Dj,B0 in zip(D,a['donor_coned_edges']):
  B=edges(B0);assert B<=H and all(e(p,u) in B for u in Dj)
  assert nx.is_isomorphic(graph(Dj|{p},B),ore if len(Dj)==13 else classical)
  ds.append(len(B))
 witnesses=[[]for _ in R]
 for size in range(3,len(R)+1):
  saw=False
  for group in it.combinations(range(len(R)),size):
   W={R[i]for i in group}
   if E&clique(W):continue
   saw=True
   if p not in W and any(all(E&joined(W,[v])for v in Dj)for Dj in D):continue
   witnesses[group[0]].append(sum(1<<i for i in group))
  if not saw:break
 mates=[sum(1<<j for j in range(i+1,len(R))if e(R[i],R[j])not in E)for i in range(len(R))]
 @lru_cache(None)
 def cover(S):
  if S==0:return 0
  a0=S&-S;i=a0.bit_length()-1;A=S^a0;M=A&mates[i];best=cover(A)
  while M:
   m=M&-M;M^=m;best=min(best,cover(A^m))
  for W in witnesses[i]:
   if W&S==W:best=min(best,cover(S^W))
  return best+1
 bound=cover((1<<len(R))-1);assert bound>=10
 for w,k,L in [(a['nine'],9,H),(a['colouring10'],10,E)]:
  assert len(w)==n and set(w)<=set(range(k)) and all(w[u]!=w[v]for u,v in L)
 return n,len(H),len(E),list(map(len,P)),ds,bound,sum(map(len,witnesses))
if __name__=='__main__':
 for p in sys.argv[1:]:print(p,check(json.loads(Path(p).read_text())),flush=True)
