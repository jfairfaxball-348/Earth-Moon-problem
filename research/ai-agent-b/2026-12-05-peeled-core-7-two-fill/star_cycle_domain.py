"""Necessary exact Hamiltonian-cycle domains for a planar triangulation star."""
from functools import lru_cache
import itertools as it

@lru_cache(maxsize=20000)
def cycle_masks(A):
    n=len(A);P=[0]*(1<<n);T=0
    for M in range(1,1<<n):
        first=M&-M;start=first.bit_length()-1
        if M==first:P[M]=first;continue
        X=M^first;h=0
        while X:
            t=X&-X;X^=t
            if P[M^t]&A[t.bit_length()-1]:h|=t
        P[M]=h
        if M.bit_count()>=3 and h&A[start]:T|=1<<M
    return T

def translate(N,L,E):
    V=list(N);q={v:1<<i for i,v in enumerate(V)}
    A=tuple(sum(q[w] for w in V if (min(v,w),max(v,w)) in L) for v in V)
    T=cycle_masks(A)
    M=tuple(q[v] for v in E)
    return T,M

@lru_cache(maxsize=20000)
def simultaneous(d,R,BR,B,BB,fr,fb):
    # R and B each carry comparison masks for their own local
    # neighbours; each input bit denotes one original red edge.
    r=[0]*(1<<d);b=r.copy();out=0;j=(1<<d)-1
    for M in range(1<<d):
        if M:
            H=M&-M;i=H.bit_length()-1
            r[M]=r[M^H]|BR[i]
            b[M]=b[M^H]|BB[i]
    for M in range(1<<d):
        if (R>>(r[M]|fr))&1 and (B>>(b[j^M]|fb))&1:out|=1<<M
    return out

def append_domains(n,E,L0,L1,pin,q,C,I,b,max_degree=12):
    F0,F1=(set(map(tuple,U)) for U in pin)
    count=0
    def endpoint(v,e):return e[1] if v==e[0] else e[0]
    for v in range(n):
        X=sorted(endpoint(v,e) for e in E if v in e);d=len(X)
        if d>max_degree:continue
        V0=sorted(set(X)|{endpoint(v,e) for e in F0 if v in e})
        V1=sorted(set(X)|{endpoint(v,e) for e in F1 if v in e})
        fr=sum(1<<V0.index(endpoint(v,e)) for e in F0 if v in e)
        fb=sum(1<<V1.index(endpoint(v,e)) for e in F1 if v in e)
        R,A=translate(V0,L0,X);B,G=translate(V1,L1,X)
        P=simultaneous(d,R,A,B,G,fr,fb)
        Y=[q[(min(u,v),max(u,v))] for u in X];memo={}
        def go(k,T):
            if not T:return -b
            if T==(1<<(1<<k))-1:return b
            key=k,T
            if key in memo:return memo[key]
            h=1<<(k-1);lo=go(k-1,T&((1<<h)-1));hi=go(k-1,T>>h)
            if lo==hi:return lo
            a=I.id();C.append([-a,Y[k-1],lo]);C.append([-a,-Y[k-1],hi]);memo[key]=a
            return a
        before=len(C.clauses);d0=go(d,P)
        if d0!=b:C.append([d0])
        count+=len(C.clauses)-before
    return count

def append_apex_triangle_cuts(n,E,pages,C,degree=17):
    z=0
    for L,F,N in pages:
        for u in range(n):
            if len(N[u])<degree:continue
            A=[(v,w) for v,w in it.combinations(sorted(N[u]),2) if tuple(sorted((u,v,w))) in F]
            K={}
            for v,w in A:K.setdefault(v,set()).add(w)
            for v,w in A:
                for x in K.get(v,set())&K.get(w,set()):
                    T=[-F[tuple(sorted((u,a,b)))] for a,b in ((v,w),(v,x),(w,x))]
                    for y in N[u]-{v,w,x}:
                        C.append(T+[-L[(min(u,y),max(u,y))]])
                        z+=1
    return z
