"""Check the new native hinge pattern, colour certificates and disjoint cycle receipts."""
import importlib.util,itertools as it,json,sys
from pathlib import Path
import networkx as nx
base=Path(__file__).resolve().parents[1]
P=base/'2026-12-07-trim-the-virtual-apex'/'audit.py'
s=importlib.util.spec_from_file_location('helpers',P);A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
def run(file):
 w=json.loads(Path(file).read_text());q=w['target'];old=q['old_common_hinge_target'];h=q['hinge'];z=q['common'];n=q['n'];E=set(map(tuple,q['edges']))
 D=[set(map(tuple,W))for W in q['donors']];H=q['leaf_hinges'];X=q['central_pivots'];T=nx.Graph(sorted(D[0]))
 assert A.H11(D[0],h) and len(set(H))==3
 assert all(T.degree(v)==10 and v not in q['residuals'][0]for v in H)
 trace=old['stretch_trace'];assert len(trace)==1
 k=trace[0]['leaf'];U=trace[0]
 f=base/'2026-12-07-private-leaf-cone-reduction'/'actual-shared-hinge-72-415.json'
 W=json.loads(f.read_text())['target'];B=[set(map(tuple,V))for V in W['donors']]
 C={int(u):v for u,v in U['copy'].items()};p,q0,g=map(tuple,U['edges'])
 A.H11(B[k],h);second={A.e(C[u],C[v])for u,v in B[k]}
 assert p in B[k]and q0 in second and {a for e in B[k]for a in e}&{a for e in second for a in e}=={h}
 assert h in p and h in q0 and g==A.e(*sorted((set(p)|set(q0))-{h}))
 B[k]=B[k]-{p}|second-{q0}|{g}
 assert [set(map(tuple,J))for J in old['donors']]==B
 for i,a in enumerate(H,1):
  assert D[i]=={A.e(a if x==h else x,a if y==h else y)for x,y in B[i]}
 V=[{x for f in F for x in f}for F in D]
 assert all(V[0]&W0=={p0}for W0,p0 in zip(V[1:],H,strict=True))
 assert all(not (V[i+1]-{H[i]})&(V[j+1]-{H[j]})for i,j in it.combinations(range(len(H)),2))
 F=set.union(*D)|{A.e(z,u)for J,R in zip(V,q['residuals'],strict=True)for u in J-set(R)}
 F|={A.e(x,u)for x,R in zip(X,q['residuals'][1:],strict=True)for u in R}
 assert E==F and len(E)==474 and n==82
 A.color(q['colouring10'],10,n,E)
 R=q['separate_matching_cycle_receipts'];assert len(R)==2;L=[]
 for piece in R:
  assert sorted(sum(piece['pairs'],[]))==list(range(6)) and len(piece['cycles'])==3
  W=set()
  for (a,b),G in zip(piece['pairs'],piece['cycles'],strict=True):
   G=set(map(tuple,G));C=nx.Graph(sorted(G))
   assert G<=E and len(G)>=3 and nx.is_connected(C)and all(k==2 for u,k in C.degree)
   assert set(C)<={z,H[a],H[b],X[a],X[b]};W|=G
  L.append(W)
 assert not L[0]&L[1]
 P=[set(map(tuple,w[f'edges_part{j}']))for j in (1,2)];M=w['quotient_map'];m=w['n']
 A.planarity(P,m);A.color(w['colouring9'],9,m,set.union(*P));assert {A.e(M[u],M[v])for W in P for u,v in W}==E
 assert M.count(z)==1
 print(n,len(E),m,[len(W)for W in P],H,'two disjoint cycle covers')
if __name__=='__main__':run(sys.argv[1])
