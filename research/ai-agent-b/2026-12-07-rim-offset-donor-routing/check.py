"""Replay labelled shared-donor evidence; the link bound is given in the README."""
import itertools as it
import json
from pathlib import Path
import networkx as nx

P=Path(__file__).resolve().parent

def e(u,v):
    assert u!=v
    return tuple(sorted((u,v)))

def clique(x):
    return set(it.combinations(sorted(x),2))

def donor(q):
    K=set(q['clique']);R=set(map(tuple,q['cycle']));V={x for f in R for x in f}
    G=nx.Graph(sorted(R))
    assert len(K)==6 and len(V)==len(R)==5 and not K&V and nx.is_connected(G)
    assert all(d==2 for d in dict(G.degree()).values())
    return K,V,clique(K)|R|{e(u,v)for u,v in it.product(K,V)}

def drawing(z):
    n=z['n'];M=z['quotient_map'];c=z['colouring9']
    R=[set(map(tuple,z['edges_part'+str(j)]))for j in (1,2)]
    assert len(M)==len(c)==n and set(c)<=set(range(9)) and not R[0]&R[1]
    for W in R:
        G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W)
        b,X=nx.check_planarity(G);assert b;X.check_structure()
        assert all(c[u]!=c[v]for u,v in W)
    q=z['target'];E={e(M[u],M[v])for W in R for u,v in W}
    assert E==set(map(tuple,q['edges'])) and set(M)==set(range(q['n']))
    return q,E,R

def old_examples():
    a=json.loads((P/'a-donor-projections.json').read_text())
    for k,v in a.items():
        D=[donor(F)for F in v['donors']]
        A=D[0][0]&D[1][0];R=D[0][1]
        assert D[0][1]==D[1][1] and len(A)==5
        x,y=sorted(D[0][0]^D[1][0])
        S=D[0][2]|D[1][2];assert len(S)==60 and (x,y)not in S
        assert S<=set(map(tuple,v['donor_edges']))
        assert v['target_labels'] in (36,71)
        print(k,v['target_labels'],v['target_edges'],'contains exact compact clone body',len(S))
    z=json.loads((P/'a-crossed-donor-lift.json').read_text())
    q,E,R=drawing(z)
    assert (z['n'],q['n'],len(E),list(map(len,R)))==(13,12,60,[30,30])

def new_example(p):
    z=json.loads(p.read_text());q,E,R=drawing(z);n=q['n']
    C=q['colouring10'];assert len(C)==n and set(C)==set(range(10)) and all(C[u]!=C[v]for u,v in E)
    F=clique(range(8));k=8
    for step in q['trace']:
        u,v=step['removed'];L,S=set(step['first']),set(step['second'])
        assert L and S and not L&S and L|S==set(range(k,k+7))
        F.remove(e(u,v));F|=clique(range(k,k+7))|{e(u,w)for w in L}|{e(v,w)for w in S}
        k+=7
    assert F==set(map(tuple,q['frame_edges'])) and F<=E
    p0,p1=q['regulators'];assert (min(p0,p1),max(p0,p1))in E
    D=[donor(v)for v in q['donors']]
    for g,(H,A,F) in zip(q['regulators'],D,strict=True):
        assert F<=E
        for x in range(k):
            assert e(g,x)in E or all(e(g,y)in E or e(x,y)in E for y in H|A)
    if q['mode']=='rim':
        assert D[0][0]==D[1][0] and len(D[0][1]&D[1][1])==4
        assert len(set.union(D[0][2],D[1][2]))==58
    else:
        assert D[0][1]==D[1][1] and len(D[0][0]&D[1][0])==4
        assert len(set.union(D[0][2],D[1][2]))==69
    print(p.name,'exact-ten',n,len(E),'physical',z['n'],list(map(len,R)),'proper nine')

if __name__=='__main__':
    old_examples()
    for p in sorted(P.glob('control-*.json')):new_example(p)
