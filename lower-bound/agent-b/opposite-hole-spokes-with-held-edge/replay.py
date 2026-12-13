"""Pure Python replay of the shared-name multi-probe plates."""
import itertools as I
import json
from pathlib import Path

def edge(a,b):
    assert a!=b
    return tuple(sorted((a,b)))

def geom(d):
    n=d['n']; E=list(map(tuple,d['edges']))
    assert len(E)==len(set(E)) and all(0<=u<v<n for u,v in E)
    P=[set(map(tuple,p)) for p in d['pages']]
    assert len(P)==2 and P[0]|P[1]==set(E) and not P[0]&P[1]
    assert len(d['rot'])==2
    for Q,R in zip(P,d['rot']):
        arcs={(u,v) for u,v in Q}|{(v,u) for u,v in Q}
        assert len(R)==n and all(len(x)==len(set(x)) for x in R)
        assert {(u,v) for u,row in enumerate(R) for v in row}==arcs
        left=set(range(n))
        while left:
            u=left.pop(); V=[u]
            for v in V:
                for w in R[v]:
                    if w in left:
                        left.remove(w);V.append(w)
            U={x for x in arcs if x[0] in V}; m=len(U)//2; f=0
            while U:
                s=z=next(iter(U)); f+=1
                while z in U:
                    U.remove(z)
                    a,b=z; z=b,R[b][R[b].index(a)-1]
                assert z==s
            if m:
                assert len(V)-m+f==2
    return set(E)

def word(E,n,k,w):
    assert len(w)==n and set(w)==set(range(k))
    assert all(w[u]!=w[v] for u,v in E)

def verify(d):
    E=geom(d);n=d['n'];B=d['bank'];P=d['heads'];A=d['names'][0]
    C=d['fixed'];Z=d['z'];R=[x for x in Z if x not in C];q=d['partial']
    H1,H2=map(list,d['odd_cycles']);a,b=d['holes']
    assert sorted(B+Z+P+A)==list(range(n))
    assert d['names']==[A]*len(P) and len(B)+len(C)==5 and q in P
    assert all(edge(u,v) in E for u,v in I.combinations(B+C,2))
    assert all(edge(u,v) in E for u,v in I.product(B+C,R))
    assert a in H1 and b not in H1 and b in H2 and a not in H2 and edge(a,b) in E
    for L in [H1,H2]:
        assert len(set(L))==len(L) and len(L)%2==1 and len(L)>=3 and set(L)<=set(R)
        assert all(edge(u,v) in E for u,v in zip(L,L[1:]+L[:1]))
    assert all(edge(u,v) in E for u,v in I.product(B,A))
    assert all(edge(u,v) in E for u,v in I.combinations(A,2))
    assert all(edge(u,v) in E for u,v in I.product(set(P)-{q},Z))
    assert {z for z in Z if edge(q,z) not in E}=={a,b}
    # B and C use five disjoint hues. Every matched hue avoids B and C.
    # If two different hues appear on matched heads, at least one is
    # a complete head (unless all matched heads choose the single partial q).
    # If both are complete, those hues are both excluded from R, leaving two
    # hues for an odd cycle. If one is q, q's hue can appear in R only at a,b.
    # Each written odd cycle forces it at its own exceptional vertex, but
    # a,b are actually adjacent. Thus all matches use the same name hue.
    H={e for e in E if all(a in P for a in e)}
    available=set()
    for s in range(len(P)+1):
        for X in I.combinations(P,s):
            if any(edge(a,b) in H for a,b in I.combinations(X,2)):
                continue
            for a in A if X else [None]:
                available.add(tuple((q,a) for q in X))
    seen=set()
    for X,w in d['modes']:
        X=tuple(map(tuple,X)); word(E,n,9,w)
        assert X==tuple((p,a) for p in P for a in A if w[p]==w[a])
        seen.add(X)
    assert seen==available
    word(E,n,8,d['word8'])
    assert 'chord_anchor' in d
    aperture={edge(q,x)for x in d['holes']};p,_,r=P
    hold=edge(p,r);assert hold not in E and not aperture&E
    S=set()
    for m in d['mounts']:
        ee=geom(m)
        assert m['n']==n and tuple(m['held'])==hold
        add={edge(u,v) for h,u,v in m['added']}
        assert add <= aperture|{hold} and len(add)==len(m['added'])
        assert ee==E|add
        old=[set(map(tuple,x)) for x in d['pages']]
        new=[set(map(tuple,x)) for x in m['pages']]
        for h,u,v in m['added']:
            assert h in (0,1) and edge(u,v) in new[h]
        assert all(old[h]<=new[h] for h in (0,1))
        S.add(frozenset(add))
    assert frozenset(aperture) in S and frozenset({hold}) in S
    print(n,len(E),len(available),max(map(len,available)), len(d['mounts']))


if __name__=='__main__':
    for chart in json.loads(Path(__file__).with_name('graph.json').read_text()):
        verify(chart)
