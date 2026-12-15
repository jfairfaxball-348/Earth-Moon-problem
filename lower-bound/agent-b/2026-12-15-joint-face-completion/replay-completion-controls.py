from itertools import combinations
from pathlib import Path
import json
import networkx as nx
from common_face_completion import complete,replay,edge,plane
D=Path(__file__).resolve().parent
S=D.parent/'2026-12-15-critical-ternary-carriers'

def load(dir,name):return json.loads((dir/name).read_text())
d=load(S,'triangle-independent-dock-20.json')
atlas=load(S,'projected-dock-source.json')[0]
replay(d,atlas)
old=load(S,'critical-donor-17.json')
for p,n,m,counts in [('010',19,96,(49,47)),('011',19,97,(49,48)),('012',20,101,(52,49))]:
 z=load(D,'dock-rank9-'+p+'.json')
 g=complete(d,d['dock'],list(map(int,p)))
 for attr in ('n','edges','pages','old_to_new'):assert z[attr]==json.loads(json.dumps(g[attr]))
 E=set(map(tuple,z['edges']));P=[set(map(tuple,q))for q in z['pages']]
 assert z['n']==n and len(E)==m and tuple(map(len,P))==counts
 M=z['old_to_new'];assert len(set(M[:17]))==17
 assert {edge(M[u],M[v])for u,v in old['edges']}<=E
 w=z['word9'];assert len(w)==n and all(0<=x<9 for x in w)and all(w[u]!=w[v]for u,v in E)
 for j,p in enumerate(P):
  R=nx.PlanarEmbedding();R.set_data(dict(enumerate(z['rot'][j])));R.check_structure()
  assert {edge(a,b)for a,b in R.edges}==p;plane(n,p)
 assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==7
 print(n,m,'K8-free exact-nine completion',counts)
