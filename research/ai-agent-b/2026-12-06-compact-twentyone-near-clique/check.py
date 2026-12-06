"""Rebuild all order-21 near-clique scopes and externally replay DRAT."""
import argparse,itertools,json,subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool,CNF
from pysat.solvers import Solver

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
def partitions(k,H):
    F=[]
    def gen(i,A):
        if i==k:F.append(tuple(A));return
        for j,s in enumerate(A):
            if all(ed(i,h) not in H for h in s):
                A[j]=s+(i,);gen(i+1,A);A[j]=s
        gen(i+1,A+[(i,)])
    gen(0,[]);return F
class Master:
    def __init__(self,n,E,k,H,P):
        self.n=n;self.E=E;self.k=k;self.H=H;self.P=P
        self.F=[];self.pool=IDPool();V=self.pool.id;self.geom_flags=set()
        self.X={(i,j):V(('contact',i,j)) for i in range(n) for j in range(k)}
        self.lower=[9-sum(j in e for e in H) for j in range(k)]
        self.root_deficit=6*n-12-len(E);self.cap=6*(n+k)-12-len(E)-len(H);self.extra=self.cap-sum(self.lower)
        self.card(list(self.X.values()),self.cap)
        d=6*n-12-len(E)
        for s in range(1,min(3,k)+1):
            for J in itertools.combinations(range(k),s):
                self.card([self.X[u,j] for u in range(n) for j in J],
                    d+6*s-sum(e in H for e in clique(J)))
        for j,l in enumerate(self.lower):self.card([self.X[i,j] for i in range(n)],l,atleast=True)
        O={s:[U for U in itertools.combinations(range(n),s) if set(clique(U))<=E] for s in range(1,min(8,n)+1)}
        for j in range(1,min(8,k)+1):
            for Y in itertools.combinations(range(k),j):
                if not set(clique(Y))<=H:continue
                for U in O[9-j]:self.F.append([-self.X[u,v] for u in U for v in Y])
        if k>=9 and any(set(clique(Y))<=H for Y in itertools.combinations(range(k),9)):self.F.append([])
        for R in itertools.combinations(range(n),5):
            # Induced C5 is enough for the certified C5 join (K7-e) cut.
            Q={e for e in clique(R) if e in E}
            if len(Q)!=5 or any(sum(u in e for e in Q)!=2 for u in R):continue
            A=[u for u in range(n) if all(ed(u,v) in E for v in R)]
            for j in range(1,min(7,k)+1):
                for Y in itertools.combinations(range(k),j):
                    for U in itertools.combinations(A,7-j):
                        d=sum(e not in E for e in clique(U))+sum(e not in H for e in clique(Y))
                        if d>1:continue
                        C=[-self.X[u,y] for u in R for y in Y]
                        L=[-self.X[u,y] for u in U for y in Y]
                        if d:self.F.append(C+L)
                        elif not L:self.F.append(C)
                        else:
                            for a in range(len(L)):self.F.append(C+L[:a]+L[a+1:])
        self.separators()
        if n+k==21:
            # Smaller orders are nine-colourable, so a non-nine graph
            # here is vertex-critical even if it has redundant edges.
            for u in range(n):
                d=9-sum(u in e for e in self.E)
                self.card([self.X[u,j] for j in range(k)],d,atleast=True)
        if 21<=n+k<=24:
            # Published two-universal bound through order 24.
            U=[]
            for u in range(n):
                if sum(u in e for e in E)!=n-1:continue
                g=self.pool.id(('universal-old',u));U.append(g)
                self.F.append([g,*[-self.X[u,j] for j in range(k)]])
            for j in range(k):
                if sum(j in e for e in H)!=k-1:continue
                g=self.pool.id(('universal-new',j));U.append(g)
                self.F.append([g,*[-self.X[u,j] for u in range(n)]])
            self.card(U,1)
        # Use only verified permutations of the old and the new graphs.
        order=sorted(self.X)
        for a,b in itertools.combinations(range(n),2):
            f={a:b,b:a}
            if {ed(f.get(u,u),f.get(v,v)) for u,v in E}==E:
                self.lex(order,[(f.get(i,i),j) for i,j in order],('old',a,b))
        for a,b in itertools.combinations(range(k),2):
            f={a:b,b:a}
            if {ed(f.get(u,u),f.get(v,v)) for u,v in H}==H:
                self.lex(order,[(i,f.get(j,j)) for i,j in order],('new',a,b))
        for c in P:self.hall(c)
        if self.r_order21():self.critical_deletions()
    def r_order21(self):
        return self.n+self.k==21
    def critical_deletions(self):
        # Every deletion gives order 20. Encode one actual extension of an
        # old palette to each new-vertex deletion, without choosing which.
        n,k=self.n,self.k;V=self.pool.id
        for drop in range(k):
            N=[j for j in range(k) if j!=drop]
            p=[V(('old-palette-after-delete',drop,i)) for i in range(len(self.P))]
            self.F.append(p)
            C={}
            for j in N:
                L=[V(('place-after-delete',drop,j,c)) for c in range(9)]
                self.F.append(L);self.card(L,1)
                for c,z in enumerate(L):C[j,c]=z
            for j,l in self.H:
                if drop in (j,l):continue
                self.F.extend([-C[j,c],-C[l,c]] for c in range(9))
            for i,q in enumerate(self.P):
                self.F.extend([-p[i],-C[j,q[u]],-self.X[u,j]] for j in N for u in range(n))
    def separators(self):
        # In a triangulation, deleting a set whose induced edges form a
        # forest leaves its graph connected. For both pages to triangulate
        # around two separated sides, the common boundary must contain
        # two edge-disjoint cycles.
        n=self.n;A=[0]*n
        for u,v in self.E:A[u]|=1<<v;A[v]|=1<<u
        full=(1<<n)-1;R=[[],[]]
        for S in range(full):
            W=S;c=0
            e=sum((A[u]&S).bit_count() for u in range(n) if S>>u&1)//2
            while W:
                Q=W&-W;W^=Q;c+=1
                while Q:
                    u=(Q&-Q).bit_length()-1;Q^=1<<u
                    K=A[u]&W;W^=K;Q|=K
            b=e-S.bit_count()+c
            if b<=1:R[b].append(S)
        for b in range(2):
            L=[];g=self.pool.id(('separator-deficit',b))
            self.card(list(self.X.values()),self.cap-(2-b),g=g)
            for S in sorted(R[b],key=lambda x:(-x.bit_count(),x)):
                if any(S&U==S for U in L):continue
                L.append(S)
                self.F.append([g,*[self.X[u,v] for u in range(n) if not (S>>u&1) for v in range(self.k)]])
    def lex(self,L,R,t):
        p=None
        for i,(x,y) in enumerate(zip(L,R)):
            a,b=self.X[x],self.X[y]
            if a==b:continue
            z=self.pool.id(('lex',t,i));F=self.F
            F.append(([-p] if p else [])+[-a,b])
            F.extend([[-z,-a,b],[-z,a,-b]])
            if p:F.extend([[-z,p],[-p,-a,-b,z],[-p,a,b,z]])
            else:F.extend([[-a,-b,z],[a,b,z]])
            p=z
    def card(self,L,b,atleast=False,g=None):
        if not atleast and b>=len(L) or atleast and b<=0:return
        if b<0 or atleast and b>len(L):F=[[]]
        else:F=(CardEnc.atleast if atleast else CardEnc.atmost)(L,bound=b,vpool=self.pool,encoding=EncType.seqcounter).clauses
        self.F.extend(F if g is None else [[-g,*x] for x in F])
    def hall(self,c):
        V=self.pool.id;F=self.F;assert all(c[u]!=c[v] for u,v in self.E)
        W={}
        for L in partitions(self.k,self.H):
            if len(L)>9:continue
            D=[]
            for s in range(1,len(L)+1):
                t=10-s
                if t<=0:continue
                for U in itertools.combinations(L,s):
                    if any(t>6*len(b)+self.root_deficit for b in U):continue
                    if sum(max(0,t-sum(self.lower[j] for j in b)) for b in U)>self.extra:continue
                    g=V(('fail',c,U));D.append(g)
                    if g in W:continue
                    W[g]=True
                    B=[]
                    for i in range(9):
                        z=V(('allseen',c,U,i));B.append(z)
                        for b in U:
                            F.append([-z,*[self.X[u,j] for u in range(self.n) if c[u]==i for j in b]])
                    self.card(B,t,atleast=True,g=g)
            F.append(D)
    def strengthened_geometry(self,G,typ,A):
        # Generalize a validated density/face obstruction: use the same
        # induced core, cardinal thresholds and a subset of its boundary.
        start=len(self.F);S=set(A['vertices']);N=self.n+self.k;n=self.n
        R=[(u,j,x) for (u,j),x in self.X.items() if u in S and n+j in S]
        L=[x for u,j,x in R];fixed=A['edges']-sum((u,n+j) in G for u,j,x in R)
        cap=6*len(S)-12-fixed
        if typ=='density':
            self.card(L,cap);return self.F[start:]
        d=A['old_deficit'];need=A['required_delta'];B=set(A['boundary'])
        def h(key,Q,c,al=False):
            y=self.pool.id(('computed-geometry',key))
            if y not in self.geom_flags:
                self.geom_flags.add(y);self.card(Q,c,atleast=al,g=y)
            return y
        boundary=[x for (u,j),x in self.X.items() if
            ((u in S)!=(n+j in S) and (u if u in S else n+j) not in B) or
            (u in B and n+j in B and (u,n+j) not in G)]
        V=[h(('below-core',tuple(sorted(S)),cap-d-1),L,cap-d-1),
           h(('above-core',tuple(sorted(S)),cap-d+1),L,cap-d+1,True),
           h(('global-below',self.cap-need),list(self.X.values()),self.cap-need)]
        self.F.append(V+boundary)
        return self.F[start:]
    def graph(self,M):
        return self.E|{(self.n+u,self.n+v) for u,v in self.H}|{(u,self.n+j) for (u,j),x in self.X.items() if x in M}
    def block(self,G,hereditary):
        return [-x if (u,self.n+j) in G else x for (u,j),x in self.X.items() if not hereditary or (u,self.n+j) in G]
def arithmetic(n,G,typ,S):
    assert S and S<1<<n
    R={u for u in range(n) if S>>u&1}
    E={e for e in G if set(e)<=R};m=len(E);r=len(R)
    if typ=='density':
        assert r>=3 and m>6*r-12
        return dict(vertices=sorted(R),edges=m)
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


def main():
    a=argparse.ArgumentParser();a.add_argument('checker',type=Path);a.add_argument('--case',type=int);r=a.parse_args()
    p=Path(__file__).resolve().parent
    q=json.loads((p.parent/'2026-12-06-compact-nine-colour-control'/'control.json').read_text())
    E={tuple(e) for j in (1,2) for e in q[f'edges_part{j}']};assert q['n']==12 and len(E)==59
    P=colours(12,E);assert len(P)==6
    z=json.loads((p/'receipt.json').read_text());assert [x['deficit'] for x in z['scopes']]==[0,1,2,2,3,3,3,3,3]
    allowed=[[],[(0,1)],[(0,1),(0,2)],[(0,1),(2,3)],
             [(0,1),(0,2),(0,3)],[(0,1),(0,2),(1,2)],[(0,1),(1,2),(2,3)],
             [(0,1),(1,2),(3,4)],[(0,1),(2,3),(4,5)]]
    seen=set()
    with TemporaryDirectory() as d:
        f=Path(d)/'master.cnf';g=Path(d)/'master.drat'
        for S in z['scopes']:
            H={tuple(e) for e in S['internal']};D=set(clique(range(9)))-H
            deg=tuple(sorted(sum(u in e for e in D) for u in range(9)))
            key=(len(D),deg);assert key not in seen;seen.add(key)
            assert any(key==(len(X),tuple(sorted(sum(u in e for e in X) for u in range(9)))) for X in allowed)
            if r.case is not None and r.case!=S['i']:continue
            M=Master(12,E,9,H,P)
            for w in S['witnesses']:
                G={tuple(e) for e in w['edges']};typ,mask=w['witness']
                y=arithmetic(21,G,typ,mask);assert y==w['audit']
                M.strengthened_geometry(G,typ,y)
            if [] in M.F:
                print('static',S['i'],len(M.F),flush=True);continue
            with Solver(name='g4',bootstrap_with=M.F,with_proof=True) as s:
                assert s.solve() is False
                pr=s.get_proof()
            if not pr or pr[-1].strip()!='0':pr.append('0')
            CNF(from_clauses=M.F).to_file(str(f));g.write_text('\n'.join(pr)+'\n')
            b=subprocess.run([str(r.checker.resolve()),str(f),str(g)],capture_output=True,text=True,check=True)
            assert 's VERIFIED' in b.stdout
            print('verified',S['i'],len(M.F),flush=True)
    assert len(seen)==9
if __name__=='__main__':main()
