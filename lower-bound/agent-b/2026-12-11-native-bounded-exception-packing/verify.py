"""Two literal planar rotations and independent-set packing checks."""
import itertools as I,json
from pathlib import Path
from rotation_replay import verify_pages

def check(d):
    n=d['n'];F=verify_pages(d)
    r=d['exception_size'];k=d['exception_pack_bound']
    w=d['word9'];assert len(w)==n and len(set(w))==9 and all(w[u]!=w[v]for u,v in F)
    U=(1<<n)-1
    A=[U^(1<<u)for u in range(n)]
    for u,v in F:A[u]&=~(1<<v);A[v]&=~(1<<u)
    def independent(q):
        def visit(M,S,j):
            if not j:yield S;return
            while M.bit_count()>=j:
                v=M&-M;M^=v;u=v.bit_length()-1
                yield from visit(M&A[u],S|v,j-1)
        return visit(U,0,q)
    assert next(independent(r+1),None)is None
    T=list(independent(r));cap=(1<<len(T))-1
    Q=[0]*n
    for i,M in enumerate(T):
        while M:
            a=M&-M;M^=a;Q[a.bit_length()-1]|=1<<i
    S=[]
    for M in T:
        q=0
        while M:
            a=M&-M;M^=a;q|=Q[a.bit_length()-1]
        S.append(cap&~q)
    def pack(M,t):
        if not t:return True
        while M.bit_count()>=t:
            a=M&-M;M^=a
            if pack(S[a.bit_length()-1]&M,t-1):return True
        return False
    assert not pack(cap,k+1)
    assert n>8*(r-1)+k
    print(n,len(F),len(T),'exception size',r,'pack bound',k,'both planar rotations; exact nine')
    if 'root_cross_edges'in d:
        L={tuple(e)for e in d['root_cross_edges']}
        a,b=d['roots'];assert L=={(a,b)} and L<=F and d['arm_orders']==[18,18]
if __name__=='__main__':
    for d in json.loads(Path(__file__).with_name('certificate.json').read_text()):check(d)
