import itertools as it
import json
from pathlib import Path
import sys
import networkx as nx

def e(u,v):
    assert u!=v
    return tuple(sorted((u,v)))

def clique(S):
    return set(it.combinations(sorted(S),2))

def graph_of_donor(d):
    K=set(d['clique']);S=set(map(tuple,d['cycle']));V={u for a in S for u in a}
    G=nx.Graph(sorted(S))
    assert len(K)==6 and len(V)==len(S)==5 and not K&V and nx.is_connected(G)
    assert all(a==2 for u,a in G.degree())
    return K|V,clique(K)|S|{e(u,v)for u,v in it.product(K,V)}

def check(f):
    z=json.loads(f.read_text());q=z['target'];P=[set(map(tuple,z['edges_part'+str(j)]))for j in (1,2)];M=z['quotient_map']
    E=set(map(tuple,q['edges']));C=z['colouring9'];U=q['colouring10']
    assert not P[0]&P[1] and set(M)==set(range(q['n'])) and len(M)==len(C)==z['n']
    for W in P:
        G=nx.Graph();G.add_nodes_from(range(z['n']));G.add_edges_from(W)
        b,R=nx.check_planarity(G);assert b;R.check_structure();assert all(C[x]!=C[y]for x,y in W)
    assert E=={e(M[u],M[v])for W in P for u,v in W} and len(E)==len(q['edges'])
    assert len(U)==q['n'] and len(set(U))==10 and all(U[x]!=U[y]for x,y in E)
    T=q['ladder'];assert e(*T[0]['terminal'])==e(*T[1]['terminal'])
    for i,g in enumerate(T):
        G=g['guards'];assert e(*G)in E
        D=g['donors'];V=set(g['frame']);p,r=g['terminal'];x=e(p,r);A=g['expanded_edge']
        if i==0:
            assert len(V)==8 and {p,r}<=V and A is None and x not in E
            assert clique(V)-{x}<=E
            covered=V
        else:
            assert len(V)==7 and not {p,r}&V
            S=set(g['first']);assert S and S<V
            C0=clique(V)|{e(p,w)for w in S}|{e(r,w)for w in V-S}
            if A:
                y=e(*A);assert y in clique(V) and y==e(*T[i+1]['terminal'])and y not in E
                C0.remove(y)
            else:assert i==len(T)-1
            assert C0<=E
            covered=V|{p,r}
        assert set(g['covered'])==covered
        for u,d in zip(G,D,strict=True):
            assert d['guard']==u and u not in covered
            W,F=graph_of_donor(d);assert not W&covered and F<=E
            assert all(e(u,v)in E or all(e(u,w)in E or e(v,w)in E for w in W) for v in covered)
    assert len(set(map(tuple,q['actual_crossings'])))==len(q['actual_crossings'])
    assert set(map(tuple,q['actual_crossings']))<=E
    A=[set(map(tuple,W))for W in q['fixed_pages']];qv=sorted({u for W in A for f0 in W for u in f0})
    assert len(qv)==17 and set.union(*A)<=E
    if 'literal_module_embedding'in z:
        D={int(u):v for u,v in z['literal_module_embedding'].items()}
        assert set(D)==set(qv) and all(M[v]==u for u,v in D.items())
        assert all(e(D[u],D[v])in P[j]for j,W in enumerate(A)for u,v in W)
    print(f.name, q['n'],len(E),'physical',z['n'],list(map(len,P)),'replaced gate',q['replaced_gate'])

if __name__=='__main__':
    for f in map(Path,sys.argv[1:]):check(f)
