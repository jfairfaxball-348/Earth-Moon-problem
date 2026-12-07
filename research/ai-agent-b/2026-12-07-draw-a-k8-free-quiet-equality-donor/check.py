import json
import itertools as it
from pathlib import Path
import networkx as nx
def e(a,b):return tuple(sorted((a,b)))
def draw(z,key,k):
 n=z['n'];P=[set(map(tuple,z[f'edges_part{j}']))for j in(1,2)]
 assert not P[0]&P[1]and all(nx.check_planarity(nx.Graph(H))[0]for H in P)
 E=set.union(*P);c=z[key];assert len(c)==n and all(0<=x<k for x in c) and all(c[u]!=c[v]for u,v in E)
 return P,E
def core(E,w):
 G=nx.Graph(E);K={u for u in G if G.degree[u]==len(G)-1};C=G.subgraph(set(G)-K)
 assert len(K)==w and len(C)==5 and nx.is_connected(C)and all(d==2 for _,d in C.degree)
D=Path(__file__).parent
a=json.loads((D/'actual-K8-free-eight-equality-111-49.json').read_text());P,E=draw(a,'colouring8',8)
u,v=a['ports'];R={f for f in E if not set(f)&{u,v}};core(R,4)
assert len(E)==49 and all(sum(e(p,w)in E for p in (u,v))==2 for w in range(9)) and e(u,v)not in E
b=json.loads((D/'actual-split-K8-free-D20-98.json').read_text());W,F=draw(b,'colouring9',9)
p,q=b['split'];g=b['guard'];M=b['eq_map'];assert set((M[u],M[v]))=={p,q}and M[a['guard']]==g
G={e(M[u],M[v])for u,v in E};assert G<=F
Y=F-{f for f in G if not set(f)<={g,p,q}}
H={e(p if u==q else u,p if v==q else v)for u,v in Y};core(H,6)
assert len(F)==98 and max(map(len,nx.find_cliques(nx.Graph(F))))<=7
for W0 in W:
 S=nx.Graph(f for f in W0 if g not in f);S.add_nodes_from((p,q));assert not nx.has_path(S,p,q)
print('actual 11/49 eight-equality and actual 20/98 exact-nine donor',list(map(len,P)),list(map(len,W)))
