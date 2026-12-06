"""Replay palette choices for a new K6 alongside one isolated new label."""
import argparse,collections,gzip,itertools,json
from pathlib import Path

def bits(m):
    while m:
        u=m&-m;m-=u;yield u.bit_length()-1
def cliques(adj,V,k,t=0):
    if not k:
        yield t;return
    while V.bit_count()>=k:
        b=V&-V;V-=b;u=b.bit_length()-1
        yield from cliques(adj,V&adj[u],k-1,t|b)

def main():
    p=argparse.ArgumentParser();p.add_argument('root');p.add_argument('palettes');a=p.parse_args()
    Z=json.loads(Path(a.root).read_text())['root'];n=Z['n'];E={tuple(e) for e in Z['edges']}|{tuple(Z['ports'])};assert n==19 and len(E)==96
    N=87000;E2=list(itertools.combinations(range(n),2));ix={x:i for i,x in enumerate(E2)}
    B=[bytearray((N+7)//8) for _ in E2];S=[bytearray((N+7)//8) for _ in range(n)]
    order=[5,7,8,6,9,10,16,17,18,0,1,2,3,4,11,12,13,14,15];seen=set()
    with gzip.open(a.palettes,'rt') as f:
        for r,w in enumerate(f):
            p0=tuple(map(int,w.split()));assert len(p0)==n and all(p0[u]!=p0[v] for u,v in E) and p0 not in seen and 0<=r<N
            seen.add(p0);d=-1;J=[[] for _ in range(9)]
            for u in order:
                z=p0[u];assert 0<=z<=min(d+1,8);d=max(d,z);J[z].append(u)
            assert d==8
            j,b=divmod(r,8)
            for Q in J:
                if len(Q)==1:S[Q[0]][j]|=1<<b
                for e in itertools.combinations(sorted(Q),2):B[ix[e]][j]|=1<<b
    assert len(seen)==N
    C=[int.from_bytes(w,'little') for w in B];S0=[int.from_bytes(w,'little') for w in S]
    def missing(p):
        A=[0]*n
        for (u,v),q in zip(E2,C,strict=True):
            if not p&q:A[u]|=1<<v;A[v]|=1<<u
        return A
    V=(1<<n)-1
    for e in E2:
        if e in E:continue
        j=ix[e]
        assert C[j] and next(cliques(missing(C[j]),V,9),None) is None,e
    F=collections.defaultdict(set)
    for u,S1 in enumerate(S0):
        assert S1
        for T in cliques(missing(S1),V^(1<<u),8):F[T|(1<<u)].add(u)
    print('all 75 equalizations compatible with repetition on every nine-label isolated support')
    A=[(S,set(S)) for S in itertools.combinations(range(n),4) if all(e in E for e in itertools.combinations(S,2))]
    M=0;K=0
    for T,U in F.items():
        if len(U)<2:continue
        q=0
        for e in itertools.combinations(bits(T),2):q|=C[ix[e]]
        groups=collections.defaultdict(list)
        for S,S1 in A:groups[tuple(sorted(S1-U))].append(S1)
        for B0 in groups.values():
            for W,Y in itertools.combinations(B0,2):
                u,=W-Y;v,=Y-W;J=W&Y
                B1=B2=0
                for i in J:B1|=C[ix[tuple(sorted((u,i)))]];B2|=C[ix[tuple(sorted((v,i)))]]
                assert q&~C[ix[tuple(sorted((u,v)))]]&~(B1&B2),(T,W,Y)
                M+=1
        K+=1
    assert len(F)==40 and K==20
    print('all distinct four-clique supports distinguishable while repeating on any nine-set;',M,'exceptional comparison checks')
    # Also colour a K6 with a pendant at its deficient cut.  The only
    # residual is five identical peripheral supports S, with S a K4
    # only after adding 7--8. The cut and pendant supports are U and T.
    JT=collections.defaultdict(set)
    for T,Q in F.items():
        for u in Q:JT[T^(1<<u)].add(u)
    old=E-{(7,8)};count=0
    for T0,dead0 in JT.items():
        T=set(bits(T0));dead=set(dead0);tq=0
        for e in itertools.combinations(sorted(T),2):tq|=C[ix[e]]
        def eq(a,b):return (1<<N)-1 if a==b else C[ix[tuple(sorted((a,b)))]]
        for s,S in A:
            if not {7,8}<=S or not S&dead:continue
            cut0=S-dead
            for add in itertools.combinations(sorted(set(range(n))-cut0),4-len(cut0)):
                U=cut0|set(add)
                if S==U or not S-U<=dead or len(T|S|U)>12:continue
                if any(all(e in old for e in itertools.combinations(q,2)) for q in itertools.combinations(sorted(S&U),3)):continue
                good=False
                for x in S-U:
                    deny=0;leaf=tq
                    for y in U:deny|=eq(x,y)
                    for y in T:leaf|=eq(x,y)
                    if leaf&~deny:good=True;break
                assert good,(T,S,U)
                count+=1
    print('bridge-to-K6 common-clique supports also extend;',count,'exceptional checks')

if __name__=='__main__':main()
