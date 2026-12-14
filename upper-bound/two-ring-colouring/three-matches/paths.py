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

from itertools import permutations
def main():
    found = Counter()
    for line in Path('cores.txt').read_text().splitlines():
        p,*M=map(int,line.split())
        n=10+p
        assert len(M)==2*p+1
        N={e for e in allpairs(len(M)) if M[e[0]] & (1<<e[1])}
        E=allpairs(n)-N
        slack=6*n-9-len(E)
        assert 0<=slack<=2
        found[n,len(E)]+=1
        count=Counter()
        for path in permutations(range(n),4):
            if path[0]>path[-1]:
                continue
            holes={pair(x,y) for x,y in zip(path,path[1:])}
            if not holes<=E:
                continue
            for t in range(slack+1):
                for extra in combinations(sorted(N),t):
                    Q=(N-set(extra))|holes
                    if can_merge(n,Q,path):
                        count['colourable']+=1
                    else:
                        assert has_K9(n,Q)
                        count['K9']+=1
        print('F',n,len(E),'extensions',sum(count.values()),dict(count))
    assert found=={(12,61):1,(13,68):1,(13,69):1}
if __name__=='__main__':
    main()
