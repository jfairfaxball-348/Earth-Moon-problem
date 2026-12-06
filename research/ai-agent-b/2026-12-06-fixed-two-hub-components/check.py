"""Independent full direct face-mask replay for the two-hub obstruction census."""
import argparse,collections,functools,gzip,itertools,json
from pathlib import Path
FULL=(1<<9)-1

def read(p):return json.loads(gzip.decompress(Path(p).read_bytes()) if p.endswith('.gz') else Path(p).read_text())
def mask(U):return sum(1<<i for i in set(U))
def counts(r):
    return sorted({tuple(sum(z==i for z in w) for i in range(4))
                   for w in itertools.combinations_with_replacement(range(4),r)
                   if w.count(1)<=w.count(2)})

@functools.lru_cache(None)
def pairs(n,d):
    L=[[] for _ in range(2)]
    for v,t in enumerate((j for j,c in enumerate(d) for _ in range(c)),2):
        L[t//2].append((0,v));L[t%2].append((1,v))
    G=[];size=[]
    for j in range(2):
        old=sum(size);A=[{i} for i in range(n)]
        for u,v in L[j]:
            x,y=[S for S in A if S&{u,v}] if not any({u,v}<=S for S in A) else (None,None)
            if x is not None:A.remove(x);A.remove(y);A.append(x|y)
        for v in range(n):G.append(next(old+i for i,S in enumerate(A) if v in S))
        size.append(len(A))
    return size,tuple(zip(G[:n],G[n:],strict=True))
def tables(F,c):
    W=[]
    for Q in F:
        R=collections.defaultdict(list)
        for f in Q:R[mask(c[u] for u in f)].append(len(f)-3)
        W.append({k:sorted(v,reverse=True) for k,v in R.items()})
    return W
def possible(D,sz,J,R,need):
    a,b=sz;N=a+b;C=[{} for _ in range(N)];A=[set(D[int(h>=a)]) for h in range(N)]
    for (x,y),r in zip(J,R,strict=True):
        if y in C[x] and C[x][y]!=r:return False
        C[x][y]=r;C[y][x]=r
        A[x]={q for q in A[x] if q&r==q};A[y]={q for q in A[y] if q&r==q}
    m=[None]*N;U=collections.Counter()
    def go(todo,mass):
        if not todo:return mass>=need
        w=mass
        for j in range(2):
            R0=[D[j][q][U[j,q]:] for q in D[j]]
            t=sum(int(h>=a)==j for h in todo)
            w+=sum(sorted(itertools.chain.from_iterable(R0),reverse=True)[:t])
        if w<need:return False
        k,L=min(((i,[q for q in A[i] if all(m[h] is None or (m[h]|q)==g for h,g in C[i].items())]) for i in todo),
                key=lambda u:(len(u[1]),-len(C[u[0]])))
        j=int(k>=a)
        for q in L:
            m[k]=q;x=U[j,q];U[j,q]+=1;O=D[j][q]
            ok=go(todo-{k},mass+(O[x] if x<len(O) else 0))
            U[j,q]-=1;m[k]=None
            if ok:return True
        return False
    return go(set(range(N)),0)

def main():
    p=argparse.ArgumentParser()
    for k in ('atlas','palette','alternate','receipt'):p.add_argument(k)
    a=p.parse_args();Z=read(a.atlas);c=read(a.palette)['entries'][0]['palette'];Q={d['id']:d['palette'] for d in read(a.alternate)}
    R=read(a.receipt)['rows'];assert len(R)==len(Z['rotations'])==163
    E=Z['root']['edges_part1']+Z['root']['edges_part2'];C=collections.Counter()
    for d,(i,S) in zip(Z['rotations'],R,strict=True):
        assert d['id']==i
        p0=Q.get(i,c);assert all(p0[u]!=p0[v] for u,v in E)
        D=tables(d['faces'],p0);U={x|y for x,y in itertools.product(*D)};assert all(x.bit_count()<=7 for x in U)
        P=[sorted(itertools.chain.from_iterable(T.values()),reverse=True) for T in D]
        W=[m for m in itertools.combinations(range(9),2) if FULL^mask(m) in U]
        N=[(FULL^mask(A),FULL^mask(B),tuple(FULL^mask((u,v)) for u in A for v in B))
            for A,B in itertools.permutations(W,2) if not set(A)&set(B) and all(FULL^mask((u,v)) in U for u in A for v in B)]
        X={(r,tuple(k)):q for r,k,q,m in S}
        assert len(X)==len(S)==sum(len(counts(r)) for r in (4,6))
        for r in (4,6):
            h=14 if r==4 else 19
            for k in counts(r):
                sz,J=pairs(r+2,k);a,b=sz
                assert X[r,k] in ('mass','same-components','domain','no-rectangle')
                if len(set(J[2:]))==r and sum(P[0][:a])+sum(P[1][:b])>=h:
                    assert r==4,('K2,6 must be topology or mass closed',i,k)
                    for z,g,V in N:
                        for x in itertools.permutations(V):
                            assert not possible(D,sz,J,(z,g,*x),h),(i,r,k,z,g,x)
                C[r]+=1
    print(dict(C),'all scopes independently closed')
if __name__=='__main__':main()
