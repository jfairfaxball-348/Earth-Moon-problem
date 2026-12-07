"""Replay the small mixed crossbar's exact colour construction and all literal cells."""
import base64,gzip,itertools as it,json,sys
from pathlib import Path
import networkx as nx

def e(u,v):
 assert u!=v
 return tuple(sorted((u,v)))
def h11(E):
 H=nx.Graph(sorted(E));K={v for v,d in H.degree if d==10};C=H.subgraph(set(H)-K)
 assert len(H)==11 and len(E)==50 and len(K)==6 and len(C)==5
 assert nx.is_connected(C)and all(d==2 for v,d in C.degree)
 return set(H)
def color(C,k,n,E):
 assert len(C)==n and set(C)<=set(range(k)) and all(C[u]!=C[v]for u,v in E)
def plane(W):
 H=nx.Graph(sorted(W));ok,P=nx.check_planarity(H);assert ok;P.check_structure()
def run(f):
 w=json.loads(gzip.decompress(base64.b64decode(Path(f).read_text())));q=w['target'];z=q['guard'];X,Y=[set(q[k])for k in ('left_residuals','right_residuals')]
 E=set(map(tuple,q['edges']));P0=[set(map(tuple,W))for W in q['center_pages']]
 U,V=[set(map(tuple,q[k]))for k in ('left_center_edges','right_center_edges')]
 A=h11(U);B=h11(V)
 assert not A&B and z not in A|B and X<=A and Y<=B
 L=U|V|{e(z,u)for u in A-X}|{e(z,u)for u in B-Y}
 assert L==set.union(*P0) and len(X)==5 and len(Y)==2
 dead=next(j for j,W in enumerate(P0)if all(e(z,u)not in W for u in A))
 assert all(e(z,u)in P0[1-dead]for u in A-X)
 P=[set(map(tuple,w[f'edges_part{j}']))for j in (1,2)];M=w['quotient_map']
 assert not P[0]&P[1] and all(P0[j]<=P[j]for j in (0,1))
 row_col_disconnected=0;used=A|B|{z};pairs=set()
 for d,p in zip(q['cells'],w['native_cells'],strict=True):
  x=d['row'];y=d['column'];R=set(map(tuple,d['leaf_donor']));V=h11(R)
  assert x in X and y in Y and (x,y)not in pairs and not used&V;pairs.add((x,y));used|=V
  U=set(d['left']);W=set(d['right']);assert len(U)==1 and W and U.isdisjoint(W) and U|W<=V
  Q=R|{e(z,u)for u in V-U-W}|{e(x,u)for u in U}|{e(y,u)for u in W};L|=Q
  S=[set(map(tuple,Q))for Q in d['cell_pages']];assert set.union(*S)==Q
  j=d['guard_isolated_sheet'];assert all(z not in f for f in S[j])and all(x not in f for f in S[1-j])
  H=nx.Graph(sorted(S[j]));H.add_nodes_from([x,y]);row_col_disconnected+=int(not nx.has_path(H,x,y))
  assert p['missing']==[y] and p['flip']^j==dead
  A0={int(u):v for u,v in p['physical_map'].items()}
  assert A0[x]==x and A0[z]==z and A0[y]!=y and all(M[a]==u for u,a in A0.items())
  assert all(e(A0[u],A0[v])in P[k^p['flip']]for k in (0,1)for u,v in S[k])
 assert L==E and pairs==set(it.product(X,Y)) and q['n']==133 and len(E)==725
 assert set(M)==set(range(133)) and w['n']==143 and {e(M[u],M[v])for W in P for u,v in W}==E
 color(q['colouring10'],10,133,E);color(w['colouring9'],9,143,set.union(*P))
 for W in P:plane(W)
 print('exact 133/725; actual 143',list(map(len,P)),len(pairs),'true row arms; row-column separation already seen in',row_col_disconnected,'cells')
if __name__=='__main__':run(sys.argv[1])
