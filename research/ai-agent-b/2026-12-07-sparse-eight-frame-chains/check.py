"""Check the small-clique sparse eight-colour frame and the actual nine-colour lift."""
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

def leaf_edges(Q):
    B=[range(3*i,3*i+3)for i in range(5)]
    H=set.union(*(clique(B[i])|{e(u,v)for u,v in it.product(B[i],B[(i+1)%5])}for i in range(5)))
    NB={v+1 for u,v in H if u==0}
    assert len(H)==60 and len(NB)==8 and Q and Q<NB
    return {(u+1,v+1)for u,v in H if u}|{(0,v)for v in Q}|{(1,v)for v in NB-Q}

def check(f):
    z=json.loads(f.read_text());q=z['target']
    E=set(map(tuple,q['edges']));n=q['n'];C=q['colouring10'];M=z['quotient_map'];U=z['colouring9']
    assert len(C)==n and len(set(C))==10 and all(C[u]!=C[v]for u,v in E)
    assert set(M)==set(range(n)) and len(M)==len(U)==z['n']
    P=[set(map(tuple,z['edges_part'+str(i)]))for i in (1,2)]
    assert not P[0]&P[1] and E=={e(M[u],M[v])for W in P for u,v in W}
    for W in P:
        G=nx.Graph();G.add_nodes_from(range(z['n']));G.add_edges_from(W)
        b,X=nx.check_planarity(G);assert b;X.check_structure()
        assert all(U[u]!=U[v]for u,v in W)
    Y=q['panels'];p,r=q['guard_pair'];used={p,r};H=set()
    a=Y[0];L=a['labels'];frame=L[:-2];assert len(frame)==8 and L[-2:]==[p,r]
    missing=[(0,1),(2,3)];F=clique(range(8))-set(missing);assert F==set(map(tuple,a['local']['frame_edges']))
    H|={e(L[u],L[v])for u,v in F};used.update(frame)
    idx=1;leaves=[]
    for initial,length in zip(missing,q['lengths'],strict=True):
        terminals=tuple(frame[u]for u in initial)
        for j in range(length):
            V=Y[idx];idx+=1;L=V['labels'];T=V['local'];fresh=set(L[2:-2])
            assert tuple(L[:2])==terminals and L[-2:]==[p,r] and len(fresh)==7 and not fresh&used
            Fq=set(range(2,9));S=set(T['first']);u,v=T['next_pair']
            assert u!=v and {u,v}<=Fq and S and S<Fq
            F=clique(Fq)-{e(u,v)}|{(0,w)for w in S}|{(1,w)for w in Fq-S}
            assert F==set(map(tuple,T['frame_edges']))
            H|={e(L[u],L[v])for u,v in F};used.update(fresh);terminals=L[u],L[v]
        V=Y[idx];idx+=1;L=V['labels'];T=V['local'];fresh=set(L[2:-2])
        assert tuple(L[:2])==terminals and L[-2:]==[p,r] and len(fresh)==14 and not fresh&used
        F=leaf_edges(set(T['first']));assert F==set(map(tuple,T['frame_edges']))
        H|={e(L[u],L[v])for u,v in F};used.update(fresh);leaves.append(fresh)
    assert idx==len(Y) and used==set(range(n))
    crosses=set(map(tuple,q['crossings']))
    assert crosses<={e(u,v)for u,v in it.product(*leaves)} and not crosses&H
    H|=crosses
    assert H==set(map(tuple,q['frame_edges']))
    assert E==H|{e(p,r)}|{e(u,v)for u,v in it.product((p,r),used-{p,r})}
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(H)))))<=6
    # In seven colours a relay propagates terminal equality to its
    # one missing edge; a leaf equality would recover C5[K3], whose
    # independence bound rules out seven. Both root pairs differ.
    print(f.name,n,len(E),'physical',z['n'],list(map(len,P)),'relay lengths',q['lengths'])

if __name__=='__main__':
    paths=list(map(Path,sys.argv[1:])) or sorted(Path(__file__).resolve().parent.glob('control-*.json'))
    for f in paths:check(f)
