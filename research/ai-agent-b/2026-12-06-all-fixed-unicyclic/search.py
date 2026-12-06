"""Three-label disk contact relaxation via circular cuts of a regular neighbourhood."""
import argparse,collections,functools,gzip,itertools,json,time
from pathlib import Path

def bitset(C):
    z=0
    for c in C:z|=1<<c
    return z

def canon(C):
    C=tuple(C)
    return min(C[k:]+C[:k] for k in range(len(C)))

@functools.lru_cache(24000)
def vectors(C,owner):
    """Ordered sector boundaries on the outer face. Old cut vertices may repeat."""
    d=len(C);k=len(owner);g=max(owner)+1
    if k==1:return ((bitset(C),),)
    # Data structures hold inclusive intervals; adjacent sectors may touch
    # the same old boundary occurrence, which only enlarges the relaxation.
    H=C+C;mask={}
    for i in range(d):
        z=0
        for j in range(i,i+d+1):
            z|=1<<H[j%(2*d)];mask[i,j]=z
    def m(a,b):
        return mask[(a%d,b-(a//d)*d)]
    R=set();ids=tuple(range(g))
    for a in range(d):
        for B in itertools.combinations_with_replacement(range(a,a+d+1),k-1):
            K=(a,*B,a+d);L=[0]*g
            for i,j in enumerate(owner):L[j]|=m(K[i],K[i+1])
            R.add(tuple(L))
    return tuple(sorted(R))

def components(word,j):
    C=[{0},{1},{2}];D=[]
    for i,q in enumerate(word):
        if q!=j:continue
        u,v=i,(i+1)%3;D.append((u,v))
        A,B=(next(X for X in C if t in X) for t in (u,v))
        if A!=B:C.remove(A);C.remove(B);C.append(A|B)
    R=[]
    for Q in C:
        V=tuple(sorted(Q))
        if len(V)==1:seqs=[(0,)]
        elif len(V)==2:seqs=[(0,1)]
        elif len(D)==3:seqs=[(0,1,2),(0,2,1)]
        else:
            ds=collections.Counter(t for e in D for t in e);x=next(V.index(u) for u,k in ds.items() if k==2)
            y,z=(i for i in range(3) if i!=x)
            seqs=[(y,x,z,x)]
        R.append((V,seqs))
    return R

@functools.lru_cache(20000)
def cached(C,seqs):
    return tuple(sorted(set(itertools.chain.from_iterable(vectors(C,Q) for Q in seqs))))

def enough(levels,excess,need):
    # Choose one old face for each minor component, counting any
    # physical face only once. Reuse is allowed in the relaxation.
    def walk(i,S,x):
        if x>=need:return True
        if i==len(levels):return False
        return any(walk(i+1,S|{f},x+(excess[f] if f not in S else 0)) for f in levels[i])
    return walk(0,set(),0)

def run(F,p,w,join_minor=False,wanted=None):
    C=[components(w,j) for j in range(2)];j=0 if len(C[0])==1 else 1
    q=1-j;assert len(C[j])==1 and C[j][0][0]==(0,1,2)
    F=[[canon(tuple(p[u] for u in f)) for f in P] for P in F]
    B=[list(map(bitset,P)) for P in F]
    excess=[[len(f)-3 for f in P] for P in F]
    # Colour-mask overload never occurs under the two-list hypothesis.
    assert all((a|b).bit_count()<=7 for a,b in itertools.product(*B))
    def joint_occupancy(levels,target,d,need):
        def verify_minor(V,t):
            M=tuple(target^d[x] for x in V)
            if len(V)==1:return bool(B[q][t]&M[0]==M[0])
            if len(V)==2:patterns=((0,1),)
            else:
                edges={frozenset((i,(i+1)%3)) for i,v in enumerate(w) if v==q}
                patterns=tuple(tuple((a,b,c,b)) for b in range(3) for a,c in [tuple(x for x in range(3) if x!=b)]
                               if not edges or any(frozenset((b,x)) in edges for x in (a,c)))
            return any(all(x&y==x for x,y in zip(M,V0,strict=True)) for V0 in cached(F[q][t],patterns))
        for Y in itertools.product(*levels):
            if sum(excess[q][t] for t in set(Y))<need:continue
            M=collections.defaultdict(list)
            for (V,_),t in zip(C[q],Y,strict=True):M[t].extend(V)
            if all(len(V)==len(next(Y for Y,_ in C[q] if V[0] in Y)) or verify_minor(tuple(sorted(V)),t)
                   for t,V in M.items()):
                return Y
        return None

    J=[]
    for V,S in C[q]:
        A=[]
        for i,f in enumerate(F[q]):
            A.append(cached(f,tuple(S)))
        J.append((V,A))
    for i,f in enumerate(F[j]):
        a=B[j][i]
        U=collections.defaultdict(list)
        for t,b in enumerate(B[q]):
            g=a|b
            if g.bit_count()==7 and (wanted is None or g==wanted):U[g].append(t)
        if not U:continue
        D=cached(f,tuple(C[j][0][1]))
        for g,V in U.items():
            if excess[j][i]+sum(sorted((excess[q][t] for t in V),reverse=True)[:len(J)])<6:continue
            for d in D:
                levels=[]
                for X,A in J:
                    M=tuple(g^d[x] for x in X)
                    L=[t for t in V if any(all(y&z==y for y,z in zip(M,k)) for k in A[t])]
                    if not L:break
                    levels.append(L)
                if len(levels)==len(J) and enough(levels,excess[q],6-excess[j][i]):
                    if not join_minor:return (j,i,g,d,levels)
                    y=joint_occupancy(levels,g,d,6-excess[j][i])
                    if y is not None:return (j,i,g,d,y)
    return None

def main():
    p=argparse.ArgumentParser()
    for i in ('atlas','palette'):p.add_argument(i)
    p.add_argument('--out',type=Path,required=True);p.add_argument('--alternates',type=Path)
    p.add_argument('--seconds',type=float,default=125);p.add_argument('--join-minor',action='store_true');a=p.parse_args()
    z=json.loads(gzip.decompress(Path(a.atlas).read_bytes()));palette=json.loads(Path(a.palette).read_text())['entries'][0]['palette'];alt={}
    if a.alternates:alt={x['id']:x['palette'] for x in json.loads(a.alternates.read_text())}
    T=time.monotonic()+a.seconds;S=[];W=((0,0,0),(0,0,1),(0,1,1),(1,1,1))
    for f in z['rotations']:
        if time.monotonic()>T:break
        k=f['id'];p=alt.get(k,palette);D=[]
        for w in W:
            m=run(f['faces'],p,w,a.join_minor);D.append([w,m])
        S.append([k,D]);a.out.write_text(json.dumps(S,separators=(',',':')))
        if k%10==0:print(k,sum(x[1] is not None for y,D in S for x in D),vectors.cache_info(),flush=True)
    print('final',len(S),sum(x[1] is not None for y,D in S for x in D),vectors.cache_info(),flush=True)
if __name__=='__main__':main()
