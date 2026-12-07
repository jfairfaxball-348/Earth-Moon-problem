"""Independent replay of the single-centre spare-filter construction."""
import itertools as it
import json
from pathlib import Path
import sys
import networkx as nx

def edge(a,b):
    assert a!=b
    return tuple(sorted((a,b)))

def clique(L):
    return set(it.combinations(sorted(L),2))

def cycle(S):
    return {edge(u,S[i-1])for i,u in enumerate(S)}

def join(A,B):
    return {edge(u,v)for u,v in it.product(A,B)}

def donor(L):
    """All template label orders are preserved in every shell."""
    m=len(L)
    diamond={(0,1),(0,2),(1,2),(1,3),(2,3),(0,4),(0,5),(4,5),(4,6),(5,6),(3,6)}
    if m==11:
        J=cycle(list(range(5)))
        A=range(5)
    elif m==12:
        J=diamond
        A=range(7)
    else:
        assert m==15
        J=(diamond-{(0,2)})|(clique((0,7,8,9))-{(0,7)})|{(2,7)}
        A=range(10)
    B=range(len(A),m)
    return {edge(L[u],L[v])for u,v in (J|clique(B)|join(A,B))}

def check_frame(d,F,k):
    r=d['frame_colouring']
    assert len(r)==len(F) and len(set(r))==k
    if k==3:
        assert not d['ore'] and len(F)%2 and len(F)>=3
        E=cycle(list(range(len(F))))
    else:
        E=clique(range(k))
        m=k
        for z in d['ore']:
            x,y=z['replace']
            A=z['fresh']
            B,C=map(set,z['parts'])
            assert A==list(range(m,m+k-1)) and B and C and not B&C and B|C==set(A)
            E.remove(edge(x,y))
            E|=clique(A)|join([x],B)|join([y],C)
            m+=k-1
        assert m==len(F)
    assert E==set(map(tuple,d['frame_edges']))
    assert all(r[u]!=r[v]for u,v in E)
    return {edge(F[u],F[v])for u,v in E}

def check(path):
    z=json.loads(path.read_text())
    q=z['target']
    E=set(map(tuple,q['edges']))
    M=z['quotient_map']
    N=q['n']
    R=q['core']
    F=q['frame']
    d=q['core_chromatic']
    assert sorted(set(M))==list(range(N))
    if q['core_type']=='odd':
        assert len(R)==d+2
        A,B=R[:d-3],R[d-3:]
        Q=clique(A)|join(A,B)|cycle(B)
    else:
        assert q['core_type']=='clique' and len(R)==d
        Q=clique(R)
    V=set(R)|set(F)
    assert len(V)==len(R)+len(F)
    Q|=check_frame(q,F,10-d)
    assert set(F)=={t['centre']for t in q['shells']}
    for t in q['shells']:
        L=t['donor']
        c=t['centre']
        assert not V.intersection(L)
        V.update(L)
        H=donor(L)
        assert set(map(tuple,t['inherited_edges']))==H
        miss=set(t['misses'])
        C=set(t['present_to_centre'])
        assert not miss&C and miss|C==set(L)
        A=set(t['active_regulators'])
        assert A<=set(R)
        Q|=H|join([c],C)|join([c],A)|join(set(R)-A,miss)
        # Every regulator either touches the centre or all forbidden
        # donor positions. Under nine colours the donor uses all nine.
    assert Q==E and V==set(range(N))
    assert len(E)<=6*N-12
    assert len(q['colouring10'])==N and set(q['colouring10'])==set(range(10))
    assert all(q['colouring10'][a]!=q['colouring10'][b]for a,b in E)
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))<9
    n=z['n']
    pages=[set(map(tuple,z['edges_part'+str(i)]))for i in (1,2)]
    assert not pages[0]&pages[1] and len(set.union(*pages))==len(E)
    assert {edge(M[a],M[b])for a,b in set.union(*pages)}==E
    for P in pages:
        g=nx.Graph()
        g.add_nodes_from(range(n))
        g.add_edges_from(P)
        ok,emb=nx.check_planarity(g)
        assert ok
        emb.check_structure()
    c=z['colouring9']
    assert len(c)==n and set(c)==set(range(9)) and all(c[a]!=c[b]for a,b in set.union(*pages))
    print(path.name,'physical',n,list(map(len,pages)),'exact-ten target',N,len(E),'centre frame',len(F),10-d)

if __name__=='__main__':
    for name in sys.argv[1:] or sorted(Path(__file__).parent.glob('control-*.json')):
        check(Path(name))
