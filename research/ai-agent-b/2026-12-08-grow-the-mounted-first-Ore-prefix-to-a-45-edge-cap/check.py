"""Replay the actual shared label, all old gap shores, and the full literal pages."""
import json,itertools as it
from pathlib import Path
import networkx as nx
D=Path(__file__).resolve().parent
def e(a,b):return tuple(sorted((a,b)))
def K(S):return set(it.combinations(sorted(S),2))
def es(S):return {e(*a)for a in S}
def graph(V,E):
    g=nx.Graph();g.add_nodes_from(V);g.add_edges_from(E);return g
def join(A,C):return K(A)|{e(u,v)for u,v in it.product(A,C)}|{e(u,v)for u,v in zip(C,C[1:]+C[:1])}
for f in sorted(D.glob('*.json')):
    z=json.loads(f.read_text());n=z['n'];P=[es(z['edges_part1']),es(z['edges_part2'])];E=es(z['edges']);V=set(range(n))
    assert not set.intersection(*P) and set.union(*P)==E and all(nx.check_planarity(graph(V,U))[0]for U in P)
    w=z['nine'];assert len(w)==n and 0<=min(w)<=max(w)<9 and all(w[u]!=w[v]for u,v in E)
    old=set(range(12));Q=join(list(range(7)),list(range(7,12)));F=E&K(old);p,q=z['pole'],z['same_old_label']
    assert F==es(z['starts']) and es(z['starter_unremoved'])==Q and es(z['holes'])==Q-F
    assert all(e(p,u)in E for u in V-{p})
    assert list(map(es,z['starter_pages']))==[W&K(old)for W in P]
    G=[graph(old-{p,q},W&K(old-{p,q}))for W in P]
    S=[]
    for x,y in sorted(Q-F):
        J=[j for j,g in enumerate(G)if not nx.has_path(g,x,y)];assert J;S.append([x,y,J])
    assert S==z['actual_hole_separation']
    O=list(map(es,z['prototype_local_pages']));M=dict(z['local_to_body']);assert len(M)==len(set(M.values()))
    T={z['prototype_pole'],*z['prototype_tips']};x,y=z['branch_pair']
    assert {M[u]for u in T}=={p,x,y} and M[z['prototype_shared']]==q and set(M.values())&old=={p,q,x,y}
    assert e(x,y) in Q-F
    assert E==F|{e(M[u],M[v])for u,v in set.union(*O)}
    U=set(M.values())-{p,x,y};assert q in U
    assert all(any(e(u,t)in E for t in (x,y))for u in U)
    if z['branch_module']=='A13':
        B=E&K(U)
        H={u for u in U if sum(u in a for a in B)==len(U)-1};R=U-H
        C=B&K(R)
        assert len(H)==len(R)==len(C)==5 and nx.is_connected(graph(R,C)) and all(d==2 for _,d in graph(R,C).degree())
    print(z['branch_module'],n,len(E),list(map(len,P)),len(F),'starter edges, proper nine')
    assert (n,len(E),len(F))==(28,143,45)
    assert (x,y)==(3,8)
    C={8,9,11};assert all(C&set(h)for h in Q-F)
    assert not any(all(set(h)&set(V)for h in Q-F)for V in it.combinations(range(12),2))
