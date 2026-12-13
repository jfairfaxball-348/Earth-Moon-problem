"""Exact color replay for split-pole appearances and actual four-pole scaffolds."""
from itertools import combinations,product
from pathlib import Path
import json
from colorproof import decision
from rotation import sheet
P=Path(__file__).parent
def e(a,b):return tuple(sorted((a,b)))
def K(S):return set(combinations(sorted(S),2))
def edges(d):
    E=set(map(tuple,d['edges']));assert len(E)==len(d['edges']) and all(0<=u<v<d['n']for u,v in E)
    return E
def join(A,B):return {e(u,v)for u,v in product(A,B)}
def word(E,n,w,k):
    assert len(w)==n and len(set(w))==k and all(w[u]!=w[v]for u,v in E)
def replay():
    A=json.loads((P/'alternating.json').read_text())
    for d in A:
        n=d['n'];E=edges(d);H=d['hub_roles'];B=d['base'];U=d['arms'];G=d['base_groups'];r=len(B);q=d['q']
        assert H==[[0,2],[1]] and len(U)==r==3*q+1 and len(G)==q
        assert E&K([0,1,2])=={(0,1),(1,2)}
        assert sorted(sum(B,[])+sum(U,[])+[0,1,2])==list(range(n))
        assert sorted(sum(G,[]))==sorted(sum(B,[]))
        assert all(K(W)<=E for W in G)
        assert sorted(map(len,G))==[6]*(q-2)+[7,7]
        assert all(K(W)<=E and len(W)==2 for W in B)
        for i,(C,V,S)in enumerate(zip(U,B,d['hub_pass'])):
            assert set(S)==({0,1}if i%2==0 else {1,2})
            assert join(C,V+S)<=E
            M={u:x for x,u in enumerate(sorted(C))}
            Q={e(M[u],M[v])for u,v in E if u in M and v in M}
            assert decision(len(C),Q,5)[0]is None
            assert decision(len(C),Q,6)[0]is not None
        assert 7*r+2*q<8*r and 6*r+(3*q+r)==8*r-1
        word(E,n,d['word10'],10)
        print('alternating clustered exact ten:',n,len(E),q,r,'strict in both hub modes')
    X=json.loads((P/'native.json').read_text())
    for d in X:
        n=d['n'];E=edges(d);H=set(map(tuple,d['actual_hub_edges']));assert len(H)==4
        A=[set(map(tuple,S))for S in d['pages']]
        assert not A[0]&A[1] and A[0]|A[1]==E
        for a,R in zip(A,d['rot']):sheet(n,a,R)
        assert H=={(0,1),(1,2),(2,3),(0,3)}
        C=H.copy()
        for U,B,F in zip(d['arms'],d['base'],d['heard']):
            assert tuple(F) in H and len(U)==6 and len(B)==2
            C|=K(U)|K(B)|join(U,B+F)
        assert C==E
        word(E,n,d['word8'],8)
        print('native four-pole scaffold, exact eight:',n,len(E),*(len(p)for p in A))
if __name__=='__main__':replay()
