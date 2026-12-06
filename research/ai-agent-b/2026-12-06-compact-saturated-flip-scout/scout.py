"""Biplanar topology-first search from saturated double compact seeds."""
import argparse,collections,itertools,json,math,random,time
from pathlib import Path
import networkx as nx
import threading
from pysat.formula import CNF
from pysat.solvers import Solver
def faces(R):
    D={(u,v) for u,B in enumerate(R) for v in B};F=[]
    while D:
        e=a=min(D);z=[]
        while e in D:
            u,v=e;D.remove(e);z.append(u);X=R[v];e=(v,X[(X.index(u)+1)%len(X)])
        assert e==a
        if len(z)>=3 and len(set(z))==len(z):F.append(z)
    return F
def edge(u,v):return (min(u,v),max(u,v))
def edges(faces):return {edge(u,v) for a,b,c in faces for u,v in ((a,b),(a,c),(b,c))}
def face(*v):return tuple(sorted(v))
def adj(n,e):
    a=[0]*n
    for i,j in e:a[i]|=1<<j;a[j]|=1<<i
    return a
def bits(x):
    while x:
        y=x&-x
        yield y.bit_length()-1
        x^=y
def core(a,k):
    live=(1<<len(a))-1
    deg=[x.bit_count() for x in a];q=[i for i,d in enumerate(deg) if d<k]
    while q:
        v=q.pop();live^=1<<v
        for w in bits(a[v]&live):
            deg[w]-=1
            if deg[w]==k-1:q.append(w)
    return live
def color(a,k,limit):
    mask=(1<<len(a))-1
    cs=[0]*k; budget=limit
    def search(todo,used):
        nonlocal budget
        if not todo:return True
        budget-=1
        if budget<0:return None
        bs=-1;best=-1
        for v in bits(todo):
            vmask=a[v]
            ng=sum((1<<c) for c in range(used) if cs[c]&vmask)
            sat=ng.bit_count()
            if sat==k:return False
            score=sat*64+(vmask&todo).bit_count()
            if score>bs:bs=score;best=v;avail=ng
        b=1<<best
        for c in range(min(used+1,k)):
            if avail>>c&1:continue
            cs[c]|=b
            res=search(todo^b,max(used,c+1))
            if res is not False:return res
            cs[c]^=b
        return False
    res=search(mask,0)
    if res is True:
        col=[-1]*len(a)
        for c,v in enumerate(cs):
            for i in bits(v): col[i]=c
        assert all(col[i]>=0 and all(col[i]!=col[j] for j in bits(a[i])) for i in range(len(a)))
        return "SAT",col
    return ("UNSAT" if res is False else "UNKNOWN"),None
def monochrome_mask(col):
    return {edge(i,j) for i in range(len(col)) for j in range(i+1,len(col)) if col[i]==col[j]}
def moves(fs,es):
    co={}
    for x,y,z in fs:
        for u,v,w in ((x,y,z),(x,z,y),(y,z,x)):
            co.setdefault(edge(u,v),[]).append(w)
    assert all(len(v)==2 for v in co.values())
    return co
def cnf(n,U,k,pivot=True):
    v={(u,c):1+k*u+c for u in range(n) for c in range(k)}
    z=CNF()
    for u in range(n):
        z.append([v[u,c] for c in range(k)])
        z.extend([[-v[u,c],-v[u,d]] for c,d in itertools.combinations(range(k),2)])
    for u,w in U:
        z.extend([[-v[u,c],-v[w,c]] for c in range(k)])
    if pivot:
        x=nx.Graph();x.add_nodes_from(range(n));x.add_edges_from(U)
        p=sorted(max(nx.find_cliques(x),key=len))
        for y,t in zip(p,range(k)):z.append([v[y,t]])
        if len(p)>k:z.append([])
    return z,v

def solve(n,U,k,seconds,proof=False):
    F,ids=cnf(n,U,k)
    with Solver(name='g4',bootstrap_with=F.clauses,with_proof=proof) as s:
        t=threading.Timer(seconds,s.interrupt);t.daemon=True;t.start()
        try:r=s.solve_limited(expect_interrupt=True)
        finally:t.cancel()
        if r is False:
            return 'UNSAT',None,F,(s.get_proof() or []) if proof else None
        if r is None:return 'UNKNOWN',None,F,None
        A=set(x for x in s.get_model() if x>0)
        C=[next(k0 for k0 in range(k) if ids[u,k0] in A) for u in range(n)]
        assert all(C[u]!=C[v] for u,v in U)
        return 'SAT',C,F,None

def start(q,rng):
    n=q['n'];P=[{tuple(e) for e in q[f'edges_part{k}']} for k in (1,2)]
    F=[max(faces(r),key=len) for r in q['rotations']]
    assert set(map(len,F))=={5}
    for _ in range(1000):
        W=[];Q=[]
        for j in (0,1):
            V=F[j];h,k=rng.randrange(5),rng.randrange(5);sgn=rng.choice((1,-1))
            a=[0]*5+[1]*5;rng.shuffle(a);L=set()
            for i in [None]+a:
                if i==0:h=(h+1)%5
                if i==1:k=(k+sgn)%5
                L.add((V[h],V[k]+n))
            W.append(L)
        if any(len(B)!=10 for B in W) or W[0]&W[1]:continue
        for j in (0,1):
            B=P[j]|{(u+n,v+n) for u,v in P[j]}|W[j]
            g=nx.Graph(sorted(B));s,R=nx.check_planarity(g);assert s
            Z=[list(R.neighbors_cw_order(u)) for u in range(2*n)];L=faces(Z)
            assert len(B)==3*(2*n)-6 and all(len(T)==3 for T in L)
            Q.append((B,{face(*T) for T in L}))
        return Q
    raise RuntimeError('no literal saturated stitching')
def main():
    a=argparse.ArgumentParser();a.add_argument('input',type=Path);a.add_argument('--out',type=Path,required=True);a.add_argument('--seed',type=int,default=1710);a.add_argument('--seconds',type=float,default=125);r=a.parse_args()
    q=json.loads(r.input.read_text());n=q['n'];N=2*n;o=r.out;o.mkdir(exist_ok=True,parents=True);T=time.monotonic()+r.seconds
    rng=random.Random(r.seed);S=collections.Counter();fixed=(1<<n)-1;hist=set();best=-1000
    def write(st): (o/'status.json').write_text(json.dumps(dict(state=st,counts=dict(S),best=best)))
    def geom(E):
        A=adj(N,E);C=core(A,9)
        return (2.1*C.bit_count()+.7*(C&fixed).bit_count()-sum(max(0,9-z.bit_count())**2 for z in A)),A,C
    for start_id in range(100000):
        if time.monotonic()>T-.5:break
        R=start(q,rng);E=[a for a,f in R];F=[f for a,f in R];S['saturated-starts']+=1
        G=E[0]|E[1];assert len(G)==120
        v,A,C=geom(G);P=[]
        b,c,*_=solve(N,G,9,1)
        assert b=='SAT'
        P.append(monochrome_mask(c))
        for t in range(1400):
            if time.monotonic()>T-.5:break
            j=rng.randrange(2);V=moves(F[j],E[j]);B=list(V)
            profiles=[]
            for u,v0 in rng.sample(B,min(len(B),7)):
                x,y=V[u,v0];m=edge(x,y);e=(u,v0)
                if x==y or m in G or v0<n or max(m)<n:continue
                # Keep the whole left old graph, including its induced nonedges.
                G0=(G-{e})|{m};h,a0,c0=geom(G0)
                s0=sum(not W&G0 for W in P)
                f0=F[j]-{face(u,v0,x),face(u,v0,y)}|{face(x,y,u),face(x,y,v0)}
                profiles.append((h-1.7*s0+rng.random()*2.1,h,a0,c0,e,m,G0,f0))
            if not profiles:continue
            score,h,a0,c0,e,m,G0,f0=max(profiles,key=lambda z:z[0])
            curr=v-1.7*sum(not W&G for W in P)
            temp=.27+4.2*(1-t/1400)
            if score<curr and rng.random()>math.exp((score-curr)/temp):continue
            v,A,C,G=h,a0,c0,G0;F[j]=f0;E[j]=(E[j]-{e})|{m};S['accepted']+=1
            if C==0:continue
            if C.bit_count()<21:continue # known order-twenty result guides expensive screens
            S['critical-order-pressure']+=1
            if v>best:
                best=v
                (o/'best-literal.json').write_text(json.dumps(dict(n=N,edges_part1=sorted(E[0]),edges_part2=sorted(E[1]),nine_core=C.bit_count(),degree=[x.bit_count() for x in A])))
            if any(not W&G for W in P):continue
            if rng.random()<.06:write('running')
            Z=frozenset(G)
            if Z in hist:continue
            hist.add(Z)
            b,c=color(A,9,7000);S['colour-queries']+=1
            if b!='SAT':
                b,c,*_=solve(N,G,9,min(3,max(.08,T-time.monotonic()-.25)))
            if b=='SAT':
                assert all(c[u]!=c[v] for u,v in G)
                W=monochrome_mask(c)
                if W not in P:P.append(W)
                P=P[-32:]
                continue
            if b=='UNKNOWN':
                S['colour-unknown']+=1;continue
            assert b=='UNSAT'
            assert not E[0]&E[1] and all(nx.check_planarity(nx.Graph(sorted(H)))[0] for H in E)
            b,c,*_=solve(N,G,10,max(.08,min(4,T-time.monotonic()-.2)))
            (o/('flip-reserve.json' if b=='SAT' else 'flip-needs-upper.json')).write_text(json.dumps(dict(n=N,edges_part1=sorted(E[0]),edges_part2=sorted(E[1]),colouring10=c)))
            write('found');print(dict(S),flush=True);return
        write('running')
    write('bounded');print(dict(S),best,flush=True)
if __name__=='__main__':main()
