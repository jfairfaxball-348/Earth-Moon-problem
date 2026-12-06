"""Necessary static geometry from separator cycles in two triangulations."""
import itertools as it

def adjbits(n,E):
    B=[0]*n
    for u,v in E:B[u]|=1<<v;B[v]|=1<<u
    return B

def partition(R,B):
    if not R:return ()
    ls=[]
    while R:
       w=R&-R;R^=w;s=w
       while w:
          u=w&-w;w^=u;x=B[u.bit_length()-1]&R
          w|=x;R^=x;s|=x
       ls.append(s)
    return ls

def cycles(S,E):
    out=set()
    for k in range(3,len(S)+1):
      for W in it.combinations(S,k):
        a,*C=W
        for P in it.permutations(C):
           if P[0]>P[-1]:continue
           L=(a,)+P
           Z=tuple(sorted(tuple(sorted((u,v))) for u,v in zip(L,L[1:]+L[:1])))
           if all(e in E for e in Z):out.add(Z)
    return sorted(out)

def scan(n,E,apices=(),maxcut=6,limit=32):
    B=adjbits(n,E);full=(1<<n)-1;A=set(apices);others=[u for u in range(n) if u not in A];V=[]
    for sz in range(max(3,len(A)),maxcut+1):
       for P in it.combinations(others,sz-len(A)):
          S=tuple(sorted(A|set(P)))
          Z=partition(full^sum(1<<u for u in S),B)
          if len(Z)<=1:continue
          L=cycles(S,E); R=[(C,D) for C,D in it.combinations(L,2) if not set(C)&set(D)]
          if not R:return S,V
          V.append((S,R))
    V.sort(key=lambda x:(len(x[1]),len(x[0]),x[0]))
    return None,V[:limit]

def impose(C,I,V):
    top=max(abs(l) for W in C for l in W)
    for S,R in V:
       buf=[]
       for A,B in R:
          for P,Q in ((A,B),(B,A)):
             top+=1;buf.append(top)
             C.extend([-top,I[e]] for e in P)
             C.extend([-top,-I[e]] for e in Q)
       C.append(buf)
    return top
