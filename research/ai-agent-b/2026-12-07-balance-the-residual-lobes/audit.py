"""Check the local forced-path certificate and the constructive four-donor repair."""
import hashlib,itertools as it,json,sys
from pathlib import Path
import networkx as nx

def clique(V):return set(it.combinations(sorted(V),2))
def edge(u,v):return tuple(sorted((u,v)))
def root(D):
 G=nx.Graph(sorted(D));assert len(G)==11 and len(D)==50
 K={u for u,d in G.degree if d==10};C=G.subgraph(set(G)-K)
 assert len(K)==6 and len(C)==5 and nx.is_connected(C) and all(d==2 for u,d in C.degree)
def union(D,R,groups):
 z=21*len(R);E={(21*i+u,21*i+v)for i in range(len(R))for u,v in D}
 E|={(21*i+u,z)for i,S in enumerate(R)for u in range(21)if u not in set(S)}
 E|={(u,21*i+v)for i,U in enumerate(groups,1)for u,v in it.product(U,R[i])}
 return z,E
def verify(path,original=None):
 q=json.loads(Path(path).read_text());D=set(map(tuple,q["donor"]))
 public=Path(__file__).resolve().parents[1]/'2026-12-07-hajos-hinge-per-layer'/'literal-hajos-fan-21.json'
 public=json.loads(public.read_text())
 P=set(map(tuple,public.get('edges_part1',[])+public.get('edges_part2',[])))
 assert D==P
 L=set(range(11));R=set(range(10,21));assert L&R=={10}
 X={f for f in D if set(f)<=L};Y={f for f in D if set(f)<=R}
 assert D==X|Y|{(9,18)}
 root(X|{(9,10)});root(Y|{(10,18)})
 z,E=union(D,[[1,3,4,13,19],[0,4,12,14],[0,4,12,14]],[[1,3,4],[13,19]])
 if original is not None:assert E==set(map(tuple,json.loads(Path(original).read_text())['edges']))
 assert z==63 and len(E)==367
 S=R|{z};assert len(S)==12 and sum(set(f)<=S for f in E)==58
 K={42,44,45,47,48,49,50,51}
 assert clique(K)<=E and {(u,z)for u in K-{42}}<=E and (13,42)in E
 print('64/367 forced-path reduction:',sorted(S),58,'path from 63 to 13, edge 13–42, K8',sorted(K))
 groups=q['groups'];r=q['residuals']
 assert sorted(sum(groups,[]))==sorted(r[0]) and all(groups) and len(groups)==len(r)-1
 assert all(len(set(T)&L)==len(set(T)&R)==3 and 10 not in T for T in r)
 z,E=union(D,r,groups);assert z==84 and len(E)==492 and E==set(map(tuple,q['edges']))
 assert all(sum(f[0] in {21*i+u for u in U}|{z} and f[1] in {21*i+u for u in U}|{z} for f in E)==57 for i in range(4) for U in (L,R))
 c=q['colouring10'];assert len(c)==85 and set(c)<=set(range(10)) and all(c[u]!=c[v]for u,v in E)
 assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==8
 print('85/492 checked: 57-edge lobes force rigid triangulations; hinge lacks both edges to the bridge ends')
 assert (9,18) in D and (9,10) not in D and (10,18) not in D
def repaired(path):
 q=json.loads(Path(path).read_text());D=set(map(tuple,q['donor']))
 public=json.loads((Path(__file__).resolve().parents[1]/'2026-12-07-hajos-hinge-per-layer'/'literal-hajos-fan-21.json').read_text())
 assert D==set(map(tuple,public['edges_part1']+public['edges_part2']))
 L=set(range(11));R=set(range(10,21)); groups=q['groups'];res=q['residuals']
 assert len(res)==6 and len(groups)==5 and sorted(sum(groups,[]))==sorted(res[0])
 assert all(len(T)==8 and 10 not in T and len(set(T)&L)==len(set(T)&R)==4 for T in res)
 z,E=union(D,res,groups);assert z==126 and len(E)==736 and E==set(map(tuple,q['edges']))
 for i in range(6):
  for U in (L,R):
   B={21*i+u for u in U}|{z};assert sum(set(f)<=B for f in E)==56
 c=q['colouring10'];assert len(c)==127 and set(c)<=set(range(10)) and all(c[u]!=c[v]for u,v in E)
 assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==8
 print('127/736 checked, each original block plus apex has 56 edges; exact ten, planar split open')
if __name__=='__main__':
 verify(sys.argv[1],sys.argv[3] if len(sys.argv)>3 else None)
 repaired(sys.argv[2])
