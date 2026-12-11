"""Literal verification of two donor couplings, no SAT packages required."""
import functools,itertools,json
from pathlib import Path
from rotation_replay import verify_pages
def alpha(S,F):
    L=sorted(S);I={v:i for i,v in enumerate(L)};C=(1<<len(L))-1
    A=[C^(1<<i)for i in range(len(L))]
    for u,v in F:
        if u in I and v in I:
            a,b=I[u],I[v];A[a]&=~(1<<b);A[b]&=~(1<<a)
    @functools.lru_cache(None)
    def f(M):
        if not M:return 0
        v=M&-M;M^=v;i=v.bit_length()-1
        return max(f(M),1+f(M&A[i]))
    return f(C)
def main():
    A=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for d,(n,m) in zip(A,[(34,170),(29,149)],strict=True):
        F=verify_pages(d);assert d['n']==n and len(F)==m
        w=d['word9'];assert len(w)==n and all(0<=i<9 for i in w) and all(w[u]!=w[v]for u,v in F)
        assert alpha(range(n),F)==4
        if n==34:
            G={e for e in F if e[0]<17<=e[1]}
            assert G=={tuple(e)for e in d['bridge']} and len(G)==4
            assert alpha(range(17),F)==alpha(range(17,34),F)==2
        else:
            S=set(d['shared_sites']);assert len(S)==3
            assert all(e in F for e in itertools.combinations(sorted(S),2))
            U=S|set(range(15,n))
            assert len(U)==17 and alpha(U,F)==2
        print(n,m,'both rotations; independence four; exactly nine colours')
if __name__=='__main__':main()
