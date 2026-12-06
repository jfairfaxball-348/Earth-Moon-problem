"""Regenerate each one-vertex overlap master and externally check DRAT."""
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
class Master:
    def __init__(self,E,h,i):
        self.E=E;self.h=h;self.i=i;self.F=[];self.pool=IDPool();V=self.pool.id
        A=[u for u in range(11) if u!=h];B=[v for v in range(11) if v!=i]
        self.X={(u,v):V(('x',u,v)) for u in A for v in B}
        self.map={i:h,**{v:11+j for j,v in enumerate(B)}}
        self.old=E|{ed(self.map[u],self.map[v]) for u,v in E};assert len(self.old)==100
        self.card(self.X.values(),14)
        for t,(L,s) in enumerate(((A,h),(B,i))):
            for u in L:
                K=[x for e,x in self.X.items() if e[t]==u]
                if sum(u in e for e in E)==8:self.F.append(K)
                self.card(K,10-int(ed(u,s) in E))
            for j in (2,3):
                for U in itertools.combinations(L,j):
                    self.card([x for e,x in self.X.items() if e[t] in U],
                              4+6*j-sum(e in E for e in clique(tuple(sorted(U+(s,))))))
        X={j:[S for S in itertools.combinations(A,j) if set(clique(S))<=E] for j in range(1,9)}
        Y={j:[S for S in itertools.combinations(B,j) if set(clique(S))<=E] for j in range(1,9)}
        for a in range(1,9):
            for U in X[a]:
                self.F.extend([-self.X[u,v] for u in U for v in W] for W in Y[9-a])
                if a<8 and all(ed(u,h) in E for u in U):
                    self.F.extend([-self.X[u,v] for u in U for v in W] for W in Y[8-a] if all(ed(v,i) in E for v in W))
        order=sorted(self.X)
        for t,L in enumerate((A,B)):
            for a,b in itertools.combinations(L,2):
                f={a:b,b:a}
                if any(ed(f.get(u,u),f.get(v,v)) not in E for u,v in E):continue
                self.lex(order,[(f.get(u,u),v) if not t else (u,f.get(v,v)) for u,v in order],(t,a,b))
        self.P=colours(11,E);assert len(self.P)==5
        for A,B in itertools.product(self.P,repeat=2):self.ban(A,B)
    def card(self,L,b):
        L=list(L)
        if b<len(L):self.F.extend(CardEnc.atmost(L,bound=b,vpool=self.pool,encoding=EncType.seqcounter).clauses)
    def lex(self,L,R,t):
        p=None
        for j,(u,v) in enumerate(zip(L,R)):
            if u==v:continue
            a,b=self.X[u],self.X[v];g=self.pool.id(('lex',t,j))
            self.F.extend([( [] if p is None else [-p])+[-a,b],[-g,-a,b],[-g,a,-b]])
            if p:self.F.extend([[-g,p],[-p,-a,-b,g],[-p,a,b,g]])
            else:self.F.extend([[-a,-b,g],[a,b,g]])
            p=g
    def ban(self,A,B):
        h,i=self.h,self.i;C=A[h];D=B[i];F=self.F;V=self.pool.id
        W=[[u for u in range(11) if A[u]==c and u!=h] for c in range(9)]
        Z=[[v for v in range(11) if B[v]==c and v!=i] for c in range(9)]
        L=[]
        for r in (1,2,7,8):
            for Q in itertools.combinations((c for c in range(9) if c!=C),r):
                for R in itertools.combinations((c for c in range(9) if c!=D),9-r):
                    L0=tuple(tuple(W[q]) for q in Q);R0=tuple(tuple(Z[q]) for q in R)
                    key=('rect',L0,R0);new=key not in self.pool.obj2id
                    g=V(key);L.append(g)
                    if new:
                        for U in L0:
                            for V0 in R0:
                                F.append([-g,*[self.X[u,v] for u in U for v in V0]])
        # The single aligned old port colour has fixed partners: an old
        # cross edge inside that class blocks this pair without a rectangle.
        F.append(L+[self.X[u,v] for u in W[C] for v in Z[D]])
    def graph(self,Z):return self.old|{(u,self.map[v]) for u,v in Z}

def main():
    a=argparse.ArgumentParser();a.add_argument('checker',type=Path);a.add_argument('--case');q=a.parse_args()
    R=Path(__file__).resolve().parent.parent
    Z=json.loads((R/'2026-12-06-eleven-label-nine-critical-control'/'control.json').read_text())
    E={tuple(e) for j in (1,2) for e in Z[f'edges_part{j}']};assert Z['n']==11 and len(E)==50
    with TemporaryDirectory() as d:
        f=Path(d)/'master.cnf';r=Path(d)/'refute.drat'
        for h,i in ((5,5),(5,0),(0,0)):
            if q.case and q.case!=f'{h}-{i}':continue
            M=Master(E,h,i)
            if h==i==5:M.F.extend(CardEnc.atleast(list(M.X.values()),bound=14,vpool=M.pool,encoding=EncType.seqcounter).clauses)
            with Solver(name='g4',bootstrap_with=M.F,with_proof=True) as s:
                assert s.solve() is False
                P=s.get_proof()
            if not P or P[-1].strip()!='0':P.append('0')
            CNF(from_clauses=M.F).to_file(str(f));r.write_text('\n'.join(P)+'\n')
            z=subprocess.run([str(q.checker.resolve()),str(f),str(r)],capture_output=True,text=True,check=True)
            assert 's VERIFIED' in z.stdout
            print('Verified',h,i,len(M.F),flush=True)
if __name__=='__main__':main()
