import itertools as it
import json
from pathlib import Path
import networkx as nx

HERE=Path(__file__).resolve().parent
def edge(u,v):
    assert u!=v
    return tuple(sorted((u,v)))

def clique(S):
    return set(it.combinations(sorted(S),2))

def circle(L):
    return {edge(u,L[i-1])for i,u in enumerate(L)}

def check(f):
    z=json.loads(f.read_text());q=z['target'];E=set(map(tuple,q['edges']))
    R=q['core'];F=q['frame'];d=len(R);k=10-d
    assert k==q['frame_chromatic']
    if q['frame_kind']=='odd':
        assert k==3 and len(F)%2 and not q['frame_ore_trace']
        A=circle(F)
    else:
        A0=clique(range(k));m=k
        for s in q['frame_ore_trace']:
            a,b=s['removed']
            U=s['fresh']
            U0,U1=map(set,(s['owner0'],s['owner1']))
            assert U==list(range(m,m+k-1)) and U0 and U1 and not U0&U1 and U0|U1==set(U)
            A0.remove(edge(a,b))
            A0|=clique(U)|{edge(a,u)for u in U0}|{edge(b,u)for u in U1}
            m+=k-1
        assert m==len(F)
        A={edge(F[a],F[b])for a,b in A0}
    assert A==set(map(tuple,q['frame_edges']))
    B=clique(R)|A
    cover=set()
    V=set(R)|set(F)
    assert len(V)==len(R)+len(F)
    for p in q['packets']:
        L=p['donor'];S=p['centres'];x=p['regulator']
        H=set(p['visible']);U=set(p['missing'])
        assert not cover.intersection(S) and set(S)<=set(F) and 1<=len(S)<=2
        if len(S)==2:assert edge(*S)in A
        cover.update(S)
        assert x in R and len(U)==8 and len(H)==3 and H|U==set(L) and not H&U
        assert len(L)==11 and not V.intersection(L)
        V.update(L)
        B|=circle(L[:5])|clique(L[5:])|{edge(a,b)for a,b in it.product(L[:5],L[5:])}
        B|={edge(x,u)for u in U}|{edge(a,b)for a,b in it.product(S,H)}|{edge(y,u)for y,u in it.product(set(R)-{x},S)}
    assert cover==set(F) and E==B and V==set(range(q['n']))
    t=q['colouring10']
    assert len(t)==q['n'] and set(t)==set(range(10)) and all(t[u]!=t[v]for u,v in E)
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))<9
    assert len(E)<=6*q['n']-12
    n=z['n'];layers=[set(map(tuple,z['edges_part'+str(j)]))for j in (1,2)]
    c=z['colouring9'];M=z['quotient_map']
    assert not layers[0]&layers[1] and len(set.union(*layers))==len(E)
    assert len(c)==n and set(c)==set(range(9))
    assert {edge(M[u],M[v])for u,v in set.union(*layers)}==E
    for P in layers:
        g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from(P)
        ok,emb=nx.check_planarity(g)
        assert ok
        emb.check_structure()
        assert all(c[u]!=c[v]for u,v in P)
    print(f.name,n,list(map(len,layers)),'exact ten',q['n'],len(E),d,k,len(F))

if __name__=='__main__':
    for f in sorted(HERE.glob('control-*.json')):check(f)
