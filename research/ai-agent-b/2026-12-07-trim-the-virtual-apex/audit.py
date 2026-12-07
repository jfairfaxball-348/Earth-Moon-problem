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

def proof(q):
    D=set(q['donor']);g=q['guard'];h=q['virtual_apex'];C=set(q['centres']);n=q['n'];S=[set(map(tuple,W))for W in q['literal_seed']];U=set.union(*S);E=set(map(tuple,q['edges']))
    assert U<=E and H11({f for f in U if set(f)<=D},5)==D
    assert {g,h}.isdisjoint(D|C) and C.isdisjoint(D)
    assert all(e(g,u)in U or e(v,u)in U for v in C|{h} for u in D)
    M={int(u):v for u,v in q['frame_map'].items()}
    G=clique(range(22,30))
    assert G==set(map(tuple,q['initial'])) and len(M)==len(set(M.values()))==15
    for (u,v),S,I in q['trace']:
        S=set(S);I=set(I);assert len(S)==7 and S.isdisjoint({u for f in G for u in f}) and I and I<S
        G.remove(e(u,v));G|=clique(S)|{e(u,w)for w in I}|{e(v,w)for w in S-I}
    G={e(M[u],M[v])for u,v in G};V=set(M.values()); assert G==set(map(tuple,q['frame'])) and C<=V
    assert {g,h}.isdisjoint(V)
    assert G|{e(h,u)for u in V}|{e(g,u)for u in V-C}|U==E
    color(q['colouring10'],10,n,E)
    return dict(E=E,seed=U,frame=G,V=V,D=D,g=g,h=h,C=C)

def trim(z):
    q=z['target'];A=proof(q);D,g,h,C=[A[k]for k in ['D','g','h','C']]
    U=A['seed'];gspokes={e(g,w)for w in D if e(g,w)in U}
    necessary={f for f in U if set(f)<=D}|gspokes|{e(v,w)for v in C|{h}for w in D if e(g,w)not in gspokes}|{e(h,w)for w in C}
    assert U-necessary=={(5,12),(5,13),(5,14),(13,14)}
    Q=A['E']-(U-necessary);q1=dict(q,edges=sorted(Q),literal_seed=[sorted(set(map(tuple,W))&necessary)for W in q['literal_seed']])
    proof(q1)
    n=z['n'];M=z['quotient_map'];O=[{e(*f)for f in z[f'edges_part{j}']if e(M[f[0]],M[f[1]])in Q}for j in (1,2)]
    assert {e(M[u],M[v])for P in O for u,v in P}==Q
    planarity(O,n);color(z['colouring9'],9,n,set.union(*O));assert M[:15]==list(range(15)) and all(set(map(tuple,q1['literal_seed'][j]))<=O[j]for j in (0,1))
    z1=dict(n=n,edges_part1=sorted(O[0]),edges_part2=sorted(O[1]),quotient_map=M,colouring9=z['colouring9'],target=q1)
    print('kept real pages',n,list(map(len,O)),'target',q1['n'],len(Q),'original pages',list(map(len,q['literal_seed'])),'new seed',list(map(len,q1['literal_seed'])),flush=True)
    return z1


def verify_lift(z):
    q=z['target'];E=proof(q)['E'];n=z['n'];M=z['quotient_map'];P=[set(map(tuple,z[f'edges_part{j}'])) for j in (1,2)]
    assert len(M)==n and set(M)==set(range(q['n']))
    assert {e(M[u],M[v])for W in P for u,v in W}==E
    assert M[:15]==list(range(15)) and all(set(map(tuple,q['literal_seed'][j]))<=P[j] for j in (0,1))
    planarity(P,n);color(z['colouring9'],9,n,set.union(*P))
    return n,list(map(len,P)),q['n'],len(E)
def sep(file,S):
    z=json.loads(Path(file).read_text());q=z.get('target',z);Q=nx.Graph(q['edges'])
    H=Q.subgraph(S);rank=H.number_of_edges()-len(H)+nx.number_connected_components(H)
    c=nx.number_connected_components(Q.subgraph(set(Q)-S));ne=Q.number_of_edges()
    return ne+2*(c-1)-rank,6*len(Q)-12,c,rank
if __name__=='__main__':
    a,b=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    assert verify_lift(a)==(31,[79,75],28,154)
    n,pg,t,ne=verify_lift(b);assert (n,t,ne)==(31,28,150)
    T=trim(a)
    for k in ['target','edges_part1','edges_part2','quotient_map','colouring9']:assert json.dumps(T[k],sort_keys=True)==json.dumps(b[k],sort_keys=True)
    print('verified real lifts',verify_lift(a),verify_lift(b))
    for f,bounds in zip(sys.argv[3:],[(205,204,3,1),(325,324,3,2)],strict=True):
        r=sep(f,{5,6,11,12,22});assert r==bounds;print('verified separator bound violation',f,r)
