"""Check planar rotations and elementary exact spare-palette relations."""
from itertools import combinations, permutations, product
from pathlib import Path
import json
from rotation_replay import verify_pages

ROOT=Path(__file__).parent


def K(S):
    return set(combinations(sorted(S),2))


def good(w, E, n):
    assert len(w)==n and all(w[u]!=w[v] for u,v in E)


def pattern(w,B):
    out={}
    miss=[]
    for b in B:
        c, = set(range(9)) - {w[u] for u in b}
        miss.append(out.setdefault(c,len(out)))
    return ''.join(map(str,miss))


def ring(d):
    E = set.union(*verify_pages(d))
    k,a,b = d['kind']
    C = set(d['common'])
    G = list(map(set,d['groups']))
    B = list(map(set,d['banks']))
    n = d['n']
    assert [len(g) for g in G] == [a,b,a,b] and len(C) == k and k+a+b == 8
    assert C | set.union(*G) == set(range(n)) and k+2*(a+b) == n
    assert all(not x&y for x,y in combinations([C]+G,2))
    assert B == [C | G[i] | G[(i+1)%4] for i in range(4)]
    assert E == set.union(*(K(u)for u in B))
    w = d['word9']
    good(w,E,n)
    assert set(w) == set(range(8))
    O = {pattern(w,B)}
    for g in G[:2]:
        q = w[:]
        q[min(g)] = 8
        good(q,E,n)
        O.add(pattern(q,B))
    assert O == {'0000','0011','0110'}
    print(f'{n}/{len(E)}: rank eight, alternating bank overlap {k+a}/{k+b}, exact spare partitions {sorted(O)}')


def gate(d):
    E = set.union(*verify_pages(d))
    n=d['n']
    A,B=map(set,d['banks'])
    S = set(d['guard'])
    assert len(A)==len(B)==8 and A&B==S and A|B==set(range(n))
    R,T=sorted(A-S),sorted(B-S)
    H={tuple(a)for a in d['missing']}
    assert not (H-E)^H and E==K(range(n))-H
    assert all(a in R and b in T for a,b in H)
    assert [p for p in permutations(T) if all((a,b) in H for a,b in zip(R,p))]==[tuple(T)]
    w=d['word8']
    good(w,E,n)
    assert set(w)==set(range(8))
    for p,z in d['modes'].items():
        good(z,E,n)
        assert (pattern(z,[A,B])=='00')==bool(int(p))
        w0=[(a,b)for a,b in product(R,T)if z[a]==z[b]]
        assert len(w0)==len(R)-(not int(p)) and set(w0)<=H
        if int(p):
            assert w0==list(zip(R,T))
    print(f'{n}/{len(E)}: rank eight, unique full equality matching, both spare states replayed')


if __name__=='__main__':
    A=json.loads((ROOT/'charts.json').read_text())
    for r in A['squares']:
        ring(r)
    for r in A['gates']:
        gate(r)
