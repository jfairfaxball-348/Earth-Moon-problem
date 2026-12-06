"""Proof-producing fixed-face hinge-book trials, allowing all leaf-target bijections."""
import argparse,collections,gzip,itertools,json,time
from pathlib import Path
import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool,CNF

def edge(x,y):return min(x,y),max(x,y)
def bit(x):return [i for i in range(9) if x>>i&1]
def read(p):return json.loads(gzip.decompress(Path(p).read_bytes()) if str(p).endswith('.gz') else Path(p).read_text())

class Model:
    def __init__(self,E0,F,p,E,w,A,B,leaf):
        n=38;N=len(leaf)+2;assert 5<=N<=9
        T=(511^A,511^B)
        leaf=tuple(leaf);assert len(leaf)==len(set(leaf)) and all(t.bit_count()==7 for t in leaf)
        self.n=n+N
        P=[set(x) for x in E0]
        for (u,v),j in zip(E,w):P[j].add((n+u,n+v))
        self.P=P
        Q=[]
        for j in (0,1):
            X=nx.Graph();X.add_nodes_from(range(N));X.add_edges_from((u,v) for (u,v),k in zip(E,w) if j==k)
            Q.append(tuple(sorted(tuple(sorted(A)) for A in nx.connected_components(X))))
        pool=IDPool();cnf=CNF();G={};V={};L=collections.defaultdict(list)
        def exact(A):
            if A:cnf.extend(CardEnc.equals(A,bound=1,vpool=pool,encoding=EncType.seqcounter).clauses)
            else:cnf.append([])
        H0={(x,t):pool.id(('target',x,t)) for x in range(2,N) for t in leaf}
        for x in range(2,N):exact([H0[x,t] for t in leaf])
        for t in leaf:exact([H0[x,t] for x in range(2,N)])
        for j in (0,1):
            for s,T0 in enumerate(Q[j]):
                M=511
                for x in T0:
                    if x<2 and T[x].bit_count()==7:M&=T[x]
                S=[]
                for i,f in enumerate(F[j]):
                    C=0
                    for u in f:C|=1<<p[u]
                    if C&M!=C:continue
                    if any(x>=2 for x in T0) and not any(t&C==C for t in leaf):continue
                    m=pool.id(('choose',j,s,i));S.append(m)
                    for x in T0:
                        if x>=2:cnf.append([-m,*[H0[x,t] for t in leaf if t&C==C]])
                    b=len(f)
                    if (j,i) not in G:G[j,i]=[set(edge(*e) for e in nx.wheel_graph(b+1).edges),{},b+1+N]
                    H,D,z=G[j,i];Y=set(T0)
                    for (u,v),j0 in zip(E,w):
                        if j0==j and u in Y:
                            assert v in Y;D[b+1+u,b+1+v]=m
                    for x in T0:
                        for t,u in enumerate(f,1):
                            if x<2 and not (T[x]>>p[u])&1:continue
                            q=pool.id(('spoke',j,i,x,t))
                            cnf.append([-q,m]);D[t,b+1+x]=q
                            L[x,p[u]].append(q);V[q]=(j,u,n+x)
                exact(S)
        for i,t in enumerate(T):
            for c in bit(t):exact(L[i,c])
        for x in range(2,N):
            for c in range(9):
                S=L[x,c]
                if len(S)>1:cnf.extend(CardEnc.atmost(S,bound=1,vpool=pool,encoding=EncType.seqcounter).clauses)
                for t in leaf:
                    q=H0[x,t]
                    if t>>c&1:cnf.append([-q,*S])
                    else:cnf.extend([-q,-s] for s in S)
        self.G=G;self.V=V;self.F=cnf.clauses

    def cut(self,j,i,lit,verify=False):
        assert lit and all(type(q)==int and q>0 for q in lit) and len(set(lit))==len(lit)
        L=set(lit)
        if i<0:
            d={q:(u,v) for q,(k,u,v) in self.V.items() if k==j}
            assert L<=d.keys()
            G=self.P[j]|{d[q] for q in L}
        else:
            H,D,N=self.G[j,i]
            assert L<=set(D.values())
            G=H|{e for e,q in D.items() if q in L}
        if verify:
            X=nx.Graph();X.add_edges_from(sorted(G));assert not nx.check_planarity(X)[0]
        F=[-q for q in lit];self.F.append(F);return F

def old(Z,i):
    r=Z['root'];E=[{tuple(e) for e in r[f'edges_part{j}']} for j in (1,2)]
    Q=Z['rotations'][i];assert Q['id']==i
    for j,e in Q['moves']:e=tuple(e);E[j].remove(e);E[1-j].add(e)
    return E,Q['faces']
def model(Z,pal,i,n0,s,h,z):
    E0,F=old(Z,i);p=pal[i];A,B,need,L=z
    assert all(p[u]!=p[v] for G in E0 for u,v in G)
    assert len(L)==n0
    E=[(k,v+2) for v in range(n0) for k in (0,1)]+[(0,1)]
    w=[b for i0,k in enumerate(s) for _ in range(k) for b in (i0//2,i0%2)]+[h]
    assert len(E)==len(w)
    return Model(E0,F,p,E,w,A,B,L)
