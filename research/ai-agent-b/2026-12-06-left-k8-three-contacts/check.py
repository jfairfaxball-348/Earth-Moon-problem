"""Independent DRAT replay of the exactly-three-contact K8 scope."""
import argparse,itertools,json,subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver
from pysat.formula import CNF
class Master:
    def __init__(self,n,E,k,term,degree_profile=None):
        self.F=[];self.top=0;self.X={};self.n=n;self.k=k;self.term=term;self.E=E
        self.r=n+k;self.new=list(range(n,self.r))
        s=6*n-12-len(E);self.light=10-k;self.limit=s+6*k-k*(k-1)//2
        self.extra=self.limit-k*self.light
        self.seen_class={};self.common_class={}
        for x in self.new:
            for u in range(n):self.X[u,x]=self.v()
            self.bound([-self.X[u,x] for u in range(n)],n-self.light)
        self.bound(list(self.X.values()),self.limit)
        if degree_profile:
            assert len(degree_profile)==k and degree_profile==tuple(sorted(degree_profile))
            assert all(d>=self.light for d in degree_profile) and sum(degree_profile)<=self.limit
            for x,d in zip(self.new,degree_profile):
                self.bound([self.X[u,x] for u in range(n)],d)
                self.bound([-self.X[u,x] for u in range(n)],n-d)
        self.sizes=[d for d in range(1,k+1) if d*(k-d)<=self.extra]
        self.clique_cuts=0
        for q in range(9-k,min(9,n+1)):
            for T in itertools.combinations(range(n),q):
                if not all(e in E for e in itertools.combinations(T,2)):continue
                for Y in itertools.combinations(self.new,9-q):
                    self.F.append([-self.X[u,x] for u in T for x in Y]);self.clique_cuts+=1
        for x,y in zip(self.new,self.new[1:]):
            if degree_profile and degree_profile[x-n]!=degree_profile[y-n]:continue
            z=self.v();self.F.append([z])
            for u in range(n):
                p,q=self.X[u,x],self.X[u,y];w=self.v()
                self.F.extend([[-z,-p,q],[-w,z],[-w,-p,q],[-w,p,-q],[-z,-p,-q,w],[-z,p,q,w]])
                z=w
    def v(self):
        self.top+=1;return self.top
    def bound(self,L,k,gate=None):
        if k>=len(L):return
        F=self.F
        if k<0:F.append([] if gate is None else [-gate]);return
        q=CardEnc.atmost(L,bound=k,top_id=self.top,encoding=EncType.seqcounter)
        self.top=max(self.top,q.nv)
        if gate is None:F.extend(q.clauses)
        else:F.extend([-gate,*t] for t in q.clauses)
    def seen(self,x,C):
        p=(x,C);W=self.seen_class
        if p not in W:
            z=self.v();W[p]=z
            U=[self.X[u,x] for u in C]
            self.F.append([-z,*U]);self.F.extend([-u,z] for u in U)
        return W[p]
    def common(self,V,C):
        p=(V,C);W=self.common_class
        if p not in W:
            z=self.v();W[p]=z
            if len(V)==self.k and len(C)<=1:self.F.append([-z])
            else:
                Q=[self.seen(x,C) for x in V]
                self.F.extend([-z,u] for u in Q);self.F.append([z,*[-u for u in Q]])
        return W[p]
    def hall(self,c):
        F=self.F;term=self.term;n=self.n;k=self.k
        assert len(c)==n and set(c)<=set(range(9)) and c[term[0]]!=c[term[1]] and all(c[u]!=c[v] for u,v in self.E)
        C=[tuple(u for u in range(n) if c[u]==j) for j in range(9)]
        G=[]
        for d in self.sizes:
            for V in itertools.combinations(self.new,d):
                q=self.v();G.append(q)
                if d==1:
                    F.extend([-q,self.seen(V[0],X)] for X in C);continue
                S=[-self.common(V,X) for X in C]
                self.bound(S,d-1,q)  # at least 10-d common seen colours
        F.append(G)

def main():
    a=argparse.ArgumentParser();a.add_argument('checker',type=Path);q=a.parse_args()
    Z=json.loads(Path(__file__).with_name('palette-roster.json').read_text());r=Z['root']
    E={tuple(e) for e in r['edges']};n=r['n'];ports=r['ports'];P=Z['palettes']
    assert n==19 and len(E)==95 and ports==[7,8] and Z['new']==8
    assert len(P)==132 and len(set(map(tuple,P)))==len(P)
    M=Master(n,E,8,ports,(3,)*8);M.sizes=[7,8]
    for c in P:M.hall(c)
    with TemporaryDirectory() as out:
        f=Path(out)/'profile.cnf';d=Path(out)/'proof.drat'
        CNF(from_clauses=M.F).to_file(str(f))
        with Solver(name='g4',bootstrap_with=M.F,with_proof=True) as s:
            assert s.solve() is False
            z=s.get_proof()
        if not z or z[-1].strip()!='0':z.append('0')
        d.write_text('\n'.join(z)+'\n')
        v=subprocess.run([str(q.checker.resolve()),str(f),str(d)],capture_output=True,text=True,check=True)
        assert 's VERIFIED' in v.stdout
    print('verified',len(M.F),'clauses')
if __name__=='__main__':main()
