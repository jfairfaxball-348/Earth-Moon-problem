"""Check every retained critical core, testing pairs and possible extra edges."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
if not __debug__:
    raise SystemExit("Enable assertions")

def pair(i,j):
    return (i,j) if i<j else (j,i)

def allpairs(n):
    return set(combinations(range(n),2))

def can_merge(n, missing, endpoints):
    # Quotient vertices are blocks of the forced equality partition.
    a,b,c,d = endpoints
    groups = [(a,b),(c,d)] + [(i,) for i in range(n) if i not in endpoints]
    # The complement of the quotient. A colour may be shared only when
    # every cross pair was absent in the original graph.
    r=len(groups)
    adj=[0]*r
    for i,j in combinations(range(r),2):
        if all(pair(u,v) in missing for u in groups[i] for v in groups[j]):
            adj[i]|=1<<j
            adj[j]|=1<<i
    def cover(mask,k):
        if mask.bit_count()<=k:
            return True
        if not k:
            return False
        v=(mask&-mask).bit_length()-1
        rest=mask^(1<<v)
        choices=adj[v]&rest
        b=choices
        while b:
            t=b
            while t:
                j=(t&-t).bit_length()-1
                if (b&adj[j]) != b^(1<<j):
                    break
                t&=t-1
            else:
                if cover(rest^b,k-1):
                    return True
            b=(b-1)&choices
        return cover(rest,k-1)
    return cover((1<<r)-1,9)

def has_K9(n,missing):
    # Find a vertex cover of size <= n-9 in the complement.
    def cover(E,k):
        if not E:
            return True
        if k==0:
            return False
        return any(cover([f for f in E if x not in f],k-1) for x in E[0])
    return cover(sorted(missing),n-9)

def check_single(n,E):
    # E is the complement. The only possible single-edge cases have
    # a prescribed shape. All others exceed the edge cap or contain K9.
    edges=allpairs(n)-E
    if len(edges)-1>6*n-12:
        return
    if n==12:
        assert len(E)==5 and all(sum(i in e for e in E)==2 for i in range(5))
        assert all(max(e)<5 for e in E)
        universal=set(range(5,12))
    elif n==15:
        assert len(E)==26
        universal=set(range(11,15))
        A,B={0,1,7,8,9,10},{2,3,4,5,6}
        assert E & set(combinations(sorted(A),2))=={(0,1)}
        assert not (E & set(combinations(sorted(B),2)))
        assert all(pair(i,j) in E for i in A-{0,1} for j in B)
        assert all(sum((i,j) in E for i in [0,1])==1 for j in B)
        assert all(any((i,j) in E for j in B) for i in [0,1])
    else:
        raise AssertionError(n)
    assert not any(set(e)&universal for e in E)
    for e in edges:
        assert set(e)<=universal or has_K9(n,E|{e})

def check_two(n,E):
    # Undo the two inserted independent edges of the critical graph.
    # Allow all possible original edges on its vertex set up to the cap.
    edges=allpairs(n)-E
    slack=6*n-12-(len(edges)-2)
    assert 0<=slack<=1
    counts=Counter()
    for a,b in combinations(sorted(edges),2):
        if set(a)&set(b):
            continue
        for extra in ([None]+sorted(E) if slack else [None]):
            missing=E-{extra}
            # For the quotient, a and b are within blocks and never queried.
            if can_merge(n,missing,a+b):
                counts['nine']+=1
            else:
                assert has_K9(n,missing|{a,b}), (n,missing,a,b)
                counts['K9']+=1
    return counts

def main():
    results={}
    tally=Counter()
    for line in Path('cores.txt').read_text().splitlines():
        p,*rows=map(int,line.split())
        n=10+p
        assert len(rows)==2*p+1
        E={e for e in combinations(range(len(rows)),2) if rows[e[0]]&(1<<e[1])}
        assert [sum(1<<j for j in range(len(rows)) if pair(i,j) in E)
                for i in range(len(rows))]==rows
        key=n,n*(n-1)//2-len(E)
        tally[key]+=1
        check_single(n,E)
        results.setdefault(key,Counter()).update(check_two(n,E))
    assert tally=={(12,61):1,(13,68):1,(14,74):2,(15,79):2,(15,80):6}
    for key,c in sorted(results.items()):
        print(key,'cases',sum(c.values()),'admit both equalities',c['nine'],'K9 needed',c['K9'])
if __name__=='__main__':
    main()
