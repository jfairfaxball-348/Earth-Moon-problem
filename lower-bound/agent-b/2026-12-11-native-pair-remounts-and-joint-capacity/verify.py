"""Independent rotations, exact alpha, proper eight-colour words and mode screens."""
import functools,json
from pathlib import Path
from rotation_replay import verify_pages
from deficiency import W,options
def independence(n,F):
    U=(1<<n)-1;A=[U^(1<<i)for i in range(n)]
    for u,v in F:A[u]&=~(1<<v);A[v]&=~(1<<u)
    @functools.lru_cache(None)
    def f(M):
        if not M:return 0
        v=M&-M;M^=v;i=v.bit_length()-1
        return max(f(M),1+f(M&A[i]))
    return f(U)
def main():
    P=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for d,(n,m,k) in zip(P,[(30,135,10),(31,145,13)],strict=True):
        F=verify_pages(d);assert d['n']==n and len(F)==m
        assert independence(n,F)==4
        w=d['word8'];assert len(w)==n and all(0<=u<8 for u in w)
        assert all(w[u]!=w[v]for u,v in F)
        A=[{v}for v in range(n)]
        for u,v in F:A[u].add(v);A[v].add(u)
        assert len({frozenset(s)for s in A})==k
        assert ((d['old_site'],n-1) in F)==d['replacement_pair_adjacent']
        print(n,m,'both rotations, exact eighth rank, independence four, twin quotient size',k)
    for w in W:
        Q,P=options(w,True);assert len(Q)==30
        slack=4*sum(w)-8-sum(w[i]*w[(i+1)%9]for i in range(9))
        for cost,(u,v,_),hit in P:
            assert hit
            assert (u-v)%9 not in (2,7) and cost>slack
        print(w,'all 30 nine-colour quotient-mode pair counts survive separate matching screens')
if __name__=='__main__':main()
