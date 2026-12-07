import itertools as it
import json
from pathlib import Path
import networkx as nx

def e(u,v):
    assert u!=v
    return tuple(sorted((u,v)))

def clique(V):
    return {e(u,v)for u,v in it.combinations(V,2)}

def drawing(n,raw):
    P=[]
    for R in raw:
        D={tuple(f)for f in R};assert len(D)==len(R)
        assert all(0<=u<v<n for u,v in D)
        G=nx.Graph(sorted(D));G.add_nodes_from(range(n))
        ok,R0=nx.check_planarity(G);assert ok;R0.check_structure()
        P.append(D)
    assert len(P)==2 and not P[0]&P[1]
    return P

def colour(n,E,L,k):
    assert len(L)==n and all(0<=w<k for w in L)
    assert all(L[u]!=L[v]for u,v in E)

def pentagon_join(D):
    assert len(D)==50
    G=nx.Graph(sorted(D));K={u for u,d in G.degree if d==10};C=G.subgraph(set(G)-K)
    assert len(K)==6 and len(C)==5 and nx.is_connected(C)
    assert all(d==2 for _,d in C.degree)
    return K

def replay(z,N,r,k):
    T=z['target'];E={tuple(f)for f in T['edges']};n=z['n'];J=z['quotient_map']
    assert n==r and N==T['n'] and len(J)==n and set(J)==set(range(N))and J[:10]==list(range(10))
    W=drawing(n,[z['edges_part1'],z['edges_part2']]);D=set.union(*W)
    assert {e(J[u],J[v])for u,v in D}==E and len(D)==len(E)
    colour(n,D,z['colouring9'],9);colour(N,E,T['colouring10'],10)
    E0=drawing(10,T['frame_pages']);F=set.union(*E0);G=clique(range(10))-F
    assert G=={tuple(f)for f in T['gaps']} and len(T['tiles'])==len(G)
    S=set(range(10));H=F.copy();quiet=set();R=set()
    P={u:[i for i,v in enumerate(J)if v==u]for u in range(N)}
    for K in T['tiles']:
        M=K['map'];Y=tuple(K['gaps']);R.add(Y)
        assert Y in G and len(M)==len(set(M))==13
        if K['kind']=='compact':
            a,b=K['guards'];ports={M.index(v)for v in Y};o={M.index(a),M.index(b)}
            assert set(M)&S==set(Y)|{a,b} and e(a,b)in F
            X=drawing(13,K['pages']);U=set.union(*X)
            donor={f for f in U if not set(f)&ports};pentagon_join(donor)
            assert len(U)==59 and {i for f in U-donor for i in f if i not in ports}==set(range(13))-ports-o
            assert all(any(e(w,v)in F for w in Y)for v in (a,b))
            assert all(P[v][0]==v for v in Y)
            for j in (0,1):
                for u,v in X[j]:
                    r0,s0=[M[i] if M[i]<10 else P[M[i]][0]for i in (u,v)]
                    assert e(r0,s0)in W[j]
            quiet.add(Y)
            assert H&{e(M[u],M[v])for u,v in U}=={e(a,b)}
        else:
            assert K['kind']=='one_guard'
            p,u,v=K['representatives'];a=K['guard']
            assert M[p]==a and {M[u],M[v]}==set(Y)and set(M)&S==set(Y)|{a}
            X=drawing(13,K['template_pages']);U=set.union(*X);assert len(U)==62 and e(u,v)not in U
            assert {f for f in U if p in f}=={e(p,w)for w in range(13)if w!=p}
            S0={e(u if i==v else i,u if j==v else j)for i,j in U if p not in(i,j)}
            A=pentagon_join(S0);assert u in A
            # The public guard excludes its hue at every other
            # tile vertex. Merging the two probe colours would
            # give an eight-word on this K6+C5.
            assert {e(a,b)for b in Y}<=F
            for w in set(range(13))-{u,v,p}:
                assert len(P[M[w]])==1 and e(a,P[M[w]][0])in D
            assert H&{e(M[u],M[v])for u,v in U}=={e(a,b)for b in Y}
        S|=set(M);H|={e(M[u],M[v])for u,v in U}
    assert len(quiet)==k and R==G and S==set(range(N)) and H==E
    if k==2:assert len(set().union(*map(set,quiet)))==4
    G=nx.Graph(sorted(E));assert min(len(set(G[u])&set(G[v]))for u,v in E)>=2
    assert max(map(len,nx.find_cliques(G)))==8
    # In any nine-word some one of the ten centre pairs agrees;
    # such a pair is a gap, and either verified gadget forbids it.
    print(N,len(E),'exact ten; physical lift',n,*map(len,W))


if __name__=='__main__':
    here=Path(__file__).parent
    for N,m,r,k in [(49,279,55,1),(108,631,124,2)]:
        f=here/f'actual-one-guard-frame-{N}-{m}-at-{r}.json'
        replay(json.loads(f.read_text()),N,r,k)
