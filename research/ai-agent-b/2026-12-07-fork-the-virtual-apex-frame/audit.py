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

def verify(q):
 E=set(map(tuple,q['edges']));g=q['guard'];h=q['virtual_apex'];C=set(q['centres']);D=set(q['donor'])
 assert C=={13,14};S=[set(map(tuple,W))for W in q['literal_seed']];U=set.union(*S)
 assert H11({f for f in U if set(f)<=D},5)==D
 assert all(e(g,u)in U or e(v,u)in U for u in D for v in C|{h})
 A=set(range(22,30));F=clique(A)
 for (u,v),W,I in q['trace']:
  W=set(W);I=set(I);assert len(W)==7 and W.isdisjoint(A) and I and I<W
  F.remove(e(u,v));F|=clique(W)|{e(u,w)for w in I}|{e(v,w)for w in W-I};A|=W
 M={int(u):v for u,v in q['frame_map'].items()}
 assert set(M)==A and len(M)==len(set(M.values()))
 W={e(M[u],M[v])for u,v in F};assert W==set(map(tuple,q['frame']));V=set(M.values())
 assert h not in V and g not in V and C<=V
 assert E==W|U|{e(g,u)for u in V-C}|{e(h,u)for u in V}
 color(q['colouring10'],10,q['n'],E)
 return E


def replay(fn):
 z=json.loads(Path(fn).read_text());q=z['target'];E=verify(q)
 n=z['n'];P=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)];M=z['quotient_map']
 assert M[:15]==list(range(15)) and len(M)==n and set(M)==set(range(q['n']))
 assert all(set(map(tuple,q['literal_seed'][j]))<=P[j]for j in (0,1))
 assert {e(M[u],M[v])for W in P for u,v in W}==E
 planarity(P,n);color(z['colouring9'],9,n,set.union(*P))
 T=q['trace'];L={tuple(sorted(T[i][0]))for i in range(2)}
 m=[(u,v) for u,v in L if set(range(22,30))>={u,v}]
 shape=q['extension_shape']
 if shape=='forked-central-knots':
  assert len(m)==2 and len(set(m[0])&set(m[1]))==0
 else:
  assert len(m)==1 and set(T[1][0])<=set(T[0][1])
 return q['n'],len(E),n,list(map(len,P)),shape
if __name__=='__main__':
 for p in sys.argv[1:]:print(p,*replay(p))
