"""Replay the compact two-centre image and genuinely shared planar rims."""
import importlib.util,json,sys
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parents[1]/'2026-12-07-share-the-terminal-centre'/'audit.py'
s=importlib.util.spec_from_file_location('source',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def run(a,b):
 print(a,m.verify(a))

 z=json.loads(Path(b).read_text());q=z['target'];v=z['apex'];M=z['quotient_map'];E=set(map(tuple,q['edges']))
 P=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)];R=[set(map(tuple,W))for W in z['complete_rim_contact_pages']]
 A=m.A; n=z['n'];par=A.verify(q['parent_target']);L=q['target_projection']
 assert {A.e(L[u],L[w])for u,w in par}==E
 assert {A.e(M[u],M[w])for Z in P for u,w in Z}==E
 A.planarity(P,n);A.color(z['colouring9'],9,n,set.union(*P));A.color(q['colouring10'],10,q['n'],E)
 assert M.count(v)==1 and not z['virtual_low_rim_fill']
 assert all(R[j]<=P[j]for j in (0,1))
 Ns=[]
 for W in R:
  N={a if b==v else b for a,b in W if v in (a,b)}
  H=nx.Graph(W-{m.A.e(v,u)for u in N})
  assert set(H)==N and nx.is_connected(H)and all(d==2 for u,d in H.degree)
  Ns.append(N)
 assert not Ns[0]&Ns[1]
 assert {m.A.e(v,u)for u in Ns[0]|Ns[1]}=={f for f in E if v in f}
 print('real apex',v,'rim sizes',list(map(len,Ns)),'using no completion edge')
if __name__=='__main__':run(*sys.argv[1:])
