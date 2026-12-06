"""Replay the nine proper-subset missing-edge shapes with external DRAT."""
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
        self.F=[];self.pool=IDPool();V=self.pool.id
        self.X={(i,j):V(('contact',i,j)) for i in range(n) for j in range(k)}
        self.lower=[9-sum(j in e for e in H) for j in range(k)]
        self.cap=6*(n+k)-12-len(E)-len(H);self.extra=self.cap-sum(self.lower)
        self.card(list(self.X.values()),self.cap)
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
            D=[]
            for s in range(1,len(L)+1):
                t=10-s
                if t<=0:continue
                for U in itertools.combinations(L,s):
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

def main():
    ap=argparse.ArgumentParser();ap.add_argument('checker',type=Path);a=ap.parse_args()
    q=json.loads((Path(__file__).resolve().parent.parent/'2026-12-06-eleven-label-nine-critical-control'/'control.json').read_text())
    E={tuple(e) for i in (1,2) for e in q[f'edges_part{i}']};n=q['n'];assert n==11 and len(E)==50
    P=colours(n,E);assert len(P)==5 and all(set(c)==set(range(9)) for c in P)
    shapes=[[],[(0,1)],[(0,1),(1,2)],[(0,1),(2,3)],
            [(0,1),(1,2),(2,3)],[(0,1),(0,2),(0,3)],[(0,1),(1,2),(0,2)],
            [(0,1),(1,2),(3,4)],[(0,1),(2,3),(4,5)]]
    with TemporaryDirectory() as d:
        f=Path(d)/'case.cnf';r=Path(d)/'case.drat'
        for i,S in enumerate(shapes):
            H=set(clique(range(7)))-set(S);M=Master(n,E,7,H,P)
            with Solver(name='g4',bootstrap_with=M.F,with_proof=True) as s:
                assert s.solve() is False
                proof=s.get_proof()
            if not proof or proof[-1].strip()!='0':proof.append('0')
            CNF(from_clauses=M.F).to_file(str(f));r.write_text('\n'.join(proof)+'\n')
            v=subprocess.run([str(a.checker.resolve()),str(f),str(r)],capture_output=True,text=True,check=True)
            assert 's VERIFIED' in v.stdout
            print('verified',i,len(S),len(M.F),flush=True)
if __name__=='__main__':main()
