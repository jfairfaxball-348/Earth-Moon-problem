"""Proof-producing fixed-face bowtie trials; every actual target must be listed."""
import argparse,collections,gzip,itertools,json,time
from pathlib import Path
import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool,CNF
BOW=((0,1),(0,2),(1,2),(0,3),(0,4),(3,4))
def edge(x,y):return min(x,y),max(x,y)
def bit(x):return [i for i in range(9) if x>>i&1]
def read(p):return json.loads(gzip.decompress(Path(p).read_bytes()) if str(p).endswith('.gz') else Path(p).read_text())

class Model:
    def __init__(self,E0,F,p,w,T):
        n=38;N=len(T);assert N==5
        P=[set(x) for x in E0]
        for (u,v),j in zip(BOW,w):P[j].add((n+u,n+v))
        self.P=P
        Q=[]
        for j in (0,1):
            X=nx.Graph();X.add_nodes_from(range(N));X.add_edges_from((u,v) for (u,v),k in zip(BOW,w) if j==k)
            Q.append(tuple(sorted(tuple(sorted(A)) for A in nx.connected_components(X))))
        pool=IDPool();cnf=CNF();G={};V={};L=collections.defaultdict(list)
        def exact(A):
            if A:cnf.extend(CardEnc.equals(A,bound=1,vpool=pool,encoding=EncType.seqcounter).clauses)
            else:cnf.append([])
        for j in (0,1):
            for s,T0 in enumerate(Q[j]):
                M=511
                for x in T0:
                    if T[x].bit_count()==7:M&=T[x]
                S=[]
                for i,f in enumerate(F[j]):
                    C=0
                    for u in f:C|=1<<p[u]
                    if C&M!=C:continue
                    m=pool.id(('choose',j,s,i));S.append(m)
                    b=len(f)
                    if (j,i) not in G:G[j,i]=[set(edge(*e) for e in nx.wheel_graph(b+1).edges),{},b+1+N]
                    H,D,z=G[j,i];Y=set(T0)
                    for (u,v),j0 in zip(BOW,w):
                        if j0==j and u in Y:
                            assert v in Y;D[b+1+u,b+1+v]=m
                    for x in T0:
                        for t,u in enumerate(f,1):
                            if not (T[x]>>p[u])&1:continue
                            q=pool.id(('spoke',j,i,x,t))
                            cnf.append([-q,m]);D[t,b+1+x]=q
                            L[x,p[u]].append(q);V[q]=(j,u,n+x)
                exact(S)
        for i,t in enumerate(T):
            for c in bit(t):exact(L[i,c])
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
def model(Z,pal,i,w,d,f):
    E,F=old(Z,i);p=pal[i]
    assert all(p[u]!=p[v] for G in E for u,v in G)
    assert d.bit_count()==f.bit_count()==7
    return Model(E,F,p,w,(d&f,d,d,f,f))
