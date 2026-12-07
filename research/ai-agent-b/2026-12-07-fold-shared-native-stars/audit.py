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


def star(E,L,B,W,J):
 assert len(W)==7 and J and J<W and not W&(L|B)
 missing={e(u,v)for u in L for v in B}
 assert missing<=E
 return E-missing|clique(W)|{e(u,v)for u in L for v in W-J}|{e(u,v)for u in B for v in J}
def original(F,old):
 V={u for f in F for u in f};S=set(map(tuple,sum(old['literal_seed'],[])));D=set(range(11))
 assert H11({f for f in S if set(f)<=D},5)==D
 g,h=old['guard'],old['virtual_apex'];C=set(old['centres'])
 assert C<=V and g not in V and h not in V and not D&V
 assert all(e(v,u)in S or e(g,u)in S for u in D for v in C|{h})
 E=F|S|{e(h,v)for v in V}|{e(g,v)for v in V-C}
 assert E==set(map(tuple,old['edges']))
 return E
def native(z,F,abl):
 q=z['target'];old=q['old_target'];L=q['target_projection'];M=z['quotient_map'];P=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)]
 E=original(F,old);Q=set(map(tuple,q['edges']))
 assert {e(L[u],L[v])for u,v in E}==Q and set(L)==set(range(q['n']))
 color(q['colouring10'],10,q['n'],Q)
 n=z['n'];planarity(P,n)
 assert len(M)==n and set(M)==set(range(q['n'])) and {e(M[u],M[v])for W in P for u,v in W}==Q
 assert M[:15]==list(range(15))
 color(z['colouring9'],9,n,set.union(*P))
 assert len(abl)==len(Q) and set(abl)=={f'{u},{v}'for u,v in Q}
 for u,v in Q:
  C=list(map(int,abl[f'{u},{v}']))
  color(C,9,q['n'],Q-{(u,v)})
 retained=[len(set(map(tuple,old['literal_seed'][j]))&P[j])for j in (0,1)]
 return (q['n'],len(Q),n,list(map(len,P)),retained)
def main(a,b,c,d):
 x,y=[json.loads(Path(p).read_text())for p in (a,b)];U=x["target"]["old_target"];V=y["target"]["old_target"]
 F=star(clique(U['old_block']),{U['star_hub']},set(U['star_leaves']),set(U['new_block']),{U['singleton']})
 assert set(map(tuple,V['prior_frame']))==F
 F1=star(F,{V['star_hub']},set(V['star_leaves']),set(V['second_clique']),set(V['right']))
 for Z,Q,A in [(x,F,c),(y,F1,d)]:print(native(Z,Q,json.loads(Path(A).read_text())))
if __name__=='__main__':main(*sys.argv[1:])
