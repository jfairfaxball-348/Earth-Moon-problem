"""Reconstruct both literal pages using independently checked component gluing."""
import gzip,json,collections
from pathlib import Path
import networkx as nx
D=Path(__file__).resolve().parent

def pages(z):return [{tuple(e) for e in z[f'edges_part{i}']} for i in (1,2)]
def graph(n,E):
    G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(sorted(E));return G
def core(G):
    while len(G):
        W=[u for u,d in G.degree() if d<9]
        if not W:return len(G)
        G.remove_nodes_from(W)
    return 0

class Parts:
    def __init__(self,n):self.p=list(range(n))
    def root(self,u):
        if self.p[u]!=u:self.p[u]=self.root(self.p[u])
        return self.p[u]
    def join(self,u,v):
        x,y=self.root(u),self.root(v)
        if x==y:return False
        # Reproduce the builder's canonical representatives (by size,
        # stable first root on ties) for the public numbered vertex list.
        if self.s[x]<self.s[y]:x,y=y,x
        self.p[y]=x;self.s[x]+=self.s[y]
        return True
    def init(self):
        self.s=[1]*len(self.p)
        return self

def main():
    z=json.loads(gzip.decompress((D/'assembly.json.gz').read_bytes()))
    meta=z['graft'];L=meta['tiles']
    data={f:json.loads((D/f).read_text()) for f in set(L)}
    n0=sum(data[f]['n'] for f in L);W=[Parts(n0).init(),Parts(n0).init()];Z=Parts(n0).init()
    A=Parts(len(L)).init();owner={};tiles=[];seen=0
    for i,f in enumerate(L):
        q=data[f];n=q['n'];P=pages(q);s=meta['swaps'][i]
        assert meta['shifts'][i]==seen;tiles.append((seen,n,P,s))
        owner.update({u:{i} for u in range(seen,seen+n)})
        assert not(P[0]&P[1])
        for j in (0,1):
            G=graph(n,P[j^s]);assert nx.check_planarity(G)[0]
            for K in nx.connected_components(G):
                u=min(K)
                for v in K-{u}:W[j].join(seen+u,seen+v)
        seen+=n
    cycles=0
    for u,v in meta['vertex_identifications']:
        a,b=Z.root(u),Z.root(v)
        assert a!=b and not owner[a]&owner[b]
        l,r=min(owner[a]),min(owner[b])
        cycles+=not A.join(l,r)
        part=owner[a]|owner[b]
        assert all(U.join(u,v) for U in W)
        assert Z.join(u,v);owner[Z.root(u)]=part
    assert cycles==meta['outer_cycles']>0
    S=sorted({Z.root(u) for u in range(n0)});I={u:i for i,u in enumerate(S)}
    M=[I[Z.root(u)] for u in range(n0)];assert len(S)==z['n'];n=len(S)
    P=[set(),set()]
    for off,n1,Q,s in tiles:
        for j in (0,1):
            P[j]|={tuple(sorted((M[off+u],M[off+v]))) for u,v in Q[j^s]}
    P[1]-=P[0]
    for e,j in z['new_edges']:
        u,v=e;assert (u,v) not in P[0]|P[1] and u<v;P[j].add((u,v))
    assert P==pages(z) and not(P[0]&P[1])
    assert all(nx.check_planarity(graph(n,E))[0] for E in P)
    c=z['colouring9'];E=P[0]|P[1]
    assert len(c)==n and all(0<=x<9 for x in c) and all(u!=v and c[u]!=c[v] for u,v in E)
    print('verified',n,'vertices',len(E),'edges',len(P[0]),len(P[1]),'tiles',len(tiles),'cycles',cycles,'9-core',core(graph(n,E)))
if __name__=='__main__':main()
