"""Old face occupation constraints for a new complete bipartite two-hub component."""
import argparse,collections,functools,gzip,itertools,json,time
from pathlib import Path
from palette_face_occupancy import tables
C=511

def mask(S):return sum(1<<i for i in S)
def bits(x):return [i for i in range(9) if x>>i&1]
def settings(r):
    for a in range(r+1):
        for b in range(r-a+1):
            for c in range(b,r-a-b+1):
                d=r-a-b-c
                yield (a,b,c,d)
@functools.lru_cache(None)
def components(r,x):
    Y=[(h,i+2,j) for i,q in enumerate(t for t,n in enumerate(x) for _ in range(n)) for h,j in enumerate((q//2,q%2))]
    P=[]
    for j in (0,1):
        B=[{i} for i in range(r+2)]
        for u,v,p in Y:
            if p!=j:continue
            a,b=(next(Q for Q in B if x in Q) for x in (u,v))
            if a!=b:B.remove(a);B.remove(b);B.append(a|b)
        P.append(sorted(map(frozenset,B),key=min))
    A,B=P;a=len(A);b=len(B)
    f=tuple((next(i for i,Q in enumerate(A) if v in Q),next(i+a for i,Q in enumerate(B) if v in Q)) for v in range(r+2))
    return a,b,tuple(A+B),f
def rectangles(W,b):
    L=sorted(C^m for m in W if m.bit_count()==7);M=set(L)
    for a in L:
        for B in itertools.combinations([u for u in range(9) if not a>>u&1],b):
            q=mask(B)
            if b==2 and q<=a:continue
            if all(((1<<x)|(1<<y)) in M for x in bits(a) for y in B):
                F=tuple(C^((1<<x)|(1<<y)) for x in bits(a) for y in B)
                yield a,q,F

def run(D,R,target,exact,need,T,stat):
    a,b,I,J=R;N=a+b
    F=[{} for _ in range(N)]
    for v,(j,k) in enumerate(J):
        g=F[j].setdefault(k,[]);g.append(v)
        h=F[k].setdefault(j,[]);h.append(v)
    if any(len(set(target[z] for z in Q if exact[z]))>1 for H in F for Q in H.values()):return False
    def allowed(u,v,L):
        d=u|v
        return all(d==target[q] if exact[q] else d&target[q]==target[q] for q in L)
    U=[]
    for i,I0 in enumerate(I):
        m=C
        for v in I0:
            if exact[v]:m&=target[v]
        A=tuple(x for x in D[int(i>=a)] if x&m==x)
        if not A:return False
        U.append(A)
    def revise(S,U):
        V=list(U);todo=[(i,j,H) for i in sorted(S) for j,H in F[i].items() if j in S]
        for i,j,H in todo:
            R=tuple(v for v in V[i] if any(allowed(v,w,H) for w in V[j]))
            if not R:return None
            if R!=V[i]:
                V[i]=R;todo.extend((k,i,J) for k,J in F[i].items() if k!=j and k in S)
        return V
    K=collections.Counter()
    def dfs(S,U,mass):
        if not S:return [] if mass>=need else None
        stat['prefixes']+=1
        if stat['prefixes']%1024==0 and time.monotonic()>T:raise TimeoutError
        V=revise(S,U)
        if V is None:return None
        g=mass
        for h in (0,1):
            A=[V[i] for i in S if int(i>=a)==h]
            H=sorted((v for q in set(itertools.chain.from_iterable(A)) for v in D[h][q][K[h,q]:]),reverse=True)
            g+=sum(H[:len(A)])
        if g<need:return None
        i=min(S,key=lambda i:(len(V[i]),-len(F[i]),i));h=int(i>=a);R=S-{i}
        for m in V[i]:
            Q=V.copy()
            for j,H in F[i].items():
                if j in R:Q[j]=tuple(v for v in Q[j] if allowed(m,v,H))
            if not all(Q[j] for j in R):continue
            k=K[h,m];X=D[h][m];K[h,m]+=1
            v=dfs(R,Q,mass+(X[k] if k<len(X) else 0))
            K[h,m]-=1
            if v is not None:return [(i,m)]+v
        return None
    return dfs(set(range(N)),U,0)
@functools.lru_cache(None)
def leaf_assignments(x,F):
    # Identical page column types are interchangeable. Retain just
    # assignments increasing within each class of indistinguishable leaves.
    R=[]
    for p in itertools.permutations(F):
        n=0
        for c in x:
            A=p[n:n+c];n+=c
            if tuple(sorted(A))!=A:break
        else:R.append(p)
    return tuple(R)
def main():
    p=argparse.ArgumentParser()
    for k in ('atlas','palette','alternate'):p.add_argument(k)
    p.add_argument('--out',type=Path,required=True);p.add_argument('--seconds',type=float,default=240);a=p.parse_args()
    Z=json.loads(gzip.decompress(Path(a.atlas).read_bytes()));c=json.loads(Path(a.palette).read_text())['entries'][0]['palette']
    W={d['id']:d['palette'] for d in json.loads(Path(a.alternate).read_text()) if d['palette'] is not None}
    T=time.monotonic()+a.seconds;R=[];K=collections.Counter()
    def save():a.out.write_text(json.dumps(dict(rows=R,counts=dict(K)),separators=(',',':'))+'\n')
    for U in Z['rotations']:
        if time.monotonic()>T-.3:break
        k=U['id'];D=tables(U['faces'],W.get(k,c));B={m|n for m,n in itertools.product(*D)};assert max(z.bit_count() for z in B)<=7
        A=[]
        for r in (4,6):
            q=r//2;R0=list(rectangles(B,q))
            for x in settings(r):
                if time.monotonic()>T-.2:break
                S=components(r,x);u,v,I,J=S
                if len(set(J[2:]))<r:s='same-components';h=None
                elif not R0:s='no-rectangle';h=None
                elif sum(sorted((t for V in D[0].values() for t in V),reverse=True)[:u])+sum(sorted((t for V in D[1].values() for t in V),reverse=True)[:v])<r*3+6-2-q:
                    s='mass';h=None
                else:
                    h=None
                    try:
                        for a0,b0,F in R0:
                            for C0 in leaf_assignments(x,F):
                                if time.monotonic()>T-.12:raise TimeoutError
                                for H in ((a0,b0),(b0,a0)):
                                    P=tuple(C^a for a in H)+C0;Q=tuple(a.bit_count()==2 for a in H)+(True,)*r
                                    ans=run(D,S,P,Q,r*3+6-2-q,T,K)
                                    if ans is not False and ans is not None:h=(H,C0,ans);break
                                if h:break
                            if h:break
                    except TimeoutError:
                        s='timed';A.append([r,x,s,None]);K[f'{r}:{s}']+=1;break
                    s='compatible' if h else 'domain'
                A.append([r,x,s,h]);K[f'{r}:{s}']+=1
        R.append([k,A])
        if k%5==0:save();print(k,dict(K),flush=True)
    save();print('final',len(R),dict(K),flush=True)
if __name__=='__main__':main()
