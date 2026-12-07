"""Replay common-tip edge sums and literal multi-contact guard vents."""
import base64,gzip,importlib.util,itertools as it,json,sys,tempfile
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parents[1]/'2026-12-07-grow-sparse-donors-by-real-bridges'/'audit.py'
s=importlib.util.spec_from_file_location('base_donor',p);base=importlib.util.module_from_spec(s);s.loader.exec_module(base)
e,clique,h11,plane=base.e,base.clique,base.h11,base.plane

def color(c,n,E):
 assert len(c)==n and set(c)<=set(range(9))and all(c[u]!=c[v]for u,v in E)
def graph(W,n):
 G=nx.Graph(sorted(W));G.add_nodes_from(range(n));return G
def common(z):
 b=z['base'];n=b['n'];assert n==19
 P=[set(map(tuple,b[f'edges_part{j}']))for j in (1,2)];A=set(range(11));B=set(b['k9_lobe']);h=b['hinge']
 E=set.union(*P);Q=tuple(b['deleted_q_edge']);K=tuple(b['deleted_k9_edge']);t=tuple(b['literal_bridge'])
 f={v for v in E if set(v)<=A};h11(f|{Q})
 assert f=={v for v in E if set(v)<=A} and set(Q)&set(K)=={h}and t==e(next(iter(set(Q)-{h})),next(iter(set(K)-{h})))
 assert A&B=={h}and E==f|(clique(B)-{K})|{t} and len(E)==85;plane(P,19)
 w=z['common_tip'];assert w in B-set(K) and all(w in S for S in nx.find_cliques(graph(E,n))if len(S)>=8)
 for d in z['steps']:
  g=d['shared_hinge'];v=d['detached'];old=tuple(d['deleted_bridge']);j=d['active_sheet'];assert d['shared_tip']==w and old==e(g,v) in P[j]
  P[j].remove(old);X=graph(P[j],n);assert not nx.has_path(X,g,v) and X.degree(w)==0 and e(g,w) in P[j^1]
  Q=[set(map(tuple,W))for W in d['added_chart']];a,b=d['removed_chart_edge'];p=d['tip_local'];F=d['flip']
  assert p not in {a,b}and set.union(*Q)==clique(range(9))-{e(a,b)}
  assert all(p not in f for f in Q[j^F]);plane(Q,9)
  M=d['local_map'];assert M[a]==g and M[p]==w and len(set(M))==9 and set(M)=={g,w}|set(range(n,n+7))
  for k in (0,1):
   Z={e(M[x],M[y])for x,y in Q[k^F]};assert not Z&P[k^1]and Z&P[k]==({e(g,w)}if k!=j else set());P[k]|=Z
  out=e(v,M[b]);assert out==tuple(d['inserted_bridge']);P[j].add(out);n+=7
  assert not nx.has_path(graph(P[j]-{out},n),*out);plane(P,n)
 assert P==[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)];E=set.union(*P);assert n==z['n'] and len(E)==85+34*len(z['steps'])
 H=graph(E,n);assert max(map(len,nx.find_cliques(H)))==8 and all(w in A for A in nx.find_cliques(H)if len(A)>=8)
 color(z['colouring9'],n,E);print('common tip',w,n,len(E),list(map(len,P)))
def vent(z):
 d=z['donor'];n=d['n'];g=z['guard'];assert n==g
 with tempfile.TemporaryDirectory()as p:
  f=Path(p)/'donor.txt';f.write_bytes(base64.b64encode(gzip.compress(json.dumps(d).encode())));base.run(f)
 W=[set(map(tuple,d[f'edges_part{i}']))for i in (1,2)];Q=[set(map(tuple,z[f'edges_part{i}']))for i in (1,2)];j=z['vent_sheet'];L=set(z['vented_tips']);R=set(z['residuals'])
 assert L|R==set(range(n))and not L&R and all(not set(f)&L for f in W[j]);assert Q[j]==W[j]|{e(g,u)for u in L}and Q[j^1]==W[j^1]
 plane(Q,n+1);color(z['colouring9'],n+1,set.union(*Q))
 assert all(not nx.node_connected_component(graph(P,n+1),g)&R for P in Q)
 print('vented centre',n+1,len(set.union(*Q)),list(map(len,Q)),len(L),len(R))
for f in sys.argv[1:]:
 z=json.loads(gzip.decompress(base64.b64decode(Path(f).read_text())))
 if 'common_tip'in z:common(z)
 else:vent(z)
