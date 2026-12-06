"""Independent finite check of the tight 8-vertex list-budget argument."""
import argparse,collections,itertools as it

def vectors(n,r):
    if n==0:
        if r==0:yield ()
        return
    for i in range(r+1):
        for v in vectors(n-1,r-i):yield (i,*v)

def robust(bounds):
    a=sorted(bounds)
    return all(v>=i+1 for i,v in enumerate(a))

def merge_bounds(e,P,S,r):
    U=set(it.chain.from_iterable(P));assert len(U)==2*len(P)
    return [9-e[i] for i in S if i not in U]+[9-(e[u]+e[v]-r) for u,v in P]

def main():
    stats=collections.Counter();V=tuple(range(8));M=list(it.combinations(V,2))
    # Hall on a proper subset with six possible sizes is bounded solely
    # by degrees. Check all labelled 8-choose-2 edge deficits without
    # relying on a graph isomorphism census.
    for s in range(5):
        for missing in it.combinations(M,s):
            q=[sum(u in e for e in missing) for u in V];rho=4-s
            for used in range(rho+1):
                for z in vectors(8,used):
                    ext=[2+a+b for a,b in zip(q,z)];stats['degree_vectors']+=1
                    # A Hall-deficient p-set requires at least p entries
                    # at the aggregate necessary external contact count.
                    assert all(sum(e>=10-p for e in ext)<p for p in range(1,7))
                    if s<=2:assert sum(e>=3 for e in ext)<7
                    if not s:continue
                    bank=[(L,) for L in missing]+[(L,J) for L,J in it.combinations(missing,2) if set(L).isdisjoint(J)]
                    if min(ext)>=2:
                        # If all 8 forbidden-colour sets share two
                        # colours, one or two merged nonedges suffice.
                        assert any(robust(merge_bounds(ext,P,V,2)) for P in bank)
                        stats['all_eight_common_two']+=1
                    for j in V:
                        S=tuple(u for u in V if u!=j)
                        if any(ext[u]<3 for u in S):continue
                        # If these 7 share three forbidden colours, merge
                        # inside the seven only; omitted list is untouched.
                        assert any(set(it.chain.from_iterable(P))<=set(S) and
                           robust(merge_bounds(ext,P,S,3)+[9-ext[j]]) for P in bank)
                        stats['seven_common_three']+=1
    print(dict(stats))
if __name__=='__main__':main()
