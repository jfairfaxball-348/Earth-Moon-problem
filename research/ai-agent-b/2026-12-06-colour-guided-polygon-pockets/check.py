"""Audit pocket faces and a literal rebuilding of both selected planar pages."""
import collections,itertools,json
from pathlib import Path
import networkx as nx
from pysat.solvers import Solver
from pysat.formula import IDPool
from pysat.card import CardEnc,EncType
from pockets import fills,edge,adj,nine_core_size,whole_faces
from port_relations import relation,all_partitions
D=Path(__file__).resolve().parent
def pages(z):return [{tuple(e) for e in z[f'edges_part{j}']} for j in (1,2)]
def cycle(W):return {edge(u,v) for u,v in zip(W,W[1:]+W[:1])}
def main():
    z=json.loads((D/'control.json').read_text());n=z['n'];P=pages(z['parent']);Q=pages(z);X=z['pockets']
    assert not(P[0]&P[1]) and not(Q[0]&Q[1])
    assert all(nx.check_planarity(nx.Graph(sorted(E)))[0] for E in (*P,*Q))
    B=[[cycle(tuple(W)) for W in whole_faces(n,E)] for E in P]
    used=[set(),set()];F=[E.copy() for E in P];P0=[]
    for j,U,I0 in X:
        I={tuple(e) for e in I0};C=cycle(tuple(U))
        J={i for i,W in enumerate(B[j]) if W&I}
        if not I:J={i for i,W in enumerate(B[j]) if W==C};assert len(J)==1
        assert J and not J&used[j];used[j]|=J
        K=collections.Counter(e for i in J for e in B[j][i])
        assert {e for e,d in K.items() if d==2}==I
        assert {e for e,d in K.items() if d==1}==C and max(K.values())<=2
        F[j]-=I;P0.append((j,tuple(U),I))
    assert F==[{tuple(e) for e in T} for T in z['fixed_pages']]
    assert all(a<=b for a,b in zip(F,Q));E=[b-a for a,b in zip(F,Q)]
    V=IDPool();D0=[];R=collections.defaultdict(list);opts={}
    for i,(j,U,I) in enumerate(P0):
        A=[]
        for f in {frozenset(H) for H in [*fills(U),I] if H<=E[j]}:
            v=V.id((i,tuple(sorted(f))));A.append(v);opts[v]=(j,f)
            for e in f:R[j,e].append(v)
        assert A
        D0.extend(CardEnc.equals(A,bound=1,vpool=V,encoding=EncType.seqcounter).clauses)
    for j,S in enumerate(E):
        for e in S:
            assert R[j,e]
            D0.extend(CardEnc.equals(R[j,e],bound=1,vpool=V,encoding=EncType.seqcounter).clauses)
    with Solver(name='cadical195',bootstrap_with=D0) as s:
        assert s.solve()
        for v in s.get_model():
            if v in opts:j,f=opts[v];F[j]|=f
    assert F==Q
    U=Q[0]|Q[1];c=z['colouring9']
    assert len(c)==n and all(0<=x<9 for x in c) and all(c[u]!=c[v] for u,v in U)
    print('verified',n,len(U),len(Q[0]),len(Q[1]),'pockets',len(P0),'9-core',nine_core_size(adj(n,U)),
          'new edges',len(U-(P[0]|P[1])))
    J=(26,29,28,27,32,31,35)
    for E,k in ((P[0]|P[1],8),(U,10)):
        patterns,done=relation(n,E,J)
        F={(i,j) for i,j in itertools.combinations(range(len(J)),2) if edge(J[i],J[j]) in E}
        assert done and len(patterns)==len(all_partitions(len(J),F))==k
        print('exact seam relations',k,'of',k)

if __name__=='__main__':main()
