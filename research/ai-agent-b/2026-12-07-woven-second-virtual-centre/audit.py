import json,sys,itertools as it
from pathlib import Path
import networkx as nx
def e(u,v):
    assert u!=v
    return tuple(sorted((u,v)))
def clique(V):return set(it.combinations(sorted(V),2))
def color(C,k,n,E):
    assert len(C)==n and set(C)<=set(range(k))
    assert all(C[u]!=C[v] for u,v in E)
def planarity(P,n):
    assert len(P)==2 and not P[0]&P[1]
    for W in P:
        assert all(0<=u<v<n for u,v in W)
        G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W)
        ok,R=nx.check_planarity(G);assert ok;R.check_structure()
def H11(E,h):
    Q=nx.Graph(sorted(E));assert len(Q)==11 and len(E)==50
    K={v for v,d in Q.degree if d==10};R=Q.subgraph(set(Q)-K)
    assert h in K and len(K)==6 and nx.is_connected(R)
    assert all(d==2 for v,d in R.degree)
    return set(Q)

def validate(q):
 E=set(map(tuple,q['edges']));P=[set(map(tuple,W))for W in q['literal_seed']];U=set.union(*P)
 g=q['guard'];h=q['virtual_apex'];a=q['old_apex'];b=q['other_centre']
 A,B=map(set,q['donors']);assert A&B=={5,6} and H11({f for f in U if set(f)<=A},a)==A
 assert H11({f for f in U if set(f)<=B},a)==B
 assert all(e(g,v)in U or e(h,v)in U for v in A) and all(e(g,v)in U or e(b,v)in U for v in B)
 X=set(range(22,30));Y=set(range(30,37));Z={a,*range(37,43)}
 F=clique(X)-{(24,26)}|clique(Y)-{(32,33)}|clique(Z)
 F|={(24,30),(24,35),(26,31),(26,32),(26,33),(26,34),(26,36),e(a,32),(32,37)}
 F|={(33,v)for v in range(38,43)}
 assert F==set(map(tuple,q['frame']));V=X|Y|Z
 assert E==U|F|{e(h,u)for u in V}|{e(g,u)for u in V-{b}}
 assert all(e(v,w)in E for v,w in it.product(Z,(g,h)))
 color(q['colouring10'],10,q['n'],E)
 return P,U,E,Z,g,h,a

def connectivity(P,omit,g,h):
 A=[nx.Graph(W)for W in P];out=[]
 for G in A:
  G.remove_nodes_from(omit);G.add_nodes_from([g,h]);out.append(nx.shortest_path(G,g,h)if nx.has_path(G,g,h)else None)
 return out

def proof(q):
 E=set(map(tuple,q['edges']));g=q['guard'];h=q['virtual_apex'];c=q['older_old_apex'];x=q['virtual_replacement'];t=q['other_centre']
 P=[set(map(tuple,W))for W in q['literal_seed']];U=set.union(*P)
 D1,D2=map(set,q['donors'])
 assert H11({f for f in U if set(f)<=D1},c)==D1 and H11({f for f in U if set(f)<=D2},c)==D2
 assert all(e(g,u)in U or e(h,u)in U for u in D1)
 assert all(e(g,u)in U or e(v,u)in U for v in (x,t)for u in D2)
 A=set(range(22,30));B=set(range(30,37));C={x,*range(37,43)}
 F=clique(A)-{(24,26)}|clique(B)-{(32,33)}|clique(C)
 F|={(24,30),(24,35),(26,31),(26,32),(26,33),(26,34),(26,36),e(x,32),(32,37)}
 F|={(33,v)for v in range(38,43)}
 assert F==set(map(tuple,q['frame']));V=A|B|C
 assert E==U|F|{e(h,u)for u in V}|{e(g,u)for u in V-{x,t}}
 assert all(set(Q)&{x,t}for Q in nx.find_cliques(nx.Graph(F))if len(Q)>=7)
 color(q['colouring10'],10,q['n'],E)


def run(A,repairs):
 q=json.loads(Path(A).read_text());P,U,E,K,g,h,c=validate(q)
 planarity(P,23)
 paths=connectivity(P,{c},g,h)
 assert paths[0] and paths[1] and all(not set(W)&K for W in paths)
 assert clique(K)|{e(u,v)for u,v in it.product(K,{g,h})}<=E
 print('verified fixed-seed obstruction to 43/244, guarded K7',sorted(K),'same-page paths',paths)
 for f in repairs:
  t=json.loads(Path(f).read_text());B=set(map(tuple,t['required_literal_seed']))
  # Only the inherited portion is a planar seed in these candidate files.
  R=[set(map(tuple,L))for L in t['original_seed']];planarity(R,44)
  assert all(R[j]<=P[j]for j in (0,1)) and set.union(*R)<=B
  t['literal_seed']=[sorted(B),[]];proof(t)
  print('verified exact-ten repair',t['n'],len(t['edges']),t['second_bag'],[len(H)for H in R])
if __name__=='__main__':
 run(sys.argv[1],sys.argv[2:])
