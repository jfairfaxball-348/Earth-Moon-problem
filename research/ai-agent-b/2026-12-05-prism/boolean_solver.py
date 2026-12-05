"""Small SAT wrapper for weighted restrictions on one-hot thread choices."""
from collections import Counter,defaultdict
from threading import Timer
from pysat.solvers import Solver as Native
from pysat.formula import IDPool
from pysat.card import CardEnc,EncType

class Solver:
    def __init__(self,n,timeout_ms,choice_groups):
        self.S=Native(name='g4');self.pool=IDPool(start_from=n+1)
        self.seconds=timeout_ms/1000
        self.groups={i:tuple(q) for i,q in enumerate(choice_groups) if q}
        self.owner={x:i for i,q in self.groups.items() for x in q}
        assert len(self.owner)==sum(map(len,self.groups.values()))
        self.classes={};self.diagrams={};self.never=self.pool.id()
        self.clause([-self.never])

    def __enter__(self):return self
    def __exit__(self,*args):self.S.delete()
    def clause(self,C):self.S.add_clause(list(C))
    def bound(self,L,k):
        if k<0:self.clause([])
        elif k<len(L):self.S.append_formula(CardEnc.atmost(L,k,vpool=self.pool,encoding=EncType.seqcounter).clauses)

    def disjunction(self,L):
        L=tuple(sorted(L))
        if len(L)==1:return L[0]
        if L not in self.classes:
            v=self.pool.id();self.classes[L]=v
            for x in L:self.clause([-x,v])
            self.clause([-v,*L])
        return self.classes[L]

    def weight_max(self,variables,weights,cap):
        blocks=defaultdict(Counter);free=defaultdict(Counter)
        for x,w in zip(variables,weights):
            if w:
                j=self.owner.get(abs(x))
                (free[abs(x)] if j is None else blocks[j])[x]+=w
        U=[]
        for i,W in blocks.items():
            n=sum(v for y,v in W.items() if y<0)
            U.append({x:n-W[-x]+W[x] for x in self.groups[i]})
        for x,W in free.items():U.append({x:W[x],-x:W[-x]})
        D=[]
        for U0 in U:
            a=min(U0.values());cap-=a
            if max(U0.values())==a:continue
            Q=defaultdict(list)
            for x,w in U0.items():Q[w-a].append(x)
            D.append(tuple((k,tuple(sorted(L))) for k,L in sorted(Q.items())))
        if cap<0:self.clause([]);return
        D=tuple(sorted(D,key=lambda q:(-q[-1][0],q)))
        remaining=[0]*(len(D)+1)
        for i in range(len(D)-1,-1,-1):remaining[i]=remaining[i+1]+D[i][-1][0]
        def gate(i,k):
            if k<=0:return -self.never
            if k>remaining[i]:return self.never
            tag=(D[i:],k)
            if tag in self.diagrams:return self.diagrams[tag]
            z=self.pool.id();self.diagrams[tag]=z
            for score,L in D[i]:
                s=self.disjunction(L);y=gate(i+1,k-score)
                self.clause([-s,-z,y]);self.clause([-s,z,-y])
            return z
        self.clause([-gate(0,cap+1)])

    def solve(self):
        tm=Timer(self.seconds,self.S.interrupt);tm.daemon=True;tm.start()
        try:r=self.S.solve_limited(expect_interrupt=True)
        finally:tm.cancel();self.S.clear_interrupt()
        return ('SAT' if r else 'UNSAT' if r is False else 'UNKNOWN'),None
