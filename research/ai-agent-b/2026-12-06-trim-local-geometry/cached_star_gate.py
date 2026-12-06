"""Fast necessary local certificate for prescribed triangulation fills.

Every admitted red/blue page must induce a cyclic link at each vertex.
Original edge assignments are variables, distinct from pinned duplicates.
Detect empty link domains or incompatible forced original edge colours.
"""
from collections import Counter, deque
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import argparse, hashlib, json, random, time

from star_cycle_domain import translate, simultaneous
@lru_cache(maxsize=20000)
def bitpattern(d,j):
    return sum(1<<k for k in range(1<<d) if (k>>j)&1)

def edge(u,v):return (u,v) if u<v else (v,u)

class CachedStarGate:
    def __init__(self,n,E,degree=12):
        self.E=frozenset(E)
        self.X=[tuple(sorted(u if v==w else w for u,w in E if v in (u,w))) for v in range(n)]
        self.Q={e:i for i,e in enumerate(sorted(E))}
        self.L=[tuple(self.Q[edge(v,u)] for u in A) if 6<=len(A)<=degree else () for v,A in enumerate(self.X)]
        self.bitpat=[tuple(bitpattern(len(A),j) for j in range(len(A))) if L else () for A,L in zip(self.X,self.L)]
        hit=[[] for _ in E]
        for v,L in enumerate(self.L):
            for j,i in enumerate(L):hit[i].append((v,j))
        self.hit=tuple(map(tuple,hit))
        self.fill_vertices={}
        N=tuple(map(set,self.X))
        for u,w in combinations(range(n),2):
            affected=({u,w}|(N[u]&N[w]))
            self.fill_vertices[(u,w)]=tuple(v for v in sorted(affected) if self.L[v])
        self.active=tuple(v for v,L in enumerate(self.L) if L)
        self.domain=lru_cache(maxsize=16384)(self._domain)
        self.base=[self.domain(v,(),()) if self.L[v] else 0 for v in range(n)]
        self.bad=tuple(v for v in self.active if not self.base[v])

    def _domain(self,v,red,blue):
        X=self.X[v];d=len(X);p=[]
        for P in (red,blue):
            F={u if w==v else w for u,w in P if v in (u,w)}
            Y=sorted(set(X)|F)
            T,K=translate(Y,self.E.union(P),X)
            f=sum(1<<Y.index(u) for u in F)
            p.extend((T,K,f))
        R,A,f,B,H,g=p
        return simultaneous(d,R,A,B,H,f,g)

    def local_fills(self,v,P):
        X=set(self.X[v]);X.add(v)
        X.update(u if w==v else w for u,w in P if v in (u,w))
        return tuple((u,w) for u,w in P if u in X and w in X)

    def domains(self,pin):
        reds,blues=(tuple(sorted(map(tuple,P))) for P in pin)
        seen=[{},{}]
        for s,P in enumerate((reds,blues)):
            for e in P:
                for v in self.fill_vertices[e]:
                    seen[s].setdefault(v,[]).append(e)
        changed=seen[0].keys()|seen[1].keys()
        for v in self.bad:
            if v not in changed:return None,('empty_base_link',v)
        D=self.base.copy()
        for v in changed:
            # A second fill can be a new chord between neighbours only newly
            # attached by the first fill, so all both-page fills are passed
            # for affected endpoints, not only the visibly incident fill.
            D[v]=self.domain(v,self.local_fills(v,reds),self.local_fills(v,blues))
            if not D[v]:return None,('empty_augmented_link',v)
        return D,None

    def proof(self,pin):
        D,z=self.domains(pin)
        if z:return z
        reds,blues=pin
        F={};work=deque();touched=set(self.active)
        def force(i,s):
            q=F.get(i)
            if q is not None:return q==s
            F[i]=s;work.append((i,s))
            return True
        for s,P in enumerate((reds,blues)):
            for e in P:
                if e in self.Q and not force(self.Q[e],1-s):return ('duplicate_conflict',e)
        while work or touched:
            while work:
                i,s=work.popleft()
                for v,j in self.hit[i]:
                    h=self.bitpat[v][j]
                    T=D[v]&(h if s==0 else ~h)
                    if not T:return ('empty_conditioned_link',v)
                    if T!=D[v]:D[v]=T;touched.add(v)
            if touched:
                v=touched.pop();M=D[v]
                for h,i in zip(self.bitpat[v],self.L[v]):
                    r=bool(M&h);b=bool(M&~h)
                    if r!=b and not force(i,0 if r else 1):return ('opposite_forced_link',v)
        return None
