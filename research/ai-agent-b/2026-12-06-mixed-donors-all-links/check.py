"""Regenerate the all-link mixed compact refutation from the checked cuts."""
import argparse,itertools,json,subprocess,threading
from pathlib import Path
import networkx as nx
from pysat.formula import IDPool
from pysat.card import CardEnc,EncType

def ed(u,v):return tuple(sorted((u,v)))
def clique(S):return tuple(itertools.combinations(S,2))
def colours(n,E):
    V=sorted(range(n),key=lambda u:(-sum(u in e for e in E),u));A=[-1]*n;P=[]
    def gen(i,h):
        if i==n:
            P.append(tuple(A));return
        u=V[i];ban={A[v] for v in V[:i] if ed(u,v) in E}
        for j in range(min(h+1,9)):
            if j not in ban:A[u]=j;gen(i+1,max(h,j+1))
    gen(0,0);return P

def get(path):
    q=json.loads(Path(path).read_text());return q['n'],{tuple(e) for j in (1,2) for e in q[f'edges_part{j}']}
class Master:
    def __init__(self,n,E,m,H,k9=True,geometry=True):
        self.n=n;self.m=m;self.E=E;self.H=H;self.pool=IDPool();V=self.pool.id
        self.F=[];self.gf=set();self.X={(u,v):V(('cross',u,v)) for u in range(n) for v in range(m)}
        self.deficits=6*n-12-len(E),6*m-12-len(H)
        self.limit=12+sum(self.deficits);self.Q=set()
        self.card(self.X.values(),self.limit)
        if n==11 and m==12 and len(H)>=58 and E=={(u,v)for u,v in itertools.combinations(range(11),2) if v>=5 or v-u in (1,4)}:
            # Each right donor page is connected. Rim smoothing on the
            # left Q allows it at most two rim contacts in each page.
            Y=[]
            for u in range(5):
                z=V(('untouched-rim',u));Y.append(z)
                self.F.extend([-z,-self.X[u,v]] for v in range(m))
            self.F.append(Y)
        if n==m==11 and len(E)==len(H)==50:
            # In the compact eleven/eleven mode, <=15 contacts admit
            # the matched singleton palette argument in registration.
            U=CardEnc.atleast(list(self.X.values()),bound=16,vpool=self.pool,encoding=EncType.seqcounter)
            self.F.extend(U.clauses)
        for j,(N,B,d) in enumerate(((n,E,self.deficits[1]),(m,H,self.deficits[0]))):
            for s in range(1,4):
                for S in itertools.combinations(range(N),s):
                    c=6*s+d-sum(e in B for e in clique(S))
                    self.card((w for e,w in self.X.items() if e[j] in S),c)
        if k9:
            LA={i:[S for S in itertools.combinations(range(n),i) if set(clique(S))<=E] for i in range(1,9)}
            LB={i:[S for S in itertools.combinations(range(m),i) if set(clique(S))<=H] for i in range(1,9)}
            for i in range(1,9):
                self.F.extend([-self.X[u,v] for u in S for v in T] for S in LA[i] for T in LB[9-i])
        if geometry:
            self.seams(0,n,E);self.seams(1,m,H)
            self.cores(0,n,E,m,H);self.cores(1,m,H,n,E)
        L=sorted(self.X)
        for j,(k,G) in enumerate(((n,E),(m,H))):
            for u,v in itertools.combinations(range(k),2):
                f={u:v,v:u}
                if any(ed(f.get(a,a),f.get(b,b)) not in G for a,b in G):continue
                R=[(f.get(a,a),b) if j==0 else (a,f.get(b,b)) for a,b in L]
                self.lex(L,R,(j,u,v))
        self.C0=colours(n,E);self.C1=colours(m,H)
        self.S=[k for k in range(1,10) if k*(10-k)<=self.limit]
    def card(self,L,c,g=None):
        L=list(L)
        if c>=len(L):return
        F=[[]] if c<0 else CardEnc.atmost(L,bound=c,vpool=self.pool,encoding=EncType.seqcounter).clauses
        self.F.extend(F if not g else [[-g,*z] for z in F])
    def lex(self,L,R,key):
        p=None
        for i,(u,v) in enumerate(zip(L,R)):
            if u==v:continue
            a,b=self.X[u],self.X[v];z=self.pool.id(('lex',key,i));F=self.F
            F.append(([-p] if p else [])+[-a,b])
            F.extend([[-z,-a,b],[-z,a,-b]])
            if p:F.extend([[-z,p],[-p,-a,-b,z],[-p,a,b,z]])
            else:F.extend([[-a,-b,z],[a,b,z]])
            p=z
    def seams(self,j,n,E):
        R=[[],[]];A=[0]*n
        for u,v in E:A[u]|=1<<v;A[v]|=1<<u
        for S in range((1<<n)-1):
            W=S;c=0;e=sum((A[u]&S).bit_count() for u in range(n) if S>>u&1)//2
            while W:
                Q=W&-W;W^=Q;c+=1
                while Q:
                    u=(Q&-Q).bit_length()-1;Q^=1<<u;K=A[u]&W;W^=K;Q|=K
            r=e-S.bit_count()+c
            if r<=1:R[r].append(S)
        for r in range(2):
            g=self.pool.id(('separator',j,r));L=[]
            self.card(self.X.values(),self.limit-2+r,g)
            for S in sorted(R[r],key=lambda x:-x.bit_count()):
                if any(S&U==S for U in L):continue
                L.append(S);self.F.append([g,*[x for e,x in self.X.items() if not(S>>e[j]&1)]])
    def cores(self,j,n,E,m,H):
        def get(a,b):return self.X[(a,b) if j==0 else (b,a)]
        for R in itertools.combinations(range(n),5):
            S={e for e in clique(R) if e in E}
            if len(S)!=5 or any(sum(u in e for e in S)!=2 for u in R):continue
            A=[u for u in range(n) if all(ed(u,v) in E for v in R)]
            for s in range(1,8):
                for Y in itertools.combinations(range(m),s):
                    d0=sum(e not in H for e in clique(Y))
                    if d0>1:continue
                    for U in itertools.combinations(A,7-s):
                        d=d0+sum(e not in E for e in clique(U))
                        if d>1:continue
                        F=[-get(u,v) for u in R for v in Y]
                        L=[-get(u,v) for u in U for v in Y]
                        if d or not L:self.F.append(F+L)
                        else:
                            for w in L:self.F.append(F+[x for x in L if x!=w])
    def ban(self,a,b):
        a=tuple(a);b=tuple(b);V=self.pool.id
        if (a,b) in self.Q:return []
        self.Q.add((a,b));old=len(self.F);F=self.F
        A=[tuple(u for u,c in enumerate(a) if c==i) for i in range(9)]
        B=[tuple(v for v,c in enumerate(b) if c==i) for i in range(9)]
        def e(S,T):
            k=('covered',S,T)
            if k in self.pool.obj2id:return V(k)
            v=V(k);X=[self.X[u,w] for u in S for w in T];F.append([-v,*X]);F.extend([-x,v] for x in X);return v
        D=[]
        for s in self.S:
            for S in itertools.combinations(A,s):
                for T in itertools.combinations(B,10-s):
                    k=('rect',S,T)
                    rec=k not in self.pool.obj2id;g=V(k);D.append(g)
                    if rec:F.extend([-g,e(X,Y)] for X in S for Y in T)
        F.append(D);return F[old:]
    def geometry(self,Z,typ,A):
        start=len(self.F);n=self.n;S=set(A['vertices'])
        R=[(u,v,x) for (u,v),x in self.X.items() if u in S and n+v in S]
        L=[x for u,v,x in R];fixed=A['edges']-sum((u,v) in Z for u,v,x in R)
        cap=6*len(S)-12-fixed
        if typ=='density':
            self.card(L,cap);return self.F[start:]
        d=A.get('old_deficit');need=A['required_delta'];B=set(A['boundary'])
        def bound(key,L,c,lower=False):
            g=self.pool.id(('geometry',key))
            if g not in self.gf:
                self.gf.add(g)
                if lower:
                    if c>len(L):self.F.append([-g])
                    elif c>0:self.F.extend([-g,*C] for C in CardEnc.atleast(L,bound=c,vpool=self.pool,encoding=EncType.seqcounter).clauses)
                else:self.card(L,c,g)
            return g
        X=[w for (u,v),w in self.X.items() if
           ((u in S)!=(n+v in S) and (u if u in S else n+v) not in B) or
           (u in B and n+v in B and (u,v) not in Z)]
        a0=tuple(sorted(S));g=bound(('global<',self.limit-need),list(self.X.values()),self.limit-need)
        if typ=='cycle-boundary':
            v=A['threshold']-fixed
            self.F.append([bound(('cycle-core<',a0,v),L,v),g,*X])
            return self.F[start:]
        A=a0
        self.F.append([bound(('core<',A,cap-d-1),L,cap-d-1),
                       bound(('core>',A,cap-d+1),L,cap-d+1,True),g,*X])
        return self.F[start:]
    def graph(self,H):return self.E|{(u+self.n,v+self.n) for u,v in self.H}|{(u,v+self.n) for u,v in H}

def arithmetic(n,G,typ,S):
    assert S and S<1<<n
    R={u for u in range(n) if S>>u&1}
    E={e for e in G if set(e)<=R};m=len(E);r=len(R)
    if typ=='density':
        assert r>=3 and m>6*r-12
        return dict(vertices=sorted(R),edges=m)
    if typ=='cycle-boundary':
        assert 4<=r<n and m>4*r-7
        B={u for u in R if any(ed(u,v) in G for v in set(range(n))-R)}
        W=nx.Graph();W.add_nodes_from(B);W.add_edges_from(e for e in E if set(e)<=B)
        rank=W.number_of_edges()-len(B)+nx.number_connected_components(W)
        D=6*n-12-len(G)
        assert rank<=1 and D<2-rank
        return dict(vertices=sorted(R),edges=m,boundary=sorted(B),boundary_rank=rank,threshold=4*r-7,delta=D,required_delta=2-rank)
    assert typ in ('face','face1') and 4<=r<n
    d=int(typ=='face1')
    assert m==6*r-12-d
    B={u for u in R if any(ed(u,v) in G for v in set(range(n))-R)}
    Q=[(k,set(itertools.combinations(W,2))) for k in range(4) for W in itertools.combinations(sorted(B),k) if set(itertools.combinations(W,2))<=E]
    Z=Q.copy()
    if d:
        Z.extend((k,set()) for k in range(min(2,len(B))+1))
        for k in (3,4):
            for W in itertools.permutations(sorted(B),k):
                F={ed(u,v) for u,v in zip(W,W[1:]+(W[:1] if k==4 else ()))}
                if F<=E:Z.append((k,F))
    t=max(a+b for a,F in Q for b,H in Z if not F&H)
    D=6*n-12-len(G)
    assert D<d+6-t
    return dict(vertices=sorted(R),edges=m,boundary=sorted(B),corner_sum=t,delta=D,required_delta=d+6-t,old_deficit=d)

def proof(F,target,checker,seconds=None):
    from pysat.solvers import Solver
    from pysat.formula import CNF
    z=CNF(from_clauses=F);f=target/'replay.cnf';p=target/'replay.drat';z.to_file(str(f))
    with Solver(name='g4',bootstrap_with=F,with_proof=True) as s:
        if seconds is None:b=s.solve()
        else:
            t=threading.Timer(max(.02,seconds),s.interrupt);t.daemon=True;t.start()
            try:b=s.solve_limited(expect_interrupt=True)
            finally:t.cancel()
        if b is None:
            f.unlink();return None
        assert b is False
        P=s.get_proof() or []
        if not P or P[-1].strip()!='0':P.append('0')
    p.write_text('\n'.join(P)+'\n')
    r=subprocess.run([checker,str(f),str(p)],text=True,capture_output=True,check=True)
    assert 's VERIFIED' in r.stdout,r.stdout[-600:]
    import hashlib
    info=dict(clauses=len(F),proof_sha256=hashlib.sha256(p.read_bytes()).hexdigest())
    f.unlink();p.unlink();return info

def main():
    a=argparse.ArgumentParser();a.add_argument('checker');a.add_argument('--out',type=Path,default=Path('replay'));a.add_argument('--seconds',type=int);r=a.parse_args()
    P=Path(__file__).resolve().parent
    n,E=get(P/'../2026-12-06-eleven-label-nine-critical-control/control.json')
    m,H=get(P/'../2026-12-06-compact-nine-colour-control/control.json')
    assert (n,len(E),m,len(H))==(11,50,12,59)
    M=Master(n,E,m,H);z=json.loads((P/'cuts.json').read_text())
    assert len(M.C0)==5 and len(M.C1)==6 and M.limit==17
    assert len(z['palette_pairs'])==17 and len(z['geometry'])==21
    for u,v in z['palette_pairs']:
        assert tuple(u) in M.C0 and tuple(v) in M.C1
        M.ban(u,v)
    for w in z['geometry']:
        A={tuple(e) for e in w['contacts']};k,S=w['witness'];b=arithmetic(23,M.graph(A),k,S);assert b==w['audit']
        M.geometry(A,k,b)
    assert len(M.F)==785015
    r.out.mkdir(exist_ok=True,parents=True)
    print('reconstructed clauses',len(M.F),flush=True)
    b=proof(M.F,r.out,r.checker,r.seconds)
    if b is None: raise SystemExit('UNKNOWN: proof generation did not finish')
    (r.out/'verification.json').write_text(json.dumps(b));print(b,flush=True)
if __name__=='__main__':main()
