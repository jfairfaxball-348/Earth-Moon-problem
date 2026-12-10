"""Independent pure replay of native marker-preserving tail growth."""
import itertools as I,json
from functools import lru_cache
from pathlib import Path
from rotation_replay import verify_pages,edge

def ind(A,S,k):
    if not k:
        yield 0;return
    while S.bit_count()>=k:
        z=S&-S;S^=z;u=z.bit_length()-1
        for w in ind(A,S&~A[u],k-1):yield w|z
def word(W,n,E):
    return len(W)==n and all(0<=x<9 for x in W) and all(W[a]!=W[b]for a,b in E)

def verify(d):
    n=d['n'];E=verify_pages(d);M=set(d['marks'])
    assert len(M)==17 and n>=38 and M<=set(range(n))
    A=[0]*n
    for a,b in E:A[a]|=1<<b;A[b]|=1<<a
    assert min(x.bit_count()for x in A)>=9 and word(d['word9'],n,E)
    m=sum(1<<u for u in M);U=((1<<n)-1)^m
    assert next(ind(A,m,3),None)is None
    @lru_cache(None)
    def perfect(p):
        if not p:return True
        if p.bit_count()%2:return False
        q=p&-p;p^=q;u=q.bit_length()-1;x=p&~A[u]
        while x:
            v=x&-x;x^=v
            if perfect(p^v):return True
        return False
    # Check every singleton/pair usable in a near-perfect complement matching.
    for u in sorted(M):
        if perfect(m^(1<<u)):
            assert next(ind(A,U&~A[u],4),None)is None
    for a,b in I.combinations(sorted(M),2):
        if (a,b)in E:continue
        W=M-{a,b}
        if any(perfect(m^(1<<a)^(1<<b)^(1<<t))for t in W):
            assert next(ind(A,U&~(A[a]|A[b]),4),None)is None
    # A full independent local signature uses 27 exterior occurrences.
    # Distinct local classes are allowed to overlap on the exterior.
    C=[set(v)for v in d['capacity_words']]
    assert len(C)==9 and sorted(len(c&M)for c in C)==[1]+[2]*8
    assert set.union(*(c&M for c in C))==M
    assert all(c<=set(range(n))and not any(g in E for g in I.combinations(sorted(c),2))for c in C)
    assert all(len(c-M)==3 for c in C)
    if d.get('reserve'):
        r=tuple(d['reserve'])
        assert r in set(map(tuple,d['pages'][d['reserve_owner']]))and not set(r)<=M
        w=d.get('before')
        if w is not None:assert word(w,n,E-{r})and w[r[0]]==w[r[1]]
    print('verified native tail',n,list(map(len,d['pages'])),'outside',n-17,'matching capacity exactly 27')
    return {g for g in E if set(g)<=M},M
if __name__=='__main__':
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for family,Q in D.items():
        P,M=verify(Q[0]);old=Q[0]['n']
        for d in Q[1:]:
            R,U=verify(d);assert R==P and U==M and d['n']==old+1;old+=1
    from fractions import Fraction
    for d in json.loads(Path(__file__).with_name('balance.json').read_text()):
        E=verify_pages(d);M=set(d['marks']);U=set(range(d['n']))-M
        verify(d)
        mass=Fraction();coverage={v:Fraction()for v in U}
        for p,q,rows in d['cover_balance']:
            w=Fraction(p,q);assert w>0;mass+=w
            C=[set(c) for c in rows]
            assert len(C)==9 and sorted(len(c&M)for c in C)==[1]+[2]*8
            assert set.union(*(c&M for c in C))==M
            for c in C:
                assert c<=M|U and len(c-M)==3
                assert all(e not in E for e in I.combinations(sorted(c),2))
                for v in c-M:coverage[v]+=w
        assert mass==1 and all(w==Fraction(9,7)for w in coverage.values())
        print('verified exact weighted-room balance',d['source'],mass,sorted(set(coverage.values())))
