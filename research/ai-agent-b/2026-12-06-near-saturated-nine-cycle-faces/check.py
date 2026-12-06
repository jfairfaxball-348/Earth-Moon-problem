"""One-unit face/colour slack on the 40 remaining C9 edge-count scopes."""
import argparse,collections,functools,gzip,itertools,json,time
from pathlib import Path
from saturated_cycle_face_triangles import mask,edge_centres,orbit_words,page_paths

@functools.lru_cache(maxsize=8192)
def vectors(F,k,repeat):
    Z={}
    for A in edge_centres(k,len(F)):
        parts=[0]*k;D=0;bad=False
        for i,c in enumerate(F):
            a,b=sorted((A[i-1],A[i]))
            for j in range(a,b+1):
                D+=bool(parts[j]&(1<<c))
                if D>repeat:bad=True;break
                parts[j]|=1<<c
            if bad:break
        if bad:continue
        S=tuple(parts)
        assert sum(c.bit_count() for c in S)+D==2*k+len(F)-2
        Z[(S,D)]=A
    return tuple((S,D,A) for (S,D),A in Z.items())

def quotas(H,c):
    L=sorted(H,reverse=True)[:c]
    C=collections.Counter(H);Q=collections.Counter(L);Y=[]
    for j in sorted(Q):
        if j<1 or C[j-1]<=Q[j-1]:continue
        V=Q.copy();V[j]-=1;V[j-1]+=1;Y.append(V)
    return Q,Y

def one(h,dom,base,attain,palette,mode,free,deadline,stats):
    A=[set(),set()];Z=[{},{}];target=mask(h);C=[B.copy() for B in attain]
    B=[]
    for i,(j,P,W) in enumerate(dom):
        if i==free:
            B.append((j,P,[]));continue
        Q=[(k,m,V,d,S) for k,m,V,d,S in W if C[j][m] and all(c&target==c for c in V)]
        if not Q:return None
        B.append((j,P,Q))
    D=1 if mode=='repeat' else 0
    def go(rem,used,receipt):
        stats['prefixes']+=1
        if stats['prefixes']%2048==0 and time.monotonic()>deadline:raise TimeoutError
        if not rem:
            if free<0:return receipt
            j,X,_=dom[free]
            assert all(v in Z[j] for v in X)
            W=[target^Z[j][u] for u in X]
            for i,f in enumerate(base[j]):
                k=len(f)-3
                if i in A[j] or not C[j][k]:continue
                assert sum(C[j].values())==1
                if sum(w.bit_count() for w in W)!=2*len(X)+len(f)-3:continue
                F=mask(palette[u] for u in f)
                if all(w&F==w for w in W):
                    return receipt+[(j,X,i,tuple(W),0,'free')]
            return None
        k,V0=None,None
        for i in rem:
            j,X,Q=B[i];V=[]
            for f,m,S,d,R in Q:
                if f in A[j] or not C[j][m] or used+d>D:continue
                c=d
                for u,w in zip(X,S,strict=True):
                    if u not in Z[j]:continue
                    v=Z[j][u]
                    if w|v!=target:break
                    c+=(w&v).bit_count()
                    if used+c>D:break
                else:V.append((f,m,S,d,R,c))
            if not V:return None
            if k is None or len(V)<len(V0):k,V0=i,V
        j,X,_=B[k]
        for f,m,S,d,R,c in V0:
            assert all(x not in Z[1-j] for x in X)
            A[j].add(f);C[j][m]-=1;Z[1-j].update(zip(X,S,strict=True))
            x=go([i for i in rem if i!=k],used+c,receipt+[(j,X,f,S,d,R)])
            for u in X:del Z[1-j][u]
            C[j][m]+=1;A[j].remove(f)
            if x is not None:return x
        return None
    return go([i for i in range(len(dom)) if i!=free],0,[])

def solve_pattern(F,word,p,T):
    A=[page_paths(word,j) for j in (0,1)];D=[];C=[];S=collections.Counter()
    for j in (0,1):
        H=[len(x)-3 for x in F[j]]
        a,b=quotas(H,len(A[j]));D.append(a);C.append(b)
    cases=[('lower',-1,(x,D[1])) for x in C[0]]+[('lower',-1,(D[0],x)) for x in C[1]]
    cases+= [('free',i,D) for i in range(9)]+[('repeat',-1,D)]
    cache={}
    for mode,free,Q in cases:
        if time.monotonic()>T:raise TimeoutError
        flag=int(mode=='repeat')
        if flag not in cache:
            dom=[]
            allowed=[{m for _,_,K in cases for m,v in K[j].items() if v} for j in (0,1)]
            for j in (0,1):
                for X in A[j]:
                    L=[]
                    for k,f in enumerate(F[j]):
                        m=len(f)-3
                        if m not in allowed[j]:continue
                        for V,d,S0 in vectors(tuple(p[u] for u in f),len(X),flag):
                            L.append((k,m,V,d,S0))
                    dom.append((j,X,L))
            assert len(dom)==9
            cache[flag]={}
            for h in itertools.combinations(range(9),7):
                target=mask(h)
                cache[flag][h]=[(j,X,[q for q in L if all(x&target==x for x in q[2])]) for j,X,L in dom]
        for h,dom in cache[flag].items():
            if time.monotonic()>T:raise TimeoutError
            S['domain-cases']+=1
            w=one(h,dom,F,Q,p,mode,free,T,S)
            if w is not None:return (mode,free,h,w),S
    return None,S

def main():
    a=argparse.ArgumentParser();a.add_argument('atlas');a.add_argument('palette');a.add_argument('--out',type=Path,required=True)
    a.add_argument('--seconds',type=float,default=115);a.add_argument('--resume',type=Path);p=a.parse_args()
    Z=json.loads(gzip.decompress(Path(p.atlas).read_bytes()));c=json.loads(Path(p.palette).read_text())['entries'][0]['palette']
    W=[[] for _ in range(10)]
    for h in orbit_words(9):W[h.count(0)].append(h)
    T=time.monotonic()+p.seconds;C=collections.Counter();R=[];p.out.mkdir(exist_ok=True,parents=True)
    if p.resume:
        old=json.loads(p.resume.read_text());R=old['rows'];C.update({k:v for k,v in old['counts'].items() if k!='budget'})
    done={(q['id'],tuple(q['pattern'])) for q in R}
    def save():
        (p.out/'status.json').write_text(json.dumps(dict(counts=dict(C),rows=R),separators=(',',':'))+'\n')
    for z in Z['rotations']:
        if time.monotonic()>T-.2:break
        F=z['faces'];H=[sorted((len(u)-3 for u in L),reverse=True) for L in F]
        for e in range(1,9):
            if sum(H[0][9-e:])+sum(H[1][e:])!=4:continue
            assert H[0][8-e]>0 and H[1][e-1]>0 # losing a component slot costs at least one
            for h in W[e]:
                if (z['id'],h) in done:continue
                try:w,s=solve_pattern(F,h,c,T-.12)
                except TimeoutError:
                    C['budget']+=1;save();print('budget',z['id'],e,dict(C),flush=True);return
                C.update(s);v='compatible-relaxation' if w else 'closed'
                C[v]+=1;R.append(dict(id=z['id'],pattern=h,edge_count=e,state=v,report=w))
            save();print(z['id'],e,dict(C),flush=True)
    save();print('final',dict(C),flush=True)
if __name__=='__main__':main()
