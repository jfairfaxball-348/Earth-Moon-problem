"""Topology-first compact triple donor assembly with real two-page edge flips."""
import argparse,collections,itertools,json,math,random,time
from pathlib import Path
import networkx as nx
import importlib.util
from itertools import combinations
def edge(u,v):return (min(u,v),max(u,v))
def ed(u,v):return edge(u,v)
def clique(S):return tuple(combinations(S,2))
_source=Path(__file__).resolve().parent.parent/'2026-12-06-compact-saturated-flip-scout'/'scout.py'
_spec=importlib.util.spec_from_file_location('compact_scout',_source)
_m=importlib.util.module_from_spec(_spec);_spec.loader.exec_module(_m)
faces,adj,core,color,face,monochrome_mask,moves,solve=(
    _m.faces,_m.adj,_m.core,_m.color,_m.face,_m.monochrome_mask,_m.moves,_m.solve
)

def donor(z):
    n=z['n'];E=[{tuple(e) for e in z[f'edges_part{k}']} for k in (1,2)]
    P=z.get('ports') or list(itertools.product(*[faces(r) for r in z['rotations']]))
    A=set.union(*E);low={u for u in range(n) if sum(u in e for e in A)<9}
    P=[tuple(tuple(p) for p in W) for W in P
       if len(W[0])==3*n-3-len(E[0]) and len(W[1])==3*n-3-len(E[1])
       and (n==11 or low<=set(W[0])|set(W[1]))]
    assert len(A)==(50 if n==11 else 59)
    if n==11:assert A=={(a,b) for a,b in itertools.combinations(range(11),2) if b>=5 or b-a in (1,4)}
    return E,P
def split(V,r):
    h,k=sorted(r.sample(range(len(V)),2))
    return V[h:k+1],V[h::-1]+V[:k-1:-1]

def band(A,B,r):
    D=[0]*(len(A)-1)+[1]*(len(B)-1);r.shuffle(D)
    h=k=0;P={edge(A[0],B[0])}
    for x in D:
        if x==0:h+=1
        else:k+=1
        P.add(edge(A[h],B[k]))
    assert len(P)==len(A)+len(B)-1
    return P

def build(Q,r,n):
    N=3*n
    for _ in range(700):
        T=[r.choice(Q) for i in range(3)];P=[r.choice(V) for U,V in T]
        X=[];Y=[]
        for j in (0,1):
            B=[split(tuple(v+n*i for v in P[i][j]),r) for i in range(3)]
            L=set().union(*(band(B[i][0],B[(i+1)%3][1],r) for i in range(3)))
            if j and L&Y[0]:break
            Y.append(L)
            for i,(U,V) in enumerate(T):L|={(a+n*i,b+n*i) for a,b in U[j]}
            assert len(L)==3*N-6
            b,R=nx.check_planarity(nx.Graph(sorted(L)))
            if not b:break
            F=faces([list(R.neighbors_cw_order(u)) for u in range(N)])
            assert len(F)==2*N-4 and all(len(V)==3 for V in F)
            X.append((L,{face(*f) for f in F}))
        if len(X)==2:
            assert not X[0][0]&X[1][0]
            return X
    raise RuntimeError('could not stitch literal compact triplet')

def main():
    a=argparse.ArgumentParser();a.add_argument('root',type=Path);a.add_argument('--sockets',type=Path);a.add_argument('--out',type=Path,required=True);a.add_argument('--seconds',type=float,default=155);a.add_argument('--seed',type=int,default=174033);a.add_argument('--unlock',action='store_true');r=a.parse_args()
    q=json.loads(r.root.read_text());T=time.monotonic()+r.seconds;rng=random.Random(r.seed);o=r.out;o.mkdir(exist_ok=True,parents=True);Q=[];n=q['n'];N=3*n;assert n in (11,12)
    U=[q]
    if r.sockets and r.sockets.is_dir():U.extend(json.loads(v.read_text()) for v in sorted(r.sockets.glob('port-*.json')))
    for q in U:
        e,p=donor(q)
        if p:Q.append((e,p))
    assert Q;S=collections.Counter();H=set();best=-1000;fixed=(1<<n)-1
    def geom(E):
        A=adj(N,E);d=[u.bit_count() for u in A];C=core(A,9)
        v=2.4*C.bit_count()+.6*(C&fixed).bit_count()-.85*sum(max(0,9-z)**2 for z in d)
        return v,A,C,d
    def save(st): (o/'status.json').write_text(json.dumps(dict(state=st,counts=dict(S),best=best,donors=len(Q))))
    for it in range(50000):
        if time.monotonic()>T-.6:break
        Q0=build(Q,rng,n);E=[v for v,w in Q0];F=[w for v,w in Q0];G=E[0]|E[1];assert len(G)==6*N-12
        g,A,C,d=geom(G);P=[];H.clear()
        if n==12:assert min(d)>=9
        b,c,*_=solve(N,G,9,min(1,max(.07,T-time.monotonic()-.2)));S['starts']+=1
        if b=='SAT':P.append(monochrome_mask(c))
        else:
            if b=='UNSAT':
                x,c,*_=solve(N,G,10,4)
                (o/('triple-reserve.json' if x=='SAT' else 'triple-needs-upper.json')).write_text(json.dumps(dict(n=N,edges_part1=sorted(E[0]),edges_part2=sorted(E[1]),colouring10=c)))
                save('reserve');return
            S['start-unknown']+=1
        for t in range(950):
            if time.monotonic()>T-.55:break
            j=rng.randrange(2);U=moves(F[j],E[j]);V=None;L=list(U);D=[]
            for a,b in rng.sample(L,7):
                x,y=U[a,b];m=edge(x,y);z=(a,b)
                if x==y or m in E[j]:continue
                if m in E[1-j]:
                    if V is None:V=moves(F[1-j],E[1-j])
                    if edge(*V[m])!=z:continue
                    swap=True;G0=G;v,a0,c0,d0=g,A,C,d
                else:
                    if not r.unlock and (b<n or max(m)<n):continue
                    swap=False;G0=(G-{z})|{m};v,a0,c0,d0=geom(G0)
                h=v-1.25*sum(not C0&G0 for C0 in P)+rng.random()*1.5
                D.append((h,v,a0,c0,d0,z,m,G0,swap))
            if not D:continue
            h,v,a0,c0,d0,z,m,G0,s=max(D,key=lambda w:w[0]);curr=g-1.25*sum(not C0&G for C0 in P)
            temp=.35+4*(1-t/950)
            if h<curr and rng.random()>math.exp((h-curr)/temp):continue
            a,b=z;x,y=m
            F[j]=(F[j]-{face(a,b,x),face(a,b,y)})|{face(x,y,a),face(x,y,b)}
            E[j]=(E[j]-{z})|{m}
            if s:
                F[1-j]=(F[1-j]-{face(x,y,a),face(x,y,b)})|{face(a,b,x),face(a,b,y)}
                E[1-j]=(E[1-j]-{m})|{z}
                S['ownership-swaps']+=1
            S['accepted']+=1;g,A,C,d,G=v,a0,c0,d0,G0
            if C.bit_count()<21:continue
            S['critical-order-pressure']+=1
            if g>best:
                best=g
                (o/'best-literal.json').write_text(json.dumps(dict(n=N,edges_part1=sorted(E[0]),edges_part2=sorted(E[1]),nine_core=C.bit_count(),degree=d,score=g)))
            if any(not C0&G for C0 in P):continue
            Z=frozenset(G)
            if Z in H:continue
            H.add(Z);S['colour-queries']+=1
            b,c=color(A,9,6300)
            if b!='SAT':b,c,*_=solve(N,G,9,min(3,max(.08,T-time.monotonic()-.2)))
            if b=='SAT':
                assert all(c[u]!=c[v] for u,v in G)
                z=monochrome_mask(c)
                if z not in P:P.append(z)
                P=P[-28:]
                continue
            if b=='UNKNOWN':S['colour-unknown']+=1;continue
            assert b=='UNSAT' and not E[0]&E[1] and all(nx.check_planarity(nx.Graph(sorted(T))) [0] for T in E)
            b,c,*_=solve(N,G,10,min(5,max(.08,T-time.monotonic()-.2)))
            (o/('triple-reserve.json' if b=='SAT' else 'triple-needs-upper.json')).write_text(json.dumps(dict(n=N,edges_part1=sorted(E[0]),edges_part2=sorted(E[1]),colouring10=c)))
            save('reserve');print(dict(S),flush=True);return
        save('running')
    save('bounded');print(dict(S),best,flush=True)
if __name__=='__main__':main()
