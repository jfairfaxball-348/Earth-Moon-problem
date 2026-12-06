"""Degree-saturated C9 face domains via path-link triangulations."""
import argparse,collections,functools,gzip,itertools,json,time
from pathlib import Path

def mask(L):
    q=0
    for i in L:q|=1<<i
    return q

def orbit_words(r):
    known=set()
    for i in range(1<<r):
        W=tuple(i>>j&1 for j in range(r))
        if W in known:continue
        for V in (W,W[::-1]):
            for j in range(r):known.add(V[j:]+V[:j])
        yield W

def page_paths(W,j):
    A=[set() for _ in W];r=len(W)
    for i,k in enumerate(W):
        if k==j:
            u=(i+1)%r;A[i].add(u);A[u].add(i)
    assert A and any(len(q)<=1 for q in A)
    seen=set();P=[]
    for u in range(r):
        if u in seen or len(A[u])>1:continue
        Q=[u];seen.add(u)
        while A[Q[-1]]-seen:
            v,=A[Q[-1]]-seen;Q.append(v);seen.add(v)
        P.append(tuple(Q))
    assert len(seen)==r
    return P

@functools.lru_cache(maxsize=None)
def edge_centres(k,b):
    if k==1:return (tuple(0 for _ in range(b)),)
    out=set()
    # A triangulation gives a cyclic walk with every link edge of the
    # interior path crossed exactly twice. Therefore the edge labels have
    # a weakly increasing arc from 0 to k−1 and a weakly decreasing return.
    for l in range(1,b):
        for A in itertools.combinations_with_replacement(range(k),l-1):
            for C in itertools.combinations_with_replacement(range(k),b-l-1):
                P=(0,*A,k-1,*C[::-1]);assert len(P)==b
                for i in range(b):out.add(P[i:]+P[:i])
    return tuple(sorted(out))

@functools.lru_cache(maxsize=8192)
def sector_colours(F,k):
    # A repeated colour at an old boundary occurrence cannot become a
    # distinct neighbour colour at the same new vertex. At saturation,
    # even a repeated actual old label would require a duplicate spoke.
    B=[];seen=set()
    for P in edge_centres(k,len(F)):
        S=[0]*k;bad=False
        for i,c in enumerate(F):
            a,b=sorted((P[i-1],P[i]))
            for j in range(a,b+1):
                if S[j]&(1<<c):bad=True;break
                S[j]|=1<<c
            if bad:break
        V=tuple(S)
        if bad or V in seen:continue
        assert sum(t.bit_count() for t in V)==2*k+len(F)-2
        seen.add(V);B.append((V,P))
    return tuple(B)

def fixed_domains(faces,palette,word):
    D=[];G=[]
    for j in (0,1):
        Q=page_paths(word,j);F=faces[j];c=len(Q)
        m=sorted((len(f)-3 for f in F),reverse=True)[:c]
        # Zero-excess triangular faces can be occupied if this page has
        # more path components than nontriangular old faces. Triangulation
        # and connectedness still force different faces for components.
        assert len(m)==c and min(m)>=0
        counts=collections.Counter(m);G.append(counts)
        for path in Q:
            V=[]
            for i,f in enumerate(F):
                d=len(f)-3
                if d not in counts:continue
                for t,A in sector_colours(tuple(palette[u] for u in f),len(path)):
                    V.append((i,d,t,A))
            D.append((j,path,V))
    return D,G

def search_word(faces,p,word,T):
    L,Q=fixed_domains(faces,p,word);count=collections.Counter()
    if any(not D for _,_,D in L):return None,count
    # Every vertex's old contacts have disjoint colour sets across pages,
    # and their union is a common seven-set. Dates/slack are external.
    for c in itertools.combinations(range(9),7):
        if time.monotonic()>T:raise TimeoutError
        G=mask(c);F=[]
        for j,X,V in L:
            R=[(a,d,P,S) for a,d,P,S in V if all(z&G==z for z in P)]
            if not R:break
            F.append((j,X,R))
        if len(F)!=len(L):continue
        count['palette-sevens']+=1;A=[set(),set()];required=[{},{}]
        def walk(todo,chosen):
            if not todo:return chosen
            count['csp-prefixes']+=1
            if count['csp-prefixes']%1000==0 and time.monotonic()>T:raise TimeoutError
            best=None;V0=None
            for i in todo:
                j,X,R=F[i];q0=[]
                for y in R:
                    a,d,P,S=y
                    if a in A[j] or not Q[j][d]:continue
                    if any(x in required[j] and required[j][x]!=u for x,u in zip(X,P)):continue
                    q0.append(y)
                if not q0:return None
                if best is None or len(q0)<len(V0):best,V0=i,q0
            i=best;j,X,_=F[i];k=1-j
            for a,d,P,S in V0:
                A[j].add(a);Q[j][d]-=1
                assert all(x not in required[k] for x in X)
                required[k].update((x,G^u) for x,u in zip(X,P))
                q=walk([h for h in todo if h!=i],chosen+[(j,X,a,P,S)])
                for x in X:del required[k][x]
                Q[j][d]+=1;A[j].remove(a)
                if q is not None:return q
            return None
        t=walk(list(range(len(F))),[])
        if t is not None:return (G,t),count
    return None,count

def get_contacts(Face,X,A):
    L=[set() for _ in X]
    for i,u in enumerate(Face):
        a,b=sorted((A[i-1],A[i]))
        for k in range(a,b+1):
            assert u not in L[k]
            L[k].add(u)
    return L

def dump(p,z):p.write_text(json.dumps(z,separators=(',',':'))+'\n')
def main():
    ap=argparse.ArgumentParser();ap.add_argument('atlas');ap.add_argument('palette')
    ap.add_argument('--out',type=Path,required=True);ap.add_argument('--seconds',type=float,default=180)
    ap.add_argument('--last',type=int,default=163);a=ap.parse_args()
    z=json.loads(gzip.decompress(Path(a.atlas).read_bytes()));p=json.loads(Path(a.palette).read_text())['entries'][0]['palette']
    assert len(p)==z['root']['n']==38 and len(z['rotations'])==163
    W=[list() for _ in range(10)]
    for x in orbit_words(9):W[x.count(0)].append(x)
    T=time.monotonic()+a.seconds;R=[];C=collections.Counter();a.out.mkdir(exist_ok=True,parents=True)
    for q in z['rotations'][:a.last]:
        if time.monotonic()>T-.3:break
        F=q['faces'];J=[sorted((len(f)-3 for f in Q if len(f)>3),reverse=True) for Q in F];S=collections.Counter()
        pp=[]
        for e in range(10):
            M=sum(J[0][max(1,9-e):])+sum(J[1][max(1,e):])
            if M>5:S['Euler-closed']+=1;continue
            if M<5:S['not-saturated']+=1;continue
            assert 0<e<9;details=[]
            for A in W[e]:
                try:
                    h,V=search_word(F,p,A,T-.16)
                except TimeoutError:
                    details.append(dict(pattern=A,state='budget'));break
                S.update(V)
                if h is None:
                    details.append(dict(pattern=A,state='closed'));S['patterns-closed']+=1;continue
                x,K=h
                m=dict(pattern=A,state='compatible-colour-domains',target=x,picks=K);details.append(m)
                S['patterns-open']+=1
                dump(a.out/f"domain-{q['id']:03}-{e}-{len(details):03}.json",dict(host=q['id'],**m))
            pp.append(dict(e=e,patterns=details,expected=len(W[e])))
            if time.monotonic()>T-.2:break
        C.update(S);R.append(dict(id=q['id'],counts=dict(S),by_edge_count=pp))
        if len(R)%5==0:
            dump(a.out/'status.json',dict(rows=R,counts=dict(C)))
            print(len(R),dict(C),flush=True)
    dump(a.out/'status.json',dict(rows=R,counts=dict(C)));print('final',len(R),dict(C),flush=True)
if __name__=='__main__':main()
