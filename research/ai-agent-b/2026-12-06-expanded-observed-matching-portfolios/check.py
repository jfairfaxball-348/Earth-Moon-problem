"""Replay the finite palette cover for the observed matching catalogue."""
import functools,gzip,json,sys
from pathlib import Path
def positions(m):
    while m:
        a=m&-m;m-=a;yield a.bit_length()-1
def main():
    q=json.loads(gzip.decompress(Path(sys.argv[1]).read_bytes()))
    z=json.loads(gzip.decompress(Path(sys.argv[2]).read_bytes()))['root']
    n=z['n'];G={tuple(e) for j in (1,2) for e in z[f'edges_part{j}']}
    assert n==38 and len(G)==193 and 6*n-12-len(G)==23
    P=[tuple(c) for c in q['palettes']];R=[tuple(w) for w in q['motifs']]
    assert len(P)==len(set(P))==388 and len(R)==len(set(R))==1679
    assert all(len(c)==n and set(c)<=set(range(9)) and all(c[u]!=c[v] for u,v in G) for c in P)
    singles={M[0] for M in R if len(M)==1}
    assert all(0<w<1<<n for M in R for w in M)
    for M in R:
        assert len(M) in (1,2)
        if len(M)==1:assert M[0].bit_count()>=9
        else:
            assert min(w.bit_count() for w in M)>=8
            assert all(w in singles for w in M if w.bit_count()>=9)
    B=[]
    for M in R:
        z=0;N=[list(positions(w)) for w in M]
        for i,c in enumerate(P):
            A=[set(range(9))-{c[u] for u in L} for L in N]
            if not all(A) or (len(A)==2 and len(A[0]|A[1])<2):z|=1<<i
        if z:B.append((z,3 if len(M)==1 else 5))
    best={}
    for m,d in B:best[m]=min(d,best.get(m,d))
    H=[]
    for m,d in sorted(best.items(),key=lambda p:(p[1],-p[0].bit_count(),p[0])):
        if not any(m&k==m and w<=d for k,w in H):H.append((m,d))
    K=[[q for q in H if q[0]>>j&1] for j in range(len(P))]
    @functools.lru_cache(None)
    def can_cover(m,budget):
        if not m:return True
        if budget<3:return False
        L=min(((M,d) for M,d in [([q for q in K[j] if q[1]<=budget],j)
                  for j in positions(m)]),key=lambda t:len(t[0]))[0]
        return any(can_cover(m&~u,budget-d) for u,d in L)
    assert not can_cover((1<<len(P))-1,23)
    print('verified',len(R),'motifs;',len(P),'old palettes;',len(H),'maximal block profiles')
if __name__=='__main__':main()
