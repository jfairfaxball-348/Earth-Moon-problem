"""Direct labelled-page and physical-face replay for every K3,3 obstruction."""
import argparse,collections,functools,gzip,itertools,json
from pathlib import Path
E=tuple(itertools.product(range(3),range(3,6)));C=511
def read(p):return json.loads(gzip.decompress(Path(p).read_bytes()) if p.endswith('.gz') else Path(p).read_text())
def mask(Q):return sum(1<<j for j in set(Q))
def comp(w):
    T=[]
    for j in (0,1):
        R=list(range(6))
        for k,(u,v) in enumerate(E):
            if not (w>>k&1)==j:continue
            a,b=R[u],R[v];R=[a if x==b else x for x in R]
        T.append([tuple(i for i,k in enumerate(R) if k==a) for a in sorted(set(R))])
    J=[tuple(next(i for i,Q in enumerate(T[j]) if v in Q) for j in (0,1)) for v in range(6)]
    return T,J
@functools.lru_cache(1000)
def obstructions(M):
    A=collections.defaultdict(list)
    for U in itertools.combinations(M,3):
        v=U[0]|U[1]|U[2]
        if U[0]&U[1]&U[2]:continue
        Z=[1<<i for i in range(9) if v>>i&1];P=[0]
        for k in Z:P += [m|k for m in P]
        R=sum(1<<i for i,t in enumerate(P) if all(t&q for q in U))
        S=sum(1<<i for i,t in enumerate(P) if all((v^t)&q for q in U))
        A[v].append((U,R,S))
    return tuple((U,V) for P in A.values() for (U,a,_),(V,_,b) in itertools.product(P,repeat=2) if not a&b)

def main():
    p=argparse.ArgumentParser()
    for k in ('atlas','palette','alternate'):p.add_argument(k)
    a=p.parse_args();Z=read(a.atlas);c=read(a.palette)['entries'][0]['palette'];A={q['id']:q['palette'] for q in read(a.alternate)}
    G=Z['root']['edges_part1']+Z['root']['edges_part2'];T=collections.Counter();V=[]
    W=[(x,*comp(x)) for x in range(1,511)]
    for R in Z['rotations']:
        i=R['id'];p0=A.get(i,c);assert all(p0[u]!=p0[v] for u,v in G)
        F=[[(mask(p0[v] for v in f),len(f)-3) for f in Q] for Q in R['faces']]
        M={a|b for (a,_),(b,_) in itertools.product(*F)};assert all(m.bit_count()<=7 for m in M)
        H=[sorted((x for _,x in Q),reverse=True) for Q in F]
        for w,S,J in W:
            if len(set(J[:3]))<3 or len(set(J[3:]))<3:T['same-components']+=1;continue
            if sum(H[0][:len(S[0])])+sum(H[1][:len(S[1])])<15:T['mass']+=1;continue
            j=next(z for z in (0,1) if len(S[z])==1);q=1-j
            assert w.bit_count() in (1,8) and len(S[q])==5,(i,w,S)
            # The only remaining edge partitions have one all-label old
            # host and five old-face requests on the opposite page.
            for U,B in obstructions(tuple(sorted(C^m for m in M if m.bit_count()==7))):
                for x,y in itertools.product(itertools.permutations(U),itertools.permutations(B)):
                    H0=tuple(C^g for g in (*x,*y))
                    if any(len({H0[v] for v in Q})>1 for Q in S[q]):continue
                    for m,weight in F[j]:
                        D=[[f for f,(z,_) in enumerate(F[q]) if (z|m)==H0[Q[0]]] for Q in S[q]]
                        if not all(D):continue
                        def enough(a,seen,score):
                            if score>=15:return True
                            if a==len(D):return False
                            return any(enough(a+1,seen|{f},score+(F[q][f][1] if f not in seen else 0)) for f in D[a])
                        assert not enough(0,set(),weight),(i,w,H0)
            T['direct-domain']+=1;V.append((i,w))
    assert T.total()==83130 and len(V)==9 and {i for i,w in V}=={146}
    print(dict(T),'all 83,130 labelled page cases excluded')
if __name__=='__main__':main()
