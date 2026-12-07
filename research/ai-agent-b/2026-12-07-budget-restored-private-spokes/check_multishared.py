"""Check exact colour proof and actual common hinges in the replacement fan."""
import base64,gzip,itertools as it,json,sys
from pathlib import Path
import networkx as nx

def e(u,v):
 assert u!=v
 return tuple(sorted((u,v)))

def color(C,k,n,E):
 assert len(C)==n and set(C)<=set(range(k)) and all(C[u]!=C[v]for u,v in E)

def h11(U,E):
 G=nx.Graph();G.add_nodes_from(U);G.add_edges_from(E)
 K={u for u,d in G.degree if d==10};C=G.subgraph(set(U)-K)
 return len(U)==11 and len(E)==50 and len(K)==6 and len(C)==5 and nx.is_connected(C) and all(d==2 for v,d in C.degree)

def hajos(F):
 G=nx.Graph(F);U=set(G);assert len(U)==21 and len(F)==99
 for h in sorted(U):
  H=G.copy();H.remove_node(h)
  for u,v in list(nx.bridges(H)):
   Q=H.copy();Q.remove_edge(u,v);L=list(nx.connected_components(Q))
   if len(L)!=2 or not all(len(W)==10 for W in L) or e(h,u)in F or e(h,v)in F:continue
   if all(h11(W|{h},{f for f in F if set(f)<=W|{h}}|{e(h,u if u in W else v)})for W in L):return U
 raise AssertionError('missing Hjós certificate')

def run(path):
 z=json.loads(gzip.decompress(base64.b64decode(Path(path).read_text())))
 q=z['target'];g=q['guard'];h=q['common_hinge'];E=set(map(tuple,q['edges']));A=set(map(tuple,q['root_donor']));V=hajos(A);S=set(q['root_residual'])
 assert h in V-S and g not in V and len(S)==8
 F=A|{e(g,u)for u in V-S};W0=V|{g};U0=set();H=set(q['shared_leaf_numbers']);virt=set()
 for i,(G,R,L) in enumerate(zip(q['leaf_donors'],q['leaf_residuals'],q['groups'],strict=True),1):
  Z=set(map(tuple,G));W=hajos(Z);J=set(L);T=set(R)
  assert J<=S and J and not J&U0 and W&W0==({h}if i in H else set())
  assert T<=W and h not in T and g not in W
  if i not in H:virt|={e(g,u)for u in J}
  U0|=J;W0|=W
  F|=Z|{e(g,u)for u in W-T}|{e(x,y)for x,y in it.product(J,T)}
 assert U0==S and W0==set(range(q['n'])) and E==F and virt==set(map(tuple,q['proved_restored_spokes']))
 assert len(H)>=5 and z['native_shared_leaves']==sorted(H) and z['quotient_map'].count(h)==1
 P=[set(map(tuple,z[f'edges_part{i}']))for i in (1,2)];n=z['n'];M=z['quotient_map']
 assert not P[0]&P[1] and len(M)==n and {e(M[u],M[v])for W in P for u,v in W}==E
 color(q['colouring10'],10,q['n'],E);color(z['colouring9'],9,n,set.union(*P))
 for W in P:
  K=nx.Graph();K.add_nodes_from(range(n));K.add_edges_from(W);b,R=nx.check_planarity(K);assert b;R.check_structure()
 print(q['n'],len(E),n,list(map(len,P)),len(H),len(virt))
if __name__=='__main__':
 for p in sys.argv[1:]:run(p)
