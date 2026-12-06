"""Independent arithmetic controls and the three minimal-edge Ore factors."""
from fractions import Fraction
import itertools as it

def edges(k):
    return k*(k-1)//2

def lower(k,n):
    x=(k+1)*(k-2)*n-k*(k-3)
    d=2*(k-1)
    return (x+d-1)//d

def join_old(n,u,H):
    return edges(u)+u*(n-u)+H

def control_split(d):
    H=set(it.combinations(range(7),2))-{(0,1)}
    H|=set(it.combinations(range(7,13),2))
    H|={(0,x) if x<7+d else (1,x) for x in range(7,13)}
    assert len(H)==41
    assert not any(set(it.combinations(S,2)).isdisjoint(H) for S in it.combinations(range(13),3))
    V=set(range(13,16))
    G=H|{(x,y) for x in range(13) for y in V}|{(13,15),(14,15)}
    assert len(G)==82 and 6*16-12-len(G)==2

def F(a,b):
    A=range(6);B=range(6,12)
    return (set(it.combinations(A,2))|set(it.combinations(B,2))
            |set(it.product(range(a),range(6,6+b)))
            |{(v,12) for v in (*range(a,6),*range(6+b,12))})

def controls():
    cnt={}
    for a,b in ((1,1),(1,2),(1,3),(2,2),(2,3)):
        E=F(a,b);m=len(E)
        assert m==41+(a-1)*(b-1)
        assert set(it.combinations(range(6),2))<=E
        assert set(it.combinations(range(6,12),2))<=E
        assert not any(set(it.combinations(S,2)).isdisjoint(E) for S in it.combinations(range(13),3))
        if m==41:assert sum(12 in e for e in E)>=8
        cnt[m]=cnt.get(m,0)+1
    assert cnt=={41:3,42:1,43:1}

def main():
    assert lower(6,12)==32 and lower(7,13)==41 and lower(5,9)==19
    M={0:3*5+3*25,1:join_old(15,1,min(49+2*11,45+5+lower(5,9))),
       2:join_old(15,2,40+5+12),3:join_old(15,3,35+12)}
    assert M=={0:90,1:83,2:84,3:86}
    assert all(m+14-84>Fraction(3*(15-u),7) for u,m in M.items())
    assert 6*16-12-(join_old(15,3,32)+14)==-1
    assert 6*16-12-(join_old(15,2,44)+14)==-1
    assert 6*16-12-(join_old(15,2,45)+14)==-2
    assert min(4*t-e for t in (2,3) for e in range(edges(t)+1))==7
    for d in (1,2,3):control_split(d)
    controls()
    print('Gallai split budgets, two refund ceilings, and three 16-label Ore controls verified')
if __name__=='__main__':main()
