"""Fixed old faces, two intersecting triangles, old two-list palette."""
import argparse,collections,functools,gzip,itertools,json,time
from pathlib import Path
from palette_face_occupancy import tables

# Triangle arms on (0,1,2) and (0,3,4).
EDGES=((0,1),(0,2),(1,2),(0,3),(0,4),(3,4))
def words():
    D={e:i for i,e in enumerate(EDGES)}
    G=[]
    for P in itertools.permutations(range(1,5)):
        S=(0,)+P
        W=[tuple(sorted((S[u],S[v]))) for u,v in EDGES]
        if set(W)==set(EDGES):G.append([D[e] for e in W])
    assert len(G)==8
    return sorted({min(tuple(w[i] for i in g) for g in G) for w in itertools.product((0,1),repeat=6)})

@functools.lru_cache(None)
def structure(w):
    Q=[]
    for j in (0,1):
        B=[{i} for i in range(5)]
        for (u,v),b in zip(EDGES,w):
            if b!=j:continue
            a,c=(next(X for X in B if t in X) for t in (u,v))
            if a!=c:B.remove(a);B.remove(c);B.append(a|c)
        Q.append(sorted(map(frozenset,B),key=min))
    a,b=[len(q) for q in Q];T=[[] for _ in range(a+b)]
    for i,X in enumerate(Q[0]):
        for h,Y in enumerate(Q[1],a):
            R=X&Y
            if not R:continue
            f=(any(u in (1,2) for u in R),any(u in (3,4) for u in R),0 in R)
            T[i].append((h,f));T[h].append((i,f))
    return a,b,tuple(Q[0]+Q[1]),T

def scope(D,w,B,C,T,stat):
    a,b,R,J=structure(w);N=a+b
    G=B&C;P=G.bit_count()+4 # 13-|missing(B) union missing(C)| = 4+|B intersect C|
    if B!=C and any(i<a and f[0] and f[1] for i in range(N) for j,f in J[i]):
        stat['arm-cohost']+=1;return False
    L=[]
    for i,X in enumerate(R):
        M=511
        if X&{1,2}:M&=B
        if X&{3,4}:M&=C
        Q=tuple(f for f in D[int(i>=a)] if f&M==f)
        if not Q:stat['empty']+=1;return False
        L.append(Q)
    def compatible(x,y,F):
        p,q,r=F;U=x|y
        return (not p or U==B) and (not q or U==C) and (not r or U&G==G)
    def arc(X,S):
        S=list(S);todo=[(i,j,f) for i in sorted(X) for j,f in J[i] if j in X]
        for i,j,f in todo:
            Q=tuple(m for m in S[i] if any(compatible(m,n,f) for n in S[j]))
            if not Q:return None
            if Q!=S[i]:
                S[i]=Q
                todo.extend((h,i,F) for h,F in J[i] if h!=j and h in X)
        return S
    def bound(S,X,K):
        m=0
        for j in range(2):
            A=[S[i] for i in X if int(i>=a)==j]
            L=sorted((d for c in set(itertools.chain.from_iterable(A)) for d in D[j][c][K[j,c]:]),reverse=True)
            m+=sum(L[:len(A)])
        return m
    def go(X,S,K,score):
        if not X:return [] if score>=P else None
        stat['prefix']+=1
        if stat['prefix']%2048==0 and time.monotonic()>T:raise TimeoutError
        D2=arc(X,S)
        if D2 is None or score+bound(D2,X,K)<P:return None
        i=min(X,key=lambda i:(len(D2[i]),-len(J[i]),i));j=int(i>=a);Y=X-{i}
        for m in D2[i]:
            s=K[j,m];O=D[j][m]
            H=list(D2)
            for h,f in J[i]:
                if h in Y:H[h]=tuple(n for n in H[h] if compatible(m,n,f))
            if not all(H[h] for h in Y):continue
            K[j,m]+=1
            x=go(Y,H,K,score+(O[s] if s<len(O) else 0))
            K[j,m]-=1
            if x is not None:return [(i,m)]+x
        return None
    return go(set(range(N)),L,collections.Counter(),0)

def main():
    p=argparse.ArgumentParser()
    for k in ('atlas','palette','alternate'):p.add_argument(k)
    p.add_argument('--out',type=Path,required=True);p.add_argument('--seconds',type=float,default=230);a=p.parse_args()
    Z=json.loads(gzip.decompress(Path(a.atlas).read_bytes()));c=json.loads(Path(a.palette).read_text())['entries'][0]['palette']
    Q={d['id']:d['palette'] for d in json.loads(Path(a.alternate).read_text()) if d['palette'] is not None}
    W=words();T=time.monotonic()+a.seconds;R=[];K=collections.Counter()
    def save():
        a.out.write_text(json.dumps(dict(pages=W,rows=R,counts=dict(K)),separators=(',',':'))+'\n')
    for Z0 in Z['rotations']:
        if time.monotonic()>T-.2:break
        i=Z0['id'];D=tables(Z0['faces'],Q.get(i,c));pairs={x|y for x,y in itertools.product(*D)}
        assert max(x.bit_count() for x in pairs)<=7
        L=sorted(x for x in pairs if x.bit_count()==7);S=collections.Counter();H=[]
        for w in W:
            if time.monotonic()>T-.15:break
            aa,bb,A,J=structure(w);C=[sorted((x for Q in O.values() for x in Q),reverse=True) for O in D]
            if sum(C[0][:aa])+sum(C[1][:bb])<9:
                H.append([w,'mass-closed']);K['mass-closed']+=1;continue
            try:
                hits=[]
                for B,F in itertools.product(L,repeat=2):
                    if time.monotonic()>T-.08:raise TimeoutError
                    ans=scope(D,w,B,F,T,S)
                    if ans is not False and ans is not None:
                        hits.append((B,F,ans))
                if not hits:H.append([w,'domain-closed']);K['domain-closed']+=1
                else:H.append([w,'compatible',hits]);K['compatible']+=1;K['compatible-targets']+=len(hits)
            except TimeoutError:break
        R.append([i,H]);K.update(S)
        if i%5==0:save();print(i,dict(K),flush=True)
    save();print('final',len(R),dict(K),flush=True)
if __name__=='__main__':main()
