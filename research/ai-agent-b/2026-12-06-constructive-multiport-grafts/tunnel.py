"""Insert chords into saturated page pairs through a verified triangulated disk."""
import argparse, collections, functools, itertools, json, math, random, time
from pathlib import Path
import networkx as nx
from threading import Timer

def edge(a,b):return (min(a,b),max(a,b))
def face(*x):return tuple(sorted(x))
def edges(F):return {e for f in F for e in itertools.combinations(f,2)}
def adj(n,E):
    A=[0]*n
    for u,v in E:A[u]|=1<<v;A[v]|=1<<u
    return A

def count(A,M,t):
    if not t:return 1
    if t==1:return M.bit_count()
    B=0
    while M.bit_count()>=t:
        q=M&-M;M^=q;B+=count(A,M&~A[q.bit_length()-1],t-1)
    return B

def nine_core_size(A):
    W=(1<<len(A))-1
    while True:
        P=sum(1<<u for u in range(len(A)) if W>>u&1 and (A[u]&W).bit_count()>=9)
        if P==W:return P.bit_count()
        W=P

def monochrome_mask(c):
    return {(u,v) for u,v in itertools.combinations(range(len(c)),2) if c[u]==c[v]}

def solve(n,G,k,seconds):
    from pysat.solvers import Solver
    X=lambda u,j:u*k+j+1
    L=[[X(u,j) for j in range(k)] for u in range(n)]
    # Adjacent vertices have disjoint sets of chosen colours.
    L.extend([-X(u,j),-X(v,j)] for u,v in sorted(G) for j in range(k))
    with Solver(name='g4',bootstrap_with=L) as s:
        t=Timer(seconds,s.interrupt);t.daemon=True;t.start()
        try:b=s.solve_limited(expect_interrupt=True)
        finally:t.cancel()
        if b is None:return 'UNKNOWN',None
        if not b:return 'UNSAT',None
        M=set(s.get_model())
        c=[next(j for j in range(k) if X(u,j) in M) for u in range(n)]
        assert all(c[u]!=c[v] for u,v in G)
        return 'SAT',c

def derive_faces(n,E):
    G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(sorted(E))
    fine,R=nx.check_planarity(G);assert fine
    seen=set();F=set()
    for u,v in sorted(E):
        for a,b in ((u,v),(v,u)):
            if (a,b) in seen:continue
            q=R.traverse_face(a,b,seen);assert len(q)==3
            F.add(face(*q))
    assert len(F)==2*n-4
    return F

def face_graph(F):
    D=collections.defaultdict(list)
    S=collections.defaultdict(list)
    for t in sorted(F):
        for u in t:S[u].append(t)
        for e in itertools.combinations(t,2):D[e].append(t)
    assert all(len(U)==2 for U in D.values())
    Z=collections.defaultdict(list)
    for e,(p,q) in D.items():Z[p].append((q,e));Z[q].append((p,e))
    return S,Z

def shortest_strip(S,Z,u,v,r,cap):
    Q=list(S[u]);r.shuffle(Q);prev=dict.fromkeys(Q,None);depth=dict.fromkeys(Q,1)
    for t in Q:
        if v in t:
            a=[]
            while t is not None:a.append(t);t=prev[t]
            return a
        if depth[t]>=cap:continue
        N=Z[t][:];r.shuffle(N)
        for w,e in N:
            if w in prev:continue
            prev[w]=t;depth[w]=depth[t]+1;Q.append(w)
    return []

def cavity(path,u,v):
    # A simple boundary with every path label on it, and the strip's
    # Euler disk face count, guarantees a triangulated polygon.
    H=collections.Counter(e for t in path for e in itertools.combinations(t,2))
    B={e for e,v0 in H.items() if v0==1}
    I=set(H)-B; D=collections.defaultdict(list)
    for a,b in B:D[a].append(b);D[b].append(a)
    if any(len(A)!=2 for A in D.values()) or not {u,v}<=set(D):return None
    if len(D)!=len(path)+2 or set(D)!={x for f in path for x in f}:return None
    C=[u];pre=u;x=min(D[u])
    while x!=u and x not in C:
        C.append(x);a,b=D[x];pre,x=x,b if a==pre else a
    if len(C)!=len(D) or x!=u:return None
    k=C.index(v)
    if not 2<=k<=len(C)-2:return None
    return C[:k+1],C[k:]+C[:1],B,I

def fill(C,allowed,prior,r):
    @functools.lru_cache(None)
    def go(i,k):
        if k==i+1:return ()
        W=list(range(i+1,k));r.shuffle(W)
        if r.random()<.54:
            W.sort(key=lambda j:-(prior.get(edge(C[i],C[j]),0)+prior.get(edge(C[j],C[k]),0)+r.random()))
        for j in W:
            if not allowed(C[i],C[j]) or not allowed(C[j],C[k]):continue
            x=go(i,j)
            if x is None:continue
            y=go(j,k)
            if y is not None:return (face(C[i],C[j],C[k]),)+x+y
        return None
    return go(0,len(C)-1)

def independent_samples(A,r,k=5,repeats=5):
    out=[]
    for _ in range(repeats):
        V=list(range(len(A)));r.shuffle(V);R=[];B=0
        for u in V:
            if A[u]&B:continue
            R.append(u);B|=1<<u
            if len(R)==k:out.append(tuple(R));break
    return out

def main():
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--seconds',type=float,default=160);p.add_argument('--seed',type=int,default=191037);p.add_argument('--strip',type=int,default=11);p.add_argument('--core-target',type=int,default=0)
    a=p.parse_args();d=a.out;d.mkdir(exist_ok=True,parents=True);r=random.Random(a.seed);T=time.monotonic()+a.seconds
    z=json.loads(a.root.read_text());n=z['n'];assert n==37
    E0=[{tuple(e) for e in z[f'edges_part{i}']} for i in (1,2)]
    F0=[derive_faces(n,E) for E in E0];N=(1<<n)-1;K=collections.Counter();B=None;W=None;Cbest=None
    def data(F,E,i):
        return dict(n=n,edges_part1=sorted(E[0]),edges_part2=sorted(E[1]),
                    faces_part1=sorted(F[0]),faces_part2=sorted(F[1]),independent_five_count=i)
    def certify(F,E,b):
        assert not(E[0]&E[1]) and all(len(P)==3*n-6 for P in E)
        assert all(nx.check_planarity(nx.Graph(sorted(P)))[0] for P in E)
        assert all(edges(P)==Q and len(P)==2*n-4 for P,Q in zip(F,E))
        assert count(adj(n,E[0]|E[1]),N,5)==b
    def checkpoint(state):
        (d/'status.json').write_text(json.dumps(dict(state=state,stats=dict(K),best=B,critical_core_independent_best=Cbest)))
    def save_best(F,E,I):
        nonlocal B,W
        certify(F,E,I);B=I;W=([P.copy() for P in F],[P.copy() for P in E])
        (d/'best-literal.json').write_text(json.dumps(data(F,E,I)))
    def record(F,E,I):
        g=E[0]|E[1];certify(F,E,I);s,c,*_=solve(n,g,10,5)
        (d/('disk-reserve.json' if s=='SAT' else 'disk-needs-upper.json')).write_text(json.dumps(dict(data(F,E,I),colouring10=c)))
        checkpoint('requires_independent_proof')
    assert len(E0[0]|E0[1])==210
    c0=z.get('colouring9')
    pool=[] if not c0 else [monochrome_mask(c0)]
    for outer in range(10000):
        if time.monotonic()>T-.6:break
        F,E=(F0[:],E0[:]) if W is None or r.random()<.22 else (W[0][:],W[1][:])
        G=E[0]|E[1];A=adj(n,G);I=count(A,N,5)
        deg=lambda A:sum(max(0,9-U.bit_count())**2 for U in A)
        q0=nine_core_size(A)
        val=I+12*deg(A)+8*max(0,a.core_target-q0)**2
        S=[face_graph(P) for P in F];K['starts']+=1
        if B is None:save_best(F,E,I)
        for t in range(160):
            if time.monotonic()>T-.6:break
            tests=independent_samples(A,r)
            Wp=collections.Counter(e for D in tests for e in itertools.combinations(sorted(D),2))
            if not Wp:K['no_independent_sample']+=1;continue
            u,v=r.choices(list(Wp),weights=list(Wp.values()),k=1)[0]
            j=r.randrange(2)
            path=shortest_strip(*S[j],u,v,r,a.strip)
            if len(path)<2:K['no_strip']+=1;continue
            L=cavity(path,u,v)
            if L is None:K['non_disk']+=1;continue
            X,Y,bd,old=L
            if len(old)<2:K['single_flip']+=1
            keep=E[j]-old
            blocked=keep|E[1-j]
            def allowed(x,y):
                e=edge(x,y);return e in bd or e not in blocked
            fx=fill(X,allowed,Wp,r);fy=fill(Y,allowed,Wp,r)
            if fx is None or fy is None:K['unfillable']+=1;continue
            born=set(fx+fy);e1=keep|edges(born);f1=(F[j]-set(path))|born
            assert len(e1)==3*n-6 and not e1&E[1-j] and (u,v) in e1
            T0=e1|E[1-j];A1=adj(n,T0);I1=count(A1,N,5);K['retriangulated']+=1
            K['max_strip']=max(K['max_strip'],len(path))
            q=nine_core_size(A1)
            V=I1+12*deg(A1)+8*max(0,a.core_target-q)**2;temp=2+35*(1-t/160)
            if V>val and r.random()>=math.exp((val-V)/temp):continue
            K['accepted']+=1;K['multi_face']+=len(path)>2
            E[j]=e1;F[j]=f1;S[j]=face_graph(f1);G,A,I,val=T0,A1,I1,V
            if I<B:
                save_best(F,E,I);K['best_updates']+=1;checkpoint('running')
                if not I:record(F,E,I);return
            if q>=21:
                K['critical_order_core']+=1
                if Cbest is None or I<Cbest:
                    certify(F,E,I);Cbest=I
                    (d/'best-critical-core.json').write_text(json.dumps(dict(data(F,E,I),nine_core=q)))
                if q==n:K['full_core']+=1
                if any(not M&G for M in pool):continue
                K['nine_queries']+=1
                s,c,*_=solve(n,G,9,min(.6,max(.08,T-time.monotonic()-.3)))
                if s=='UNSAT':record(F,E,I);return
                if s=='SAT':
                    assert all(c[u]!=c[v] for u,v in G)
                    pool.append(monochrome_mask(c));pool=pool[-48:]
                    if I==B and E==W[1]:
                        (d/'best-proper-nine.json').write_text(json.dumps(dict(data(F,E,I),colouring9=c)))
                else:K['nine_unknown']+=1
        checkpoint('running')
    if W is not None:
        F,E=W;s,c,*_=solve(n,E[0]|E[1],9,4)
        if s=='SAT':(d/'best-proper-nine.json').write_text(json.dumps(dict(data(F,E,B),colouring9=c)))
        elif s=='UNSAT':record(F,E,B);return
        else:K['final-colour-unknown']+=1
    checkpoint('bounded');print(dict(K),B,flush=True)
if __name__=='__main__':main()
