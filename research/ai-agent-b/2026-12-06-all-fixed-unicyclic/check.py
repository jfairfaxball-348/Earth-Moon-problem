"""Independent direct face assignment and sector-composition replay."""
import argparse,collections,functools,gzip,itertools,json
from pathlib import Path

def mask(x):
    return sum(1<<i for i in set(x))

@functools.lru_cache(30000)
def shapes(V,P):
    n=len(V);k=max(P)+1;m=len(P)
    if m==1:return ((mask(V),),)
    counts=set();D=V+V
    for cuts in itertools.combinations_with_replacement(range(n+1),m-1):
        sites=(0,)+cuts+(n,)
        for s in range(n):
            z=[0]*k
            for i,a in enumerate(P):
                lo,hi=sites[i]+s,sites[i+1]+s
                z[a]|=mask(D[lo:hi+1])
            counts.add(tuple(z))
    return tuple(counts)

def sequences(L,edges,complete):
    if len(L)<3:return (tuple(range(len(L))),)
    if len(edges)==3:return ((0,1,2),(0,2,1))
    A=[sum(v in e for e in edges) for v in L]
    C=[a for a in range(3) if A[a]==2 or complete and (not edges or len(edges)==1 and A[a])]
    assert C
    return tuple(tuple([t[0],a,t[1],a]) for a in C for t in [[i for i in range(3) if i!=a]])

def truth(F,c,w,join):
    F=tuple(tuple(tuple(c[u] for u in a) for a in Z) for Z in F)
    B=tuple(tuple(mask(a) for a in Z) for Z in F)
    if any((h|k).bit_count()>7 for h,k in itertools.product(*B)):raise AssertionError("not a two-list palette")
    j=int(w.count(1)>=2);q=1-j
    E=[{frozenset((i,(i+1)%3)) for i,v in enumerate(w) if v==b} for b in range(2)]
    X=list(range(3));N=[tuple(sorted(e)) for e in E[q]]
    if N:N+= [(next(x for x in X if x not in N[0]),)]
    else:N=[(x,) for x in X]
    def bound(f,ids,K,complete):
        es={e for e in E[q] if e<=set(ids)}
        P=sequences(ids,es,complete)
        return any(all(z&a==z for z,a in zip(K,s,strict=True)) for p in P for s in shapes(f,p))
    for a,f in enumerate(F[j]):
        lim=len(f)-3
        Q=collections.defaultdict(list)
        for b,v in enumerate(B[q]):
            u=B[j][a]|v
            if u.bit_count()==7:Q[u].append(b)
        if not Q:continue
        for p in sequences(X,E[j],False):
            for s in shapes(f,p):
                for target,rows in Q.items():
                    D=[]
                    for ids in N:
                        K=tuple(target^s[x] for x in ids)
                        L=[i for i in rows if bound(F[q][i],ids,K,False)]
                        if not L:break
                        D.append(L)
                    if len(D)!=len(N):continue
                    for A in itertools.product(*D):
                        if lim+sum(len(F[q][b])-3 for b in set(A))<6:continue
                        if not join:return True
                        g=collections.defaultdict(list)
                        for b,ids in zip(A,N,strict=True):g[b].extend(ids)
                        if all(bound(F[q][b],sorted(ids),tuple(target^s[x] for x in sorted(ids)),True)
                               for b,ids in g.items()):return True
    return False

def main():
    p=argparse.ArgumentParser()
    for k in ('atlas','palette','result'):p.add_argument(k)
    p.add_argument('--alternate',type=Path);p.add_argument('--join-minor',action='store_true')
    a=p.parse_args();Z=json.loads(gzip.decompress(Path(a.atlas).read_bytes()))
    P=json.loads(Path(a.palette).read_text())['entries'][0]['palette'];U={}
    if a.alternate:U={x['id']:x['palette'] for x in json.loads(a.alternate.read_text())}
    S=json.loads(Path(a.result).read_text());assert len(S)==len(Z['rotations'])==163
    W={(0,0,0),(0,0,1),(0,1,1),(1,1,1)}
    old=Z['root'];E=old['edges_part1']+old['edges_part2'];assert len(E)==193
    C=collections.Counter();L=[]
    for A,(i,V) in zip(Z['rotations'],S,strict=True):
        assert A['id']==i and set(tuple(w) for w,_ in V)==W and len(V)==4
        c=U.get(i,P);assert len(c)==38 and set(c)==set(range(9)) and all(c[u]!=c[v] for u,v in E)
        for w,m in V:
            r=truth(A['faces'],c,w,a.join_minor)
            assert r==(m is not None),(i,w,m,r)
            C['remaining' if r else 'closed']+=1
            if r:L.append((i,w))
    print(dict(C),'drawings with residual',len({i for i,_ in L}))
    assert C['closed']==652 and C['remaining']==0
if __name__=='__main__':main()
