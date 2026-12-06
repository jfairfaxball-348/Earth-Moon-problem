from itertools import product,combinations
from collections import Counter

def edges(w):
    bank=[i for i,a in enumerate(w) for _ in range(a)]
    R={e for e in combinations(range(len(bank)),2)
       if (bank[e[0]]-bank[e[1]])%len(w) in (1,len(w)-1)}
    J={e for e in combinations(range(len(bank)),2)
       if bank[e[0]]==bank[e[1]]}
    assert not any((a,b) in R and (b,c) in R and (a,c) in R for a,b,c in combinations(range(len(bank)),3))
    return bank,R,J

def main():
    D=Counter()
    for w in product(range(3,6),repeat=5):
        n=sum(w)
        if n<19 or any(w[i]+w[i-1]>8 for i in range(5)):continue
        m=sum(w[i]*w[i-1] for i in range(5))
        assert m>4*n-8
        D[m-4*n+8]+=1
    assert D=={1:5,2:5,4:5,8:1}
    B,R,J=edges((4,)*7);assert len(R)==112 and 4*len(B)-8==104
    w=(3,3,5,3,5);B,R,J=edges(w);assert len(R)==69 and len(J)==29
    P=[tuple((s*i+t)%5 for i in range(5)) for s in (1,-1) for t in range(5)
       if all(w[i]==w[(s*i+t)%5] for i in range(5))]
    D={}
    for u,v in sorted(R):
        o=min(tuple(sorted((p[B[u]],p[B[v]]))) for p in P)
        D.setdefault(o,(u,v))
    assert list(D.values())==[(0,3),(0,14),(6,11)]
    rows=[
      ((0,3,11),((1,6),(2,12),(4,13),(5,14),(7,15),(8,16),(9,17),(10,18))),
      ((0,6,14),((1,7),(2,11),(3,12),(4,13),(5,15),(8,16),(9,17),(10,18))),
      ((0,6,11),((1,7),(2,12),(3,13),(4,14),(5,15),(8,16),(9,17),(10,18))),
    ]
    assert not any(set(combinations(x,2)).isdisjoint(R|J) for x in combinations(range(19),3))
    for e,(t,M) in zip(D.values(),rows):
        assert sorted(v for q in (t,*M) for v in q)==list(range(19))
        assert all(set(combinations(q,2)).isdisjoint((R|J)-{e}) for q in (t,*M))
    print('C5 gaps 1,2,4,8; C7 gap 8; all three deleted-edge nine palettes verified.')
if __name__=='__main__':main()
